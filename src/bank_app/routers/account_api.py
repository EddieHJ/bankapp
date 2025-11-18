from bank_app.schemas.account_schema import AccountCreationRequest, AccountCreationResponse, AccountDeletionResponse, \
    AccountQueryResponse, BalanceUpdateResponse, BalanceUpdateRequest
from fastapi import APIRouter, HTTPException
from bank_app.utils.db_util import db_dependency
from bank_app.service.account_service import create_account, remove_account_by_id, check_account, update_owner_name
from bank_app.service.balance_update_service import update_balance

router = APIRouter(
    prefix="/account",
    tags=["账户CRUD"],
)


@router.post("/", response_model=AccountCreationResponse)
async def create_act(db: db_dependency, req: AccountCreationRequest) -> AccountCreationResponse:
    try:
        new_account = create_account(db, req.owner, req.balance)
        return AccountCreationResponse(id=new_account.id, owner=new_account.owner, balance=new_account.balance)

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.delete("/{account_id}", response_model=AccountDeletionResponse)
async def delete_account(db: db_dependency, account_id: int) -> AccountDeletionResponse:
    try:
        message = remove_account_by_id(db, account_id)
        return AccountDeletionResponse(
            id=account_id,
            status="success",
            message=message
        )
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.get("/{account_id}", response_model=AccountQueryResponse)
async def get_account(db: db_dependency, account_id: int) -> AccountQueryResponse:
    try:
        account = check_account(db, account_id)
        return AccountQueryResponse(
            id=account.id,
            owner=account.owner,
            balance=account.balance
        )
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.put("/{account_id}", response_model=AccountQueryResponse)
async def update_account_name(db: db_dependency, account_id: int, new_name: str) -> AccountQueryResponse:
    try:
        account = update_owner_name(db, account_id, new_name)

        return AccountQueryResponse(
            id=account.id,
            owner=account.owner,
            balance=account.balance
        )
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.post("/balance", response_model=BalanceUpdateResponse)
async def modify_balance(db: db_dependency, req: BalanceUpdateRequest) -> BalanceUpdateResponse:
    try:
       message = update_balance(db, req.id, req.amount, req.action)
       return BalanceUpdateResponse(
           status="success",
           message=message
       )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))