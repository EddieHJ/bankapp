import json
from openai import OpenAI
from bank_app.service.account_service import *
from bank_app.utils.db_util import db_dependency
from bank_app.ai.function_pool import tools
from bank_app.db.database import SessionLocal
from bank_app.db.models import Account

client = OpenAI()

FUNCTION_MAP = {
    "check_account": check_account,
    "update_owner_name": update_owner_name
}


def handle_check_account(account: Account) -> dict:
    return {
        "id": str(account.id),
        "name": account.owner,
        "balance": str(account.balance),  # Decimal → string
    }


def handle_update_owner_name(account: Account) -> str:
    safe_account = {
        "id": str(account.id),
        "name": account.owner,
        "balance": str(account.balance),  # Decimal → string
    }

    return "修改成功，新账户信息：" + json.dumps(safe_account)


class AIAgent:

    def __init__(self):
        self.tools = tools

    def run(self, db: db_dependency, user_message: str):
        input_list = [
            {"role": "user", "content": user_message}
        ]

        response = client.responses.create(
            model="gpt-5",
            tools=self.tools,
            input=input_list,
        )

        print(response)

        input_list.extend(response.output)

        for item in response.output:
            if item.type == "function_call":
                fn = FUNCTION_MAP[item.name]
                args = json.loads(item.arguments)
                result = fn(db=db, **args)

                if item.name == "check_account":
                    handled_result = handle_check_account(result)

                    input_list.append({
                        "type": "function_call_output",
                        "call_id": item.call_id,
                        "output": json.dumps({
                            "account": handled_result
                        })
                    })

                    print("detected check")

                elif item.name == "update_owner_name":
                    handled_result = handle_update_owner_name(result)
                    input_list.append({
                        "type": "function_call_output",
                        "call_id": item.call_id,
                        "output": json.dumps({
                            "result of attempt to update account owner": handled_result
                        })
                    })

                    print("detected update name")

                    print(input_list)

                final_response = client.responses.create(
                    model="gpt-5",
                    instructions="You must always pick the most direct function that matches user intent. If the user explicitly wants to update data, DO NOT call any query function.",
                    tools=self.tools,
                    input=input_list,
                )

                return final_response.output_text


if __name__ == '__main__':
    ai_agent = AIAgent()
    db = SessionLocal()
    try:
        result = ai_agent.run(db, "Please update the owner name to 啵鸡肉 of account id 21")
        print(result)
    finally:
        db.close()
