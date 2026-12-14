from Database.connection import Database
from models.budget import budget

class budgetDao:
    def add_budget(self,budget):
        db=Database()
        conn=db.connect()
        cursor=conn.cursor()
        query="insert into budget values(%s,%s,%s,%s,%s)"
        data=(budget.budget_id,budget.user_id,budget.category_id,budget.amount,budget.month)
        cursor.execute(query,data)
        conn.commit()
        conn.close()
        print()

    def get_budget_byId(self,budget_id):
        db=Database()
        conn=db.connect()
        cursor=conn.cursor()
        query="select * from budget where budget_id=%s"
        cursor.execute(query,(budget_id,))
        row=cursor.fetchall()
        cursor.close()
        if row is not None:
            income=income(row[0],row[1],row[2],row[3],row[4])
            return income
        return None

    def get_budget_by_user_id(self,user_id):
        db=Database()
        conn=db.connect()
        cursor=conn.cursor()
        query="select * from budget where user_id=%s"
        cursor.execute(query,(user_id,))
        row=cursor.fetchall()
        cursor.close()
        if row is not None:
            income=income(row[0],row[1],row[2],row[3],row[4])
            return income
        return None

    def update_by_budget_id(self,budget_id,budget):
         db=Database()
         conn=db.connect()
         cursor=conn.cursor()
         query="update budget set amount=%s,month=%s where budget_id=%s"
         data=(budget.amount,budget.month,budget_id)
         cursor.execute(query,data)
         rows=cursor.rowcount 
         conn.commit()
         conn.close()
         return rows
         print()       
        
    def delete_by_budget_id(self,budget_id):
        db=Database()
        conn=db.connect()
        cursor=conn.cursor()
        query="delete from budget where budget_id=%s"
        data=(budget_id,)
        cursor.execute(query,data)
        rows=cursor.rowcount
        conn.commit()
        conn.close()
        return rows
                      

    def get_all_budget(self):
        db=Database()
        conn=db.connect()
        cursor = conn.cursor()
        query="select * from budget"
        cursor.execute(query)
        incomes=[]
        for row in cursor.fetchall():
            budget_obj = budget(row[0],row[1],row[2],row[3],row[4])
            incomes.append(budget_obj)
        return incomes          