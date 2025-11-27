from fastapi import APIRouter
from bank_app.schemas.chatbox_schema import ChatRequest
from bank_app.utils.db_util import db_dependency
from bank_app.ai.utilizations import AIAgent

router = APIRouter(
    prefix="/ai",
    tags=["ai"],
)

@router.post("/chat")
async def send_message(db:db_dependency,request: ChatRequest):
    ai_agent = AIAgent()
    return ai_agent.run(db, request.text)
