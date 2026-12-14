from dao.user_dao import UserDao

class UserService:

    def getdata(self):
        get = UserDao()
        return get.fetch_data()

    def register(self,user):
        register = UserDao()
        return register.add_user(user)

    def getuser_by_id(self,user_id):
        get = UserDao()
        return get.get_user_by_id(user_id)

    def getdata_by_email(self,email):
        get = UserDao()
        return get.get_user_by_email(email)

    def deleteData(self,user_id):
        get = UserDao()
        return get.delete_by_id(user_id)

    def updateData(self,user_id):
        get = UserDao()
        return get.update_by_id(user_id)

    def login(self,user_id,password):
        get = UserDao()
        user = get.get_user_by_id(user_id,password)
        return user
    
    

    

    