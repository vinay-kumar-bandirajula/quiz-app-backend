from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

from src.usermanagement.usermanagement_user_views import router as user_apis
from src.admin.admin_user_views import router as admin_apis
from src.tests.test_user_views import router as test_apis


app = FastAPI(title="QuizRT - Randomtress",docs_url="/api/v1/docs",openapi_url="/api/v1/openapi.json",
              description=" QuizRT is and internal talent improvement portal for Randomtrees employees",
              version="0.0.1",
              contact={
                  "name": "Randomtrees",
              },
              license_info={
                  "name": "QuizRT - Randomtress",
              })

origins = ["*"]
app.add_middleware(
    middleware_class=CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

app.include_router(router=user_apis, prefix="/api/v1")
app.include_router(router=admin_apis, prefix="/api/v1")
app.include_router(router=test_apis, prefix="/api/v1")

if __name__ == "__main__":
    uvicorn.run("main:app", reload=True, port=8000)
