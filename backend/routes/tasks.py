from typing import Annotated, List
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
from starlette import status

from ..database import get_db
from ..models import Tasks
from .auth import get_current_user

router = APIRouter(
    prefix="/tasks",
    tags=["tasks"]
)

# Schemas
class TaskCreateRequest(BaseModel):
    title: str
    description: str | None = None
    priority: int = 1

class TaskPatchRequest(BaseModel):
    title: str | None = None
    description: str | None = None
    priority: int | None = None
    completed: bool | None = None

class TaskResponse(BaseModel):
    id: int
    title: str
    description: str | None
    priority: int
    completed: bool

    class Config:
        from_attributes = True

# Dependencies
db_dependency = Annotated[Session, Depends(get_db)]
user_dependency = Annotated[dict, Depends(get_current_user)]


# get all task
@router.get("/", response_model=List[TaskResponse])
async def get_tasks(
    db: db_dependency,
    user: user_dependency
):
    tasks = db.query(Tasks).filter(
        Tasks.owner_id == user["id"]
    ).all()

    return tasks

# create task
@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_task(
    task_request: TaskCreateRequest,
    db: db_dependency,
    user: user_dependency
):
    task = Tasks(
        title=task_request.title,
        description=task_request.description,
        priority=task_request.priority,
        completed=False,
        owner_id=user["id"]
    )

    db.add(task)
    db.commit()
    db.refresh(task)

    return {"message": "Task created successfully"}

# update task 
@router.patch("/{task_id}", status_code=status.HTTP_200_OK)
async def patch_task(
    task_id: int,
    task_request: TaskPatchRequest,
    db: db_dependency,
    user: user_dependency
):
    
    task = db.query(Tasks).filter(
        Tasks.id == task_id,
        Tasks.owner_id == user["id"]
    ).first()

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )
    
    if not task_request.model_dump(exclude_unset=True):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="No fields provided for update"
        )

    if task_request.title is not None:
        task.title = task_request.title

    if task_request.description is not None:
        task.description = task_request.description

    if task_request.priority is not None:
        task.priority = task_request.priority

    if task_request.completed is not None:
        task.completed = task_request.completed

    db.commit()
    db.refresh(task)

    return {
        "message": "Task updated successfully",
        "task_id": task.id
    }


# delete task
@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(
    task_id: int,
    db: db_dependency,
    user: user_dependency
):
    task = db.query(Tasks).filter(
        Tasks.id == task_id,
        Tasks.owner_id == user["id"]
    ).first()

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    db.delete(task)
    db.commit()