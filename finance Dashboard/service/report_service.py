from dao.report_dao import ReportDao


class ReportService:

    def __init__(self):
        self.dao = ReportDao()

    def monthly_income(self):
        return self.dao.monthly_income()

    def monthly_expense(self):
        return self.dao.monthly_expense()

    def category_wise_expense(self):
        return self.dao.category_wise_expense()

    def income_vs_expense(self):
        return self.dao.income_vs_expense()

    def budget_vs_expense(self):
        return self.dao.budget_vs_expense()

    def yearly_financial_summary(self):
        return self.dao.yearly_financial_summary()