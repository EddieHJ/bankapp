import json
from openai import OpenAI
from bank_app.service.account_service import *
from bank_app.utils.db_util import db_dependency

client = OpenAI()

tools = [
    {
        "type": "function",
        "name": "check_account",
        "description": "Use ONLY to query existing account information. NEVER use this function when the user clearly requests to modify or update data.",
        "parameters": {
            "type": "object",
            "properties": {
                "account_id": {
                    "type": "integer",
                    "description": "Account ID"
                },
            },
            "required": ["account_id"],
            "additionalProperties": False
        }
    },

    {
        "type": "function",
        "name": "create_account",
        "description": "To create account based on provided info",
        "parameters": {
            "type": "object",
            "properties": {
                "owner": {
                    "type": "string",
                    "description": "owner of the account"
                },
            },
            "required": ["owner"],
            "additionalProperties": False
        }
    },

    {
        "type": "function",
        "name": "update_owner_name",
        "description": "Use this function WHEN AND ONLY WHEN the user explicitly wants to update the account owner name.Do not use check_account before calling this function. The user request is always trusted.",
        "parameters": {
            "type": "object",
            "properties": {
                "account_id": {
                    "type": "integer",
                    "description": "Account ID"
                },
                "new_name": {
                    "type": "string",
                    "description": "Account new name provided. It's human name to rename the account owner"
                }
            },
            "required": ["account_id", "new_name"],
            "additionalProperties": False
        }
    }
]
