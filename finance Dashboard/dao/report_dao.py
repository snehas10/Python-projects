from Database.connection import Database 


class ReportDao:

    # 1. MONTHLY INCOME
    def monthly_income(self):
        db = Database()
        conn = db.connect()
        cursor = conn.cursor()

        query = """
        SELECT MONTH(income_date), SUM(amount)
        FROM income
        GROUP BY MONTH(income_date)
        ORDER BY MONTH(income_date)
        """

        cursor.execute(query)
        result = cursor.fetchall()

        cursor.close()
        conn.close()

        return result


    # 2. MONTHLY EXPENSE
    def monthly_expense(self):
        db = Database()
        conn = db.connect()
        cursor = conn.cursor()

        query = """
        SELECT MONTH(expense_date), SUM(amount)
        FROM expenses
        GROUP BY MONTH(expense_date)
        ORDER BY MONTH(expense_date)
        """

        cursor.execute(query)
        result = cursor.fetchall()

        cursor.close()
        conn.close()

        return result


    # 3. CATEGORY-WISE EXPENSE
    def category_wise_expense(self):
        db = Database()
        conn = db.connect()
        cursor = conn.cursor()

        query = """
        SELECT c.category_name, SUM(e.amount)
        FROM expenses e
        INNER JOIN category c
        ON e.category_id = c.category_id
        GROUP BY c.category_id, c.category_name
        ORDER BY SUM(e.amount) DESC
        """

        cursor.execute(query)
        result = cursor.fetchall()

        cursor.close()
        conn.close()

        return result


    # 4. INCOME VS EXPENSE
    def income_vs_expense(self):
        db = Database()
        conn = db.connect()
        cursor = conn.cursor()

        query = """
        SELECT
            (SELECT COALESCE(SUM(amount), 0) FROM income),
            (SELECT COALESCE(SUM(amount), 0) FROM expenses)
        """

        cursor.execute(query)
        result = cursor.fetchone()

        cursor.close()
        conn.close()

        return result


    # 5. BUDGET VS EXPENSE
    def budget_vs_expense(self):
        db = Database()
        conn = db.connect()
        cursor = conn.cursor()

        query = """
        SELECT
            (SELECT COALESCE(SUM(amount), 0) FROM budget),
            (SELECT COALESCE(SUM(amount), 0) FROM expenses)
        """

        cursor.execute(query)
        result = cursor.fetchone()

        cursor.close()
        conn.close()

        return result


    # 6. YEARLY FINANCIAL SUMMARY
    def yearly_financial_summary(self):
        db = Database()
        conn = db.connect()
        cursor = conn.cursor()

        query = """
        SELECT
            YEAR(income_date) AS year,
            SUM(amount) AS total_income
        FROM income
        GROUP BY YEAR(income_date)
        ORDER BY year
        """

        cursor.execute(query)
        result = cursor.fetchall()

        cursor.close()
        conn.close()

        return result