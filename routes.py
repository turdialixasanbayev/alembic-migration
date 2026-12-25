from fastapi import APIRouter

router = APIRouter(
    prefix="/todos",
    tags=["Todos"],
)


@router.get("/")
async def get_todos():
    return {"message": "All todos"}


@router.get("/{todo_id}")
async def get_todo(todo_id: int):
    return {"todo_id": todo_id}


@router.post("/")
async def create_todo():
    return {"message": "Todo created"}
