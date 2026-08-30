from pydantic import BaseModel


class AnsweredQuestionModel(BaseModel):
    module_id: str = ""
    level_id: str = ""
    level_no: int
    time_taken_in_min:int
    pass_question:int
    answered_questions: list = []