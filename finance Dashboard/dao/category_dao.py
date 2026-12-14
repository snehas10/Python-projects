from Database.connection import Database
from models.category import category

class categoryDao:
    def add_category(self,category):
        db=Database()
        conn=db.connect()
        cursor=conn.cursor()
        query="insert into category values(%s,%s,%s)"
        data=(category.category_id,category.category_name,category.category_type)
        cursor.execute(query,data)
        conn.commit()
        conn.close()
        print()

    def get_category_by_id(self,category_id):
        db=Database()
        conn=db.connect()
        cursor=conn.cursor()
        query="select * from category where category_id=%s"
        cursor.execute(query,(category_id,))
        row=cursor.fetchall()
        cursor.close()
        if row is not None:
            category_obj=category(row[0],row[1],row[2])
            return category_obj
        return None

    def update_by_category(self,category_id,category):
        db=Database()
        conn=db.connect()
        cursor=conn.cursor()
        query="update category set category_name=%s, category_type=%s where category_id=%s"
        data=(category.category_name,category.category_type,category_id)
        cursor.execute(query,data)
        rows=cursor.rowcount
        conn.commit()
        conn.close()
        return rows

    def delete_by_category(self,category_id):
        db=Database()
        conn=db.connect()
        cursor=conn.cursor()
        query="delete from category where category_id=%s"
        data=(category_id,)
        cursor.execute(query,data)
        rows=cursor.rowcount
        conn.commit()
        conn.close()
        return rows
        

    def get_all_category(self) :
        db=Database()
        conn=db.connect()
        cursor=conn.cursor()
        query="select * from category"
        cursor.execute(query)
        
        categories=[]
        for row in cursor.fetchall():
            category_obj=category(row[0],row[1],row[2])
            categories.append(category_obj)
        return categories
    
          



  
    

