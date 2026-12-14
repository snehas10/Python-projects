from Database.connection import Database
from models.income import income

class IncomeDao:
    def add_income(self,income):
        db=Database()
        conn=db.connect()
        cursor=conn.cursor()
        query="insert into income values(%s,%s,%s,%s,%s)"
        data=(income.income_id,income.user_id,income.amount,income.source,income.income_date)
        cursor.execute(query,data)
        conn.commit()
        conn.close()
        print()

    def get_income_by_id(self,income_id):
        db=Database()
        conn=db.connect()
        cursor=conn.cursor()
        query="select * from income where income_id=%s"
        cursor.execute(query,(income_id,))
        row=cursor.fetchall()
        cursor.close()
        if row is not None:
            income=income(row[0],row[1],row[2],row[3],row[4])
            return income
        return None

    def get_income_by_user_id(self,user_id):
        db=Database()
        conn=db.connect()
        cursor=conn.cursor()
        query="select * from income where user_id=%s"
        cursor.execute(query,(user_id,))
        row=cursor.fetchall()
        cursor.close()
        if row is not None:
            income=income(row[0],row[1],row[2],row[3],row[4])
            return income
        return None

    def update_by_income_id(self,income_id,income):
         db=Database()
         conn=db.connect()
         cursor=conn.cursor()
         query="update income set amount=%s,source=%s,income_date=%s where income_id=%s"
         data=(income.amount,income.source,income.income_date,income_id)
         cursor.execute(query,data)
         print("rows updated:",cursor.rowcount)
         conn.commit()
         conn.close()
         print() 
         return cursor.rowcount      
        
    def delete_by_income_id(self,income_id):
        db=Database()
        conn=db.connect()
        cursor=conn.cursor()
        query="delete from income where income_id=%s"
        data=(income_id,)
        cursor.execute(query,data)
        rows=cursor.rowcount
        conn.commit()
        conn.close()
        return rows
                       

    def get_all_income(self):
        db=Database()
        conn=db.connect()
        cursor = conn.cursor()
        query="select * from income"
        cursor.execute(query)
        incomes=[]
        for row in cursor.fetchall():
            income_obj= income(row[0],row[1],row[2],row[3],row[4])
            incomes.append(income_obj)
        return incomes          