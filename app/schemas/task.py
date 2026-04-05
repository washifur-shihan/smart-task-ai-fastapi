# """Task schema definitions."""
# from pydantic import BaseModel
# from datetime import datetime
# from typing import Optional

# class TaskCreate(BaseModel):
#     title: str
#     description: Optional[str] = None
#     status: Optional[str] = "pending"
#     priority: Optional[str] = "medium"
#     due_date: Optional[datetime] = None

# class TaskOut(BaseModel):
#     id: int
#     title: str
#     description: Optional[str]
#     status: str
#     priority: str
#     due_date: Optional[datetime]
#     completed: bool
#     owner_id: int

#     class Config:
#         from_attributes = True

from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None
    status: Optional[str] = "pending"
    priority: Optional[str] = "medium"
    due_date: Optional[datetime] = None

class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None
    priority: Optional[str] = None
    due_date: Optional[datetime] = None
    completed: Optional[bool] = None

class TaskOut(BaseModel):
    id: int
    title: str
    description: Optional[str]
    status: str
    priority: str
    due_date: Optional[datetime]
    completed: bool
    owner_id: int

    class Config:
        from_attributes = True