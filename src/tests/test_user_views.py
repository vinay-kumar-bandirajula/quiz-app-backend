import src.constants as cv
from fastapi.responses import JSONResponse
from fastapi import status, Depends, APIRouter
from src.tests.test_helper import TestHelper
import src.tests.test_schema as sc
from src.config.jwtauth import authenticate_token
from src.databases.mongodb import get_db_collection
from src.tests.test_utils import LevelQuestions, ModuleLevels
from src.tests.test_utils import AnsweredQuestion

router = APIRouter()
helper = TestHelper()

@router.get('/testtypes', status_code=status.HTTP_200_OK, tags=["Test"])
def gettest(user = Depends(authenticate_token)):
    test_collection = get_db_collection(cv.DB_COLLECTION_TESTS)
    moduleresults_collection = get_db_collection(cv.DB_COLLECTION_MODULE_RESULTS)
    test_data = helper.tests_serializer(test_collection.find())
    if test_data:
        for each_test in test_data:
            if each_test["test_sub_modules"]:
                for each_module in each_test['test_sub_modules']:
                    user_based_module_data = helper.module_results_serializer(moduleresults_collection.find({"user_id": str(user["_id"]),"module_id":each_module['id']}))
                    if not user_based_module_data:
                        each_module['current_level_no'] = 1
                        each_module['module_status'] = cv.MODEL_STATUS_NOT_STARTED
                    else:
                        print("each_module",each_module)
                        for each_module_result in user_based_module_data:
                            if each_module_result['module_id'] == each_module['id']:
                                each_module['current_level_no'] = user_based_module_data[0]['current_level_no']
                                each_module['module_status'] = user_based_module_data[0]['module_status']
        return_response = {
            "message": "Fetched Test Data Successfully",
            "status": "Ok",
            "data": test_data

        }
        return JSONResponse(content=return_response, status_code=200)
    else:
        return_response =  {
            "message": "Not Data Found",
             "status": "ok",
              "data": []
        }
        return JSONResponse(content=return_response, status_code=200)
    

@router.get('/levelquestions/{level_id}', status_code=status.HTTP_200_OK, tags=["Test"])
def get_module_level(level_id: str, level_no: str, user=Depends(authenticate_token)):
    questions_obj = LevelQuestions(level_no)
    return questions_obj.get_questions(level_id)


@router.get('/modulelevel/{module_id}', status_code=status.HTTP_200_OK, tags=["Test"])
def get_module_level(module_id: str, user=Depends(authenticate_token)):
    module_levels_obj = ModuleLevels()
    return module_levels_obj.get_levels(module_id, user.get("_id"))

@router.post('/validate', status_code=status.HTTP_200_OK, tags=["Test"])
def validate_answers(answered_questions: sc.AnsweredQuestionModel, user=Depends(authenticate_token)):
    answered_questions_data = answered_questions.dict()
    # answered_questions_data.update({'created': {"created_by_id": answered_questions_data['created_by_id'],
    #                                             "created_by_name": answered_questions_data['created_by_name'],
    #                                             "created_on": get_utc_date_time_now()},
    #                                 'updated_on': {"updated_by_id": answered_questions_data['created_by_id'],
    #                                                "updated_by_name": answered_questions_data['created_by_name'],
    #                                                "updated_on": get_utc_date_time_now()},
    #                                 "question_id": uniq_id_generator()
    #                                 })

    questions_obj = AnsweredQuestion(answered_questions_data.get("level_no"))
    return questions_obj.validate_answered_question(answered_questions_data, user)




    