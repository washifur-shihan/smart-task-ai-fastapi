# from fastapi import FastAPI
# from app.api.routes import auth, tasks, ai
# from app.db.session import Base, engine
# from app.models import user, task

# # Base.metadata.create_all(bind=engine)

# app = FastAPI(
#     title="Smart Task API",
#     description="A production-ready FastAPI project for interview/demo use",
#     version="1.0.0"
# )

# app.include_router(auth.router, prefix="/auth", tags=["Auth"])
# app.include_router(tasks.router, prefix="/tasks", tags=["Tasks"])
# app.include_router(ai.router, prefix="/ai", tags=["AI"])

# @app.get("/")
# def root():
#     return {"message": "Smart Task API is running"}


from fastapi import FastAPI
from app.api.routes import auth, tasks, ai
from app.db.session import Base, engine
from app.models import user, task

app = FastAPI(
    title="Smart Task API",
    description="A production-ready FastAPI project for interview/demo use",
    version="1.0.0"
)

@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)

app.include_router(auth.router, prefix="/auth", tags=["Auth"])
app.include_router(tasks.router, prefix="/tasks", tags=["Tasks"])
app.include_router(ai.router, prefix="/ai", tags=["AI"])

@app.get("/")
def root():
    return {"message": "Smart Task API is running"}