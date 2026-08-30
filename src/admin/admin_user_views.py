from bson.objectid import ObjectId
import src.admin.admin_schema as sc
import src.constants as cv
from fastapi.responses import JSONResponse
from fastapi import Depends,status, APIRouter
from src.admin.admin_helper import AdminHelper
from src.config.jwtauth import authenticate_token
from src.databases.mongodb import get_db_collection
from src.constants import DB_COLLECTION_TESTS
from src.admin.admin_utils import ModuleLevels, LevelQuestions

router = APIRouter()
helper = AdminHelper()

@router.post('/testtypes', status_code=status.HTTP_200_OK, tags=["Admin"])
def create_test(test_details: sc.TestModel, user=Depends(authenticate_token)):
    test_details = test_details.dict()
    test_details.update({'created': {"created_by_id": str(user["_id"]),
                                     "created_by_name": user["username"],
                                     "created_on": helper.get_utc_date_time_now()},
                         'updated_on': {"updated_by_id": str(user["_id"]),
                                        "updated_by_name": user["username"],
                                        "updated_on": helper.get_utc_date_time_now()},"test_sub_modules":[]}
                        )

    inserted_test_details = get_db_collection(cv.DB_COLLECTION_TESTS).insert_one(test_details)

    if not inserted_test_details.inserted_id:
        if not inserted_test_details.inserted_id:
            response_content = {
                "message": "failed to create test",
                "status_code": 500
            }
            return JSONResponse(content=response_content, status_code=500)

    return {"status": "Created", "message": "Test Created Successfully", "test_id": str(inserted_test_details.inserted_id)}

@router.post('/testmodule', status_code=status.HTTP_200_OK, tags=["Admin"])
def add_modules(test_details: sc.CreateTestSubModel, user=Depends(authenticate_token)):
    try:
        test_details = test_details.dict()
        test_details.update({'id': helper.uniq_id_generator(),'created': {"created_by_id": str(user["_id"]),
                                        "created_by_name": user["username"],
                                        "created_on": helper.get_utc_date_time_now()},
                            'updated_on': {"updated_by_id": str(user["_id"]),
                                            "updated_by_name": user["username"],
                                            "updated_on": helper.get_utc_date_time_now()}}
                            )
        test_id = test_details["test_id"]
        del test_details["test_id"]
        result = get_db_collection(cv.DB_COLLECTION_TESTS).update_one({"_id": ObjectId(test_id)},
                                                                {"$push":{"test_sub_modules": test_details}})
        
        module_levels = ModuleLevels()
        res = module_levels.create_levels(test_details['id'], test_details["module_levels"], test_details["total_question"],
                                        test_details["test_total_question"],
                                        test_details["pass_question_count"], test_details["test_time_in_min"],
                                        test_details["created"], test_details["updated_on"])
        if res is True:
            return_response = {
                "message": "test sub module was created successfully",
                "module_id": test_details["id"],
                "status_code": 200
            }
            return JSONResponse(content=return_response, status_code=200)
        get_db_collection(cv.DB_COLLECTION_TESTS).update_one({"_id": ObjectId(test_id), "test_sub_modules.id": test_details['id']},
                                                            {"$pull": {"test_sub_modules.id": test_details['id']}})
        return_response = {
            "message": "creating test sub module was failed",
            "status_code": 400
        }
        return JSONResponse(content=return_response, status_code=400)
    except Exception as e:
        get_db_collection(cv.DB_COLLECTION_TESTS).update_one({"_id": ObjectId(test_id), "test_sub_modules.id": test_details['id']},
                                                            {"$pull": {"test_sub_modules.id": test_details['id']}})
        get_db_collection(cv.DB_MODULE_LEVELS_NAME).delete_many({"module_id": test_details['id']})
        return_response = {
            "message": "creating test sub module was failed",
            "error": str(e),
            "status_code": 400
        }
        return JSONResponse(content=return_response, status_code=400)

@router.post('/levelquestions', status_code=status.HTTP_200_OK, tags=["Admin"])
def set_module_level(questions: sc.QuestionsModel, user=Depends(authenticate_token)):
    questions_data = questions.dict()
    questions_data.update({
                        'question_id': str(ObjectId()),
                        'created': {"created_by_id": str(user["_id"]),
                                     "created_by_name": user["username"],
                                     "created_on": helper.get_utc_date_time_now()},
                         'updated_on': {"updated_by_id": user["_id"],
                                        "updated_by_name": user["username"],
                                        "updated_on": helper.get_utc_date_time_now()}})
    questions_obj = LevelQuestions(questions_data.get("level_no"))
    return questions_obj.create_question(questions_data)