from pydantic import BaseModel


class TransferRequest(BaseModel):
    from_account_id: int
    to_account_id: int
    amount: int

class TransferResponse(BaseModel):
    status: str
    message: str