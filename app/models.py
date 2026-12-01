
from sqlalchemy import Column, Integer, String, Float, Date, ForeignKey
from sqlalchemy.orm import relationship
from datetime import date

from app.database import Base


# User Table
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=False)
    email = Column(String, unique=True, nullable=False)
    hashed_password = Column(String, nullable=False)

    # One user can have many transactions
    transactions = relationship(
        "Transaction",
        back_populates="owner",
        cascade="all, delete-orphan"
    )


# Transaction Table
class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    amount = Column(Float, nullable=False)
    type = Column(String, nullable=False)
    category = Column(String, nullable=False)
    date = Column(Date, default=date.today)

    owner_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    # Connect transaction with its owner
    owner = relationship("User", back_populates="transactions")
