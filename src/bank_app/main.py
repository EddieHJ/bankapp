from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware

from bank_app.db.database import engine
from bank_app.db import models
from bank_app.routers import transfer_api, account_api, chat_api

# 初始化数据库表
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# 添加CORS支持
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 挂载静态文件
app.mount("/static", StaticFiles(directory="static"), name="static")

app.include_router(transfer_api.router)
app.include_router(account_api.router)
app.include_router(chat_api.router)
