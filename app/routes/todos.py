from fastapi import APIRouter, status, HTTPException
from app.schemas.todo import TodoCreate, TodoOut


router = APIRouter(prefix="/todos",tags=["Todos"])
todos: list[dict] = []

@router.post("/",response_model = (TodoOut), status_code=status.HTTP_201_CREATED)
def create_todo(todo: TodoCreate):
    new_todo = {
        "id": len(todos)+1,
        "title": todo.title,
        "description": todo.description,
        "completed": todo.completed
    }

    todos.append(new_todo)
    return new_todo

@router.get("/", response_model=list[TodoOut])
def get_all_todos():
    return todos

@router.get("/{todo_id}",response_model = TodoOut)
def get_todos_by_id(todo_id:int):
    for todo in todos:
        if todo["id"] == todo_id:
            return todo
    raise HTTPException(status_code=404, detail="todo not found")

@router.put("/{todo_id}", response_model=TodoOut)
def update_todo(todo_id: int, updated_data: TodoCreate):
    for todo in todos:
        if todo["id"] == todo_id:
             todo["title"] = updated_data.title
             todo["description"] = updated_data.description
             todo["completed"] = updated_data.completed
             return todo

    raise HTTPException(status_code=404, detail="Todo not found")

@router.delete("/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_todo(todo_id: int):
    for i, todo in enumerate(todos):
        if todo["id"] == todo_id:
            todos.pop(i)
            return
    raise HTTPException(status_code=404, detail="not found")