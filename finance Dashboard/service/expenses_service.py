from dao.expenes_dao import ExpensesDao

class ExpensesService:
     def getdata(self):
         get = ExpensesDao()
         return get.get_all_expenses()
 
     def add_expenses(self,expenses):
         get = ExpensesDao()
         return get.add_expense(expenses)
 
     def getuser_by_expid(self,exp_id):
         get = ExpensesDao()
         return get.get_expenses_byId(exp_id)
 
     def getexpenses_by_user_id(self,user_id):
         get = ExpensesDao()
         return get.get_expenses_by_exp_id(user_id)

 
     def deleteData(self,exp_id):
         get = ExpensesDao()
         return get.delete_by_exp_id(exp_id)
 
     def update_by_exp_id(self,exp_id,expenses):
         get = ExpensesDao()
         return get.update_by_exp_id(exp_id,expenses) 