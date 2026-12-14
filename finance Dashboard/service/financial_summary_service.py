from dao.finance_summary_dao import FinancialSummaryDao

class FinancialSummaryService:

    def __init__(self):
        self.dao = FinancialSummaryDao()

    def get_total_income(self):
        return self.dao.get_total_income()

    def get_total_expense(self):
        return self.dao.get_total_expense()

    def get_total_budget(self):
        return self.dao.get_total_budget()