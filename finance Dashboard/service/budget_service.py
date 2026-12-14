from dao.budget_dao import budgetDao

class BudgetService:
     def getdata(self):
         get = budgetDao()
         return get.get_all_budget()
 
     def add_budget(self,budget):
         get = budgetDao()
         return get.add_budget(budget)
 
     def getuser_by_Budgetid(self,budget_id):
         get = budgetDao()
         return get.get_budget_byId(budget_id)
 
     def getbudget_by_user_id(self,user_id):
         get = budgetDao()
         return get.get_budget_by_user_id(user_id)

 
     def deleteData(self,budget_id):
         get = budgetDao()
         return get.delete_by_budget_id(budget_id)
 
     def update_by_budget_id(self,budget_id):
         get = budgetDao()
         return get.update_by_budget_id(budget_id)   