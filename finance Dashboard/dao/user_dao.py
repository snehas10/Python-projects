from Database.connection import Database
from models.user import user

class UserDao:
    def add_user(self,user):
        db=Database()
        conn=db.connect()
        cursor=conn.cursor()
        query="insert into user values (%s,%s,%s,%s)"
        data=(user.user_id,user.user_name,user.email,user.password)
        cursor.execute(query,data)
        conn.commit()
        conn.close()
        print()

    def get_user_by_id(self,user_id,password):
        db=Database()
        conn=db.connect()
        cursor=conn.cursor()
        query="select * from user where user_id=%s"
        cursor.execute(query,(user_id,))
        result=cursor.fetchone()
        cursor.close()
        conn.close()
        if result is None:
            return "User not registered"
        if result[3] == password:
            return "login successful"
        return "wrong password"
        

    def get_user_by_email(self,email):
        db=Database()
        conn=db.connect()
        cursor=conn.cursor()
        query="select * from user where email=%s"
        cursor.execute(query,(email,))
        row=cursor.fetchone()
        cursor.close()
        if row is not None:
            User=user(row[0],row[1],row[2],row[3])
            return User
        return None        

    def update_by_id(self,user_id):
        db=Database()
        conn=db.connect()
        cursor=conn.cursor()
        query="update user set user_name=%s,email=%s,password=%s where user_id=%s"
        data=(user.user_name,user.email,user.password,user_id)
        cursor.execute(query,data)
        conn.commit()
        conn.close
        print()

    def delete_by_id(self,user_id):
        db=Database()
        conn=db.connect()
        cursor=conn.cursor()
        query="delete from user where user_id=%s"
        data=(user.user_name,user.email,user.password,user_id)
        cursor.execute(query,data)
        conn.commit()
        conn.close
        print()        

    def fetch_data(self):
        db=Database()
        conn=db.connect()
        cursor = conn.cursor()
        query="select * from user"
        cursor.execute(query)
        users=[]
        for row in cursor.fetchall():
            user = user(row[0],row[1],row[2],row[3])
            users.append(user)
        return user

               