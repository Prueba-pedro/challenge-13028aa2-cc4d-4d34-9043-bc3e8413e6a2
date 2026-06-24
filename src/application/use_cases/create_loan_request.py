from src.domain.entities.loan_request import LoanRequest
from src.infrastructure.repositories.loan_request_repository import LoanRequestRepository

class CreateLoanRequest:
    def __init__(self, repository: LoanRequestRepository):
        self.repository = repository

    def execute(self, loan_request: LoanRequest):
        return self.repository.save(loan_request)