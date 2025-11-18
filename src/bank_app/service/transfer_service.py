from bank_app.db.models import Account
from bank_app.utils.db_util import db_dependency


def transfer_funds(db: db_dependency, from_id: int, to_id: int, amount: float) -> str:
    if amount <=0:
        raise ValueError("Amount must be greater than zero")

    from_act: Account = db.query(Account).get(from_id)
    to_act: Account = db.query(Account).get(to_id)

    if from_act is None or to_act is None:
        raise ValueError("Account does not exist")

    if from_act.balance < amount:
        raise ValueError("转账金额需大于余额！you poor baby!")

    from_act.balance -= amount
    # err = 3/0
    to_act.balance += amount

    db.commit()

    return "转账成功"

