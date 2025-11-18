from bank_app.utils.db_util import db_dependency
from bank_app.db.models import Account


def update_balance(db: db_dependency, account_id: int, amount: float, action: str) -> str:
    if amount < 0:
        raise ValueError("Amount must be positive")

    account = db.query(Account).filter(Account.id == account_id).first()
    if not account:
        raise ValueError(f"Account {account_id} not found")

    # 取款
    if action == "withdraw":
        if account.balance < amount:
            raise ValueError(f"取款{amount}元失败，余额不足！")
        account.balance -= amount
    # 存款
    elif action == "deposit":
        account.balance += amount
    else:
        raise ValueError("Invalid action, must be withdraw or deposit")

    db.commit()
    db.refresh(account)  # ✅ 刷新确保返回的是最新状态

    return f"账户{account.id} {'取款' if action == 'withdraw' else '存款'} {amount}成功，当前余额：{account.balance}"
