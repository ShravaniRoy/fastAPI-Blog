from fastapi import FastAPI
from core.config import settings
from db.session import engine
# from db.base_class import Base

# def create_tables():
#     Base.metadata.create_all(bind=engine)
    
def start_application():
    app = FastAPI(title=settings.PROJECT_TITLE, version=settings.PROJECT_VERSION)
    # create_tables() recommended to create using alembic
    return app

app = start_application()


@app.get("/")
def entrypoint():
    return {"msg": "welcome to fastapi blog"}

