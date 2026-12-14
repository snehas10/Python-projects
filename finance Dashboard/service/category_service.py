from dao.category_dao import categoryDao

class CategoryService:
    def getdata(self):
        get = categoryDao()
        return get.get_all_category()

    def add_category(self,category):
        get = categoryDao()
        return get.add_category(category)


    def category_by_categoryId(self,category_id):
        get = categoryDao()
        return get.get_category_by_id(category_id)

    def deleteData(self,category_id):
        get = categoryDao()
        return get.delete_by_category(category_id)

    def update_by_categoryId(self,category_id,category):
        get = categoryDao()
        return get.update_by_category(category_id,category)    