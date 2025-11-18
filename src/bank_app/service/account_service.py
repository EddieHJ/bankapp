from bank_app.db.models import Account
from bank_app.utils.db_util import db_dependency
from decimal import Decimal


def create_account(db: db_dependency, owner: str, initial_balance: Decimal = 0.0) -> Account:
    if initial_balance < 0:
        raise ValueError("Initial balance cannot be negative")

    new_account = Account(
        owner=owner,
        balance=initial_balance
    )
    db.add(new_account)
    db.commit()
    db.refresh(new_account)

    return new_account

def remove_account_by_id(db: db_dependency, account_id: int) -> str:
    account = db.query(Account).filter(Account.id == account_id).first()
    if not account:
        raise ValueError(f"Account {account_id} not found")

    db.delete(account)
    db.commit()
    return f"账户ID {account.id}删除成功！"

def check_account(db: db_dependency, account_id: int) -> Account:
    account = db.query(Account).filter(Account.id == account_id).first()
    if not account:
        raise ValueError(f"Account {account_id} not found, you moron!")

    return account

def update_owner_name(db: db_dependency, account_id: int, new_name: str) -> Account:
    account = db.query(Account).filter(Account.id == account_id).first()
    if not account:
        raise ValueError(f"Account {account_id} not found")

    account.owner = new_name
    db.commit()
    db.refresh(account)
    return account

