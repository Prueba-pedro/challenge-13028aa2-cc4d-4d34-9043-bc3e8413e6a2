from fastapi import APIRouter, Depends, HTTPException
from src.application.use_cases.create_loan_request import CreateLoanRequest
from src.application.use_cases.approve_loan_request import ApproveLoanRequest
from src.application.use_cases.reject_loan_request import RejectLoanRequest
from src.application.dtos.loan_request_dto import LoanRequestDTO
from src.infrastructure.repositories.loan_request_repository import LoanRequestRepository
from src.infrastructure.security.security_config import oauth2_scheme

router = APIRouter()

repository = LoanRequestRepository()
create_use_case = CreateLoanRequest(repository)
approve_use_case = ApproveLoanRequest(repository)
reject_use_case = RejectLoanRequest(repository)

@router.post("/loan_requests/")
async def create_loan_request(loan_request: LoanRequestDTO):
    loan_request_entity = LoanRequest(id=1, **loan_request.dict())
    return create_use_case.execute(loan_request_entity)

@router.put("/loan_requests/{loan_request_id}/approve")
async def approve_loan_request(loan_request_id: int, token: str = Depends(oauth2_scheme)):
    return approve_use_case.execute(loan_request_id)

@router.put("/loan_requests/{loan_request_id}/reject")
async def reject_loan_request(loan_request_id: int, token: str = Depends(oauth2_scheme)):
    return reject_use_case.execute(loan_request_id)

@router.get("/loan_requests/{loan_request_id}")
async def get_loan_request(loan_request_id: int):
    loan_request = repository.get_by_id(loan_request_id)
    if not loan_request:
        raise HTTPException(status_code=404, detail="Loan request not found")
    return loan_request

@router.delete("/loan_requests/{loan_request_id}")
async def delete_loan_request(loan_request_id: int):
    if loan_request_id in repository.db:
        del repository.db[loan_request_id]
        return {"message": "Loan request deleted"}
    raise HTTPException(status_code=404, detail="Loan request not found")