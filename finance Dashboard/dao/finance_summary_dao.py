from Database.connection import Database 

class FinancialSummaryDao:

    def get_total_income(self):
        db = Database()
        conn = db.connect()
        cursor = conn.cursor()

        query = "SELECT SUM(amount) FROM income"

        cursor.execute(query)
        result = cursor.fetchone()

        cursor.close()
        conn.close()

        return result[0] if result[0] else 0


    def get_total_expense(self):
        db = Database()
        conn = db.connect()
        cursor = conn.cursor()

        query = "SELECT SUM(amount) FROM expenses"

        cursor.execute(query)
        result = cursor.fetchone()

        cursor.close()
        conn.close()

        return result[0] if result[0] else 0


    def get_total_budget(self):
        db = Database()
        conn = db.connect()
        cursor = conn.cursor()

        query = "SELECT SUM(amount) FROM budget"

        cursor.execute(query)
        result = cursor.fetchone()

        cursor.close()
        conn.close()

        return result[0] if result[0] else 0