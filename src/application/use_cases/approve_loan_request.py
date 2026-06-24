from src.domain.entities.loan_request import LoanRequest
from src.infrastructure.repositories.loan_request_repository import LoanRequestRepository

class ApproveLoanRequest:
    def __init__(self, repository: LoanRequestRepository):
        self.repository = repository

    def execute(self, loan_request_id: int):
        loan_request = self.repository.get_by_id(loan_request_id)
        if loan_request:
            loan_request.status = "approved"
            return self.repository.save(loan_request)
        return None