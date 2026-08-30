from pydantic import BaseModel

class TestModel(BaseModel):
    test_name: str = ""
    test_url: str = ""

class CreateTestSubModel(BaseModel):
    test_id:  str = ""
    module_name: str = ""
    module_levels: int
    module_url: str = ""
    total_question: int
    test_total_question: int
    pass_question_count: int
    test_time_in_min: int

class QuestionsModel(BaseModel):
    module_id: str = ""
    level_id: str = ""
    level_no: str = ""
    question_type: str = ""
    question: str = ""
    options: list = []
    correct_ans: int