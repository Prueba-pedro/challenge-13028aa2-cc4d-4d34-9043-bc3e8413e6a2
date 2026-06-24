from pydantic import BaseModel

class LoanRequestDTO(BaseModel):
    amount: float
    term: int
    loan_type: str