from dao.income_dao import IncomeDao

class IncomeService:
    def getdata(self):
        get = IncomeDao()
        return get.get_all_income()

    def add_income(self,income):
        get = IncomeDao()
        return get.add_income(income)

    def getuser_by_id(self,income_id):
        get = IncomeDao()
        return get.get_income_by_id(income_id)

    def getIncome_by_user_id(self,user_id):
        get = IncomeDao()
        return get.get_income_by_user_id(user_id)

    def deleteData(self,income_id):
        get = IncomeDao()
        return get.delete_by_income_id(income_id)

    def update_by_income_id(self,income_id,income):
        get = IncomeDao()
        return get.update_by_income_id(income_id,income)

