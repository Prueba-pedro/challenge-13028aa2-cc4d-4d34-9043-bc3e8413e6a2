from pydantic import BaseModel

class LoanRequest(BaseModel):
    id: int
    amount: float
    term: int
    loan_type: str