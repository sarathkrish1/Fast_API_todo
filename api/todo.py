from fastapi import APIRouter

from models.todo import Todo
from services.todo_service import TodoService

router = APIRouter()

@router.get("/todos")
def get_todos():
    return TodoService.get_all_todos()


@router.get("/todos/{todo_id}")
def get_todo(todo_id: int):
    return TodoService.get_todo_by_id(todo_id)


@router.post("/todos")
def create_todo(todo: Todo):
    return TodoService.add_todo(todo)


@router.put("/todos/{todo_id}")
def update_todo(todo_id: int, todo: Todo):
    return TodoService.update_todo(todo_id, todo)


@router.delete("/todos/{todo_id}")
def delete_todo(todo_id: int):
    return TodoService.delete_todo(todo_id)