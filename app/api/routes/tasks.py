# from fastapi import APIRouter, Depends
# from sqlalchemy.orm import Session

# from app.api.deps import get_db
# from app.schemas.task import TaskCreate, TaskOut
# from app.crud.task import create_task, get_tasks

# router = APIRouter()

# @router.post("/", response_model=TaskOut)
# def add_task(task: TaskCreate, db: Session = Depends(get_db)):
#     return create_task(db, task, owner_id=1)

# @router.get("/", response_model=list[TaskOut])
# def list_tasks(db: Session = Depends(get_db)):
#     return get_tasks(db, owner_id=1)
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps import get_db, get_current_user
from app.schemas.task import TaskCreate, TaskUpdate, TaskOut
from app.crud.task import create_task, get_tasks, update_task, delete_task

router = APIRouter()

@router.post("/", response_model=TaskOut, status_code=status.HTTP_201_CREATED)
def add_task(
    task: TaskCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return create_task(db, task, owner_id=current_user.id)

@router.get("/", response_model=list[TaskOut])
def list_tasks(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return get_tasks(db, owner_id=current_user.id)

@router.put("/{task_id}", response_model=TaskOut)
def edit_task(
    task_id: int,
    task: TaskUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    updated_task = update_task(db, task_id, current_user.id, task)
    if not updated_task:
        raise HTTPException(status_code=404, detail="Task not found")
    return updated_task

@router.delete("/{task_id}")
def remove_task(
    task_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    deleted_task = delete_task(db, task_id, current_user.id)
    if not deleted_task:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"message": "Task deleted successfully"}