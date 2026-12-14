from Database.connection import Database
from models.expense import expenses

class ExpensesDao:
    def add_expense(self,expenses):
        db=Database()
        conn=db.connect()
        cursor=conn.cursor()
        query="insert into expenses values(%s,%s,%s,%s,%s,%s)"
        data=(expenses.exp_id,expenses.user_id,expenses.category_id,expenses.amount,expenses.description,expenses.expense_date)
        cursor.execute(query,data)
        conn.commit()
        conn.close()
        print()

    def get_expenses_byId(self,exp_id):
        db=Database()
        conn=db.connect()
        cursor=conn.cursor()
        query="select * from expenses where exp_id=%s"
        cursor.execute(query,(exp_id,))
        row=cursor.fetchall()
        cursor.close()
        if row is not None:
            Expenses=expenses(row[0],row[1],row[2],row[3],row[4])
            return Expenses
        return None

    def get_expenses_by_exp_id(self,exp_id):
        db=Database()
        conn=db.connect()
        cursor=conn.cursor()
        query="select * from expenses where exp_id=%s"
        cursor.execute(query,(exp_id,))
        row=cursor.fetchall()
        cursor.close()
        if row is not None:
            Expenses=expenses(row[0],row[1],row[2],row[3],row[4],row[5])
            return Expenses
        return None

    def update_by_exp_id(self,exp_id,expenses):
         db=Database()
         conn=db.connect()
         cursor=conn.cursor()
         query="update expenses set amount=%s,description=%s,expense_date=%s where exp_id=%s"
         data=(expenses.amount,expenses.description,expenses.expense_date,exp_id)
         cursor.execute(query,data)
         rows=cursor.rowcount
         conn.commit()
         cursor.close()
         conn.close()

         return rows       
        
    def delete_by_exp_id(self,exp_id,expenses):
        db=Database()
        conn=db.connect()
        cursor=conn.cursor()
        query="delete from expenses where exp_id=%s"
        data=(exp_id,)
        cursor.execute(query,data)
        conn.commit()
        cursor.close()
        conn.close()
        rows=cursor.rowcount
        print()  
        return rows                 

    def get_all_expenses(self):
        db=Database()
        conn=db.connect()
        cursor = conn.cursor()
        query="select * from expenses"
        cursor.execute(query)
        incomes=[]
        for row in cursor.fetchall():
            Expenses = expenses(row[0],row[1],row[2],row[3],row[4],row[5])
            incomes.append(Expenses)
        return incomes          