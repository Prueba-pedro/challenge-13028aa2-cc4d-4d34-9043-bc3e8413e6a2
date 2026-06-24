from src.domain.entities.loan_request import LoanRequest

class LoanRequestRepository:
    def __init__(self):
        self.db = {}

    def save(self, loan_request: LoanRequest):
        self.db[loan_request.id] = loan_request
        return loan_request