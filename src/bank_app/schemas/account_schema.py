from pydantic import BaseModel, Field, constr
from typing import Literal
from decimal import Decimal


"""
Creation Schema
"""

class AccountCreationRequest(BaseModel):
    owner: constr(min_length=2, max_length=50) = Field(..., alias='Account Name', description='账户持有人姓名')
    balance: Decimal = Field(0.0, ge=0, alias='Balance', description="账户初始余额（≥ 0）")

class AccountCreationResponse(BaseModel):
    id: int
    owner: str
    balance: Decimal

"""
Deletion Schema
"""

class AccountDeletionResponse(BaseModel):
    id: int
    status: str
    message: str


"""
Query Schema
"""

class AccountQueryResponse(BaseModel):
    id: int
    owner: str
    balance: float


"""
Update Schema
"""

class BalanceUpdateRequest(BaseModel):
    id: int = Field(..., ge=1, description="账户ID，必须大于0")
    amount: float = Field(..., gt=0, description="金额，必须大于0")
    action: Literal["deposit", "withdraw"] = Field(..., description="操作类型（存款/取款）")

class BalanceUpdateResponse(BaseModel):
    status: str
    message: str