from pydantic import BaseModel
class EmployeeRequest(BaseModel):
    id: int
    name: str
    salary: int


class EmployeeResponse(BaseModel):
    name: str
    salary: int

    class Config:
        orm_mode = True