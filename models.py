
from sqlalchemy import Column, Integer, String

from database import Base

class Employee(Base):
    __tablename__ = "emp"
    id=Column(Integer, primary_key=True, index=True)
    name=Column(String(45), nullable=False)
    salary=Column(Integer, nullable=False)


# object  relational mapping
