import os
from dotenv import load_dotenv

load_dotenv()
#module Status
MODEL_STATUS_NOT_STARTED = "Not Started"
MODEL_STATUS_IN_PROGRESS = "In Progress"
MODEL_STATUS_COMPLETED = "Completed"


TEST_STATUS_PASS="Pass"
TEST_STATUS_FAIL="Fail"


#DB COLLECTIONS NAMES
DB_MONGO_NAME = os.environ["MONGO_INITDB_DATABASE"]
DB_COLLECTION_USERS_NAME = "users"
DB_MODULE_LEVELS_NAME = 'modulelevels'
DB_LEVELS_NAME_SUB_STRING = 'level'
DB_COLLECTION_MODULE_RESULTS = "moduleresults"
DB_COLLECTION_TESTS = "tests"
DB_COLLECTION_LEVEL_RESULTS = 'levelresults'