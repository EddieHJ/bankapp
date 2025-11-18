from fastapi import APIRouter, HTTPException

from bank_app.schemas.transfer_schema import TransferRequest, TransferResponse
from bank_app.utils.db_util import db_dependency
from bank_app.service.transfer_service import transfer_funds

router = APIRouter(
    prefix="/transfer",
    tags=["转账"],
)

@router.post("/", response_model=TransferResponse)
async def transfer(db: db_dependency, req: TransferRequest) -> TransferResponse:
    try:
        transfer_funds(db, req.from_account_id, req.to_account_id, req.amount)
        return TransferResponse(
            status = "success",
            message = f"转账{req.amount}成功！"
        )

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))