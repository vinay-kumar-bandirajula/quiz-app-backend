from bson import ObjectId
import src.constants as cv
from src.databases.mongodb import get_db_collection
from src.tests.test_helper import TestHelper
from fastapi.responses import JSONResponse
from src.constants import DB_LEVELS_NAME_SUB_STRING

helper = TestHelper()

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
        return_response = {"status": "Ok", "message": "Question Inserted Successfully"}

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
        
class AnsweredQuestion:

    def __init__(self, level_no):
        self.module_levels_collection = get_db_collection(cv.DB_LEVELS_NAME_SUB_STRING + str(level_no))
        self.module_results_collection = get_db_collection(cv.DB_COLLECTION_MODULE_RESULTS)
        self.level_results_collection = get_db_collection(cv.DB_COLLECTION_LEVEL_RESULTS)

    def validate_answered_question(self, questions_dict, user):
        # self.module_levels_collection.insert_one(questions_dict)
        correct_ans_count = 0
        un_answered_count = 0
        test_status = cv.TEST_STATUS_FAIL
        for each_answered_question in questions_dict['answered_questions']:
            user_ans = ""
            correct_ans = 10
            try:
                user_ans = each_answered_question['ans']
                correct_ansfetch_data = helper.correct_ans_serializer(
                    self.module_levels_collection.find_one({"question_id": each_answered_question.get("question_id")}))
                correct_ans = correct_ansfetch_data.get('correct_ans')
                if not correct_ans:
                    correct_ans = 10
            except KeyError as e:
                un_answered_count += 1

            if user_ans == correct_ans:
                correct_ans_count += 1
        if questions_dict["pass_question"] <= correct_ans_count:
            test_status = cv.TEST_STATUS_PASS

        test_result_return_data = {"status": "Ok", "un_answered_count": int(un_answered_count),
                                   "total_questions_count": len(questions_dict['answered_questions']),
                                   "pass_question": questions_dict["pass_question"],
                                   "correct_ans_count": correct_ans_count, "test_status": test_status,
                                   "time_taken_in_min": questions_dict["time_taken_in_min"]}

        # updating values in model and level results

        get_model_result_data = self.module_results_collection.find_one(
            {"user_id": str(user['_id']), "module_id": questions_dict['module_id']})
        print("get_model_result_data",get_model_result_data)
        if not get_model_result_data:
            self.module_results_collection.insert_one(
                {"user_id": str(user['_id']), "module_id": questions_dict['module_id'],
                 "module_status": cv.MODEL_STATUS_IN_PROGRESS,
                 "current_level_no": questions_dict['level_no']})
        else:
            print("model result found",questions_dict['level_no'])
            if test_status == cv.TEST_STATUS_PASS:
                print("model result pass")
                model_result_update_values = {"module_status": cv.MODEL_STATUS_IN_PROGRESS,
                                 "current_level_no": questions_dict['level_no'] + 1}
            else:
                model_result_update_values = {"module_status": cv.MODEL_STATUS_IN_PROGRESS,
                                 "current_level_no": questions_dict['level_no']}

            self.module_results_collection.update_one(
                {"user_id": str(user['_id'])},
                {"$set": model_result_update_values})

        get_level_result_data = self.level_results_collection.find_one(
            {"user_id": str(user['_id']), "module_id": questions_dict['module_id'],
             "level_id": questions_dict['level_id']})

        if not get_level_result_data:
            self.level_results_collection.insert_one(
                {"user_id": str(user['_id']), "module_id": questions_dict['module_id'],
                 "level_id": questions_dict['level_id'], "level_no": questions_dict['level_no'],
                 "level_status": test_status,
                 "result_data": test_result_return_data})
        else:
            update_values = {"level_status": cv.TEST_STATUS_PASS,
                             "result_data": test_result_return_data}

            self.level_results_collection.update_one(
                {"user_id": str(user['_id']), "module_id": questions_dict['module_id'],
                 "level_id": questions_dict['level_id']}, {"$set": update_values})

        return test_result_return_data
        
    