
class TestHelper:
    def __init__(self) -> None:
        pass

    def test_serializer(self,test) -> dict:

        return {
            'id': str(test["_id"]),
            'created_by': test["created"],
            'updated_by': test["updated_on"],
            'test_name': test["test_name"],
            'test_url': test["test_url"],
            'test_sub_modules': test.get("test_sub_modules",[]),

        }

    def tests_serializer(self,tests) -> list:
        return [self.test_serializer(test) for test in tests]
    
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

    
    def module_result_serializer(self, module_result) -> dict:
        return {
            'id': str(module_result["_id"]),
            'module_id': module_result.get("module_id", ""),
            'module_status': module_result.get("module_status", ""),
            'current_level_no': module_result.get("current_level_no", ""),
        }
    
    def module_results_serializer(self,module_results) -> list:
        return [self.module_result_serializer(module_result) for module_result in module_results]
    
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


    def questions_serializer(self,questions) -> list:
        return [self.question_serializer(question) for question in questions]
    
    def correct_ans_serializer(self, question) -> dict:
        return {
            'correct_ans': question.get("correct_ans", False),

        }
    
    def correct_anss_serializer(self, questions) -> list:
        return [self.correct_ans_serializer(question) for question in questions]