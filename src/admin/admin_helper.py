import uuid
from datetime import datetime

class AdminHelper:
    def __init__(self) -> None:
        pass

    def get_utc_date_time_now(self):
        return datetime.utcnow().isoformat()

    def uniq_id_generator(self):
        print(str(uuid.uuid4().hex))
        return str(uuid.uuid4().hex)
    
    def module_level_serializer(self, module_levels) -> dict:
        return {
            'id': str(module_levels["_id"]),
            'module_id': module_levels.get("module_id", ""),
            'level_no': module_levels.get("level_no", ""),
            'level_name': module_levels["level_name"],
            'test_questions': module_levels["test_questions"],
            'total_question': module_levels["total_question"],
            'pass_question_count': module_levels["pass_question_count"],
            'test_time_in_min': module_levels["test_time_in_min"],
            'is_live': module_levels.get("is_live", False),
            'questions_added': module_levels["questions_added"],
        }
    
    def module_levels_serializer(self, module_levels) -> list:
        return [self.module_level_serializer(module_level) for module_level in module_levels]
    
    def question_serializer(self, question) -> dict:
        return {
            'id': str(question["_id"]),
            'module_id': question.get("module_id", ""),
            'level_no': question.get("level_no", ""),
            'level_id': question["level_id"],
            'question_id': question["question_id"],
            'question_type': question["question_type"],
            'question': question["question"],
            'options': question["options"],
            'correct_ans': question.get("correct_ans", False),
        }
    
    def questions_serializer(self, questions) -> list:
        return [self.question_serializer(question) for question in questions]