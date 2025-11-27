from sqlalchemy import Column, String, Integer, Float, Numeric
from .database import Base

class Account(Base):
    __tablename__ = 'bank'

    id = Column(Integer, primary_key=True, autoincrement=True, nullable=False, unique=True)
    owner = Column(String(50), nullable=False)
    balance = Column(Numeric(12, 5), nullable=False, default=0)
    username = Column(String(40), nullable=False)
    password_cleartext = Column(String(50), nullable=True)
    password_hash = Column(String(50), nullable=False)

