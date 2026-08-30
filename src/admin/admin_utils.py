from bson.objectid import ObjectId
import src.constants as cv
from fastapi.responses import JSONResponse
from src.admin.admin_helper import AdminHelper
from src.databases.mongodb import get_db_collection
from src.constants import DB_LEVELS_NAME_SUB_STRING

helper = AdminHelper()

class ModuleLevels:
    def __init__(self):
        self.module_levels_collection = get_db_collection(cv.DB_MODULE_LEVELS_NAME)
        self.level_results_collection = get_db_collection(cv.DB_COLLECTION_LEVEL_RESULTS)

    def create_levels(self, module_id, total_levels, total_question, test_questions, pass_question_count, test_time,
                      created_by,
                      updated_by):
        try:
            all_levels_info = []
            each_level_info = {}
            for each_level_number in range(1, int(total_levels) + 1):
                each_level_info["_id"] = str(ObjectId())
                each_level_info["module_id"] = module_id
                each_level_info["level_no"] = each_level_number
                each_level_info["level_name"] = "Level " + str(each_level_number)
                each_level_info["total_question"] = total_question
                each_level_info["test_questions"] = test_questions
                each_level_info["pass_question_count"] = pass_question_count
                each_level_info["test_time_in_min"] = test_time
                each_level_info["created_by"] = created_by
                each_level_info["updated_by"] = updated_by
                each_level_info["is_live"] = False
                each_level_info["questions_added"] = 0
                all_levels_info.append(each_level_info)

                self.module_levels_collection.insert_one(each_level_info)
            return True
        except Exception as e:
            return False

    def get_levels(self, module_id, user_id):

        module_level_data = helper.module_levels_serializer(
            self.module_levels_collection.find({'module_id': module_id}))
        if module_level_data:
            for each_level in module_level_data:
                level_result=self.level_results_collection.find_one(
                    {'module_id': module_id, 'user_id': str(user_id), 'level_id': each_level['id']})
                if level_result:
                    each_level["result_data"]=level_result['result_data']
                else:
                    each_level["result_data"]=[]

            return {"status_code": 200, "message": "Data Fetched Successfully", "data": module_level_data}
        return {"status_code": 200, "message": "Not Data found for this module", "data": []}
    

class LevelQuestions:
    def __init__(self, level_no):
        self.module_levels_collection = get_db_collection(DB_LEVELS_NAME_SUB_STRING + level_no)

    def create_question(self, questions_dict):
        self.module_levels_collection.insert_one(questions_dict)
        return_response = {
            "message": "Question Inserted Successfully",
            "status": "ok"
            }
        return JSONResponse(content=return_response, status_code=200)

    def get_questions(self, level_id):
        questions = helper.questions_serializer(self.module_levels_collection.find({"level_id": level_id}).limit( 20 ))
        if questions:
            return_response = {
                "message": "Fetched Questions Successfully", 
                "data": questions,
                "status_code": 200
                }
            return JSONResponse(content=return_response, status_code=200)
        else:
            return_response = {
                "message": "No data found",
                "status": "ok",
                "data": []
                }
            return JSONResponse(content=return_response, status_code=200)