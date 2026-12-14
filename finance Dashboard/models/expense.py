class expenses:
    def __init__(self, exp_id, user_id, category_id, amount, description, expense_date):
        self.exp_id = exp_id
        self.user_id = user_id 
        self.category_id = category_id
        self.amount = amount
        self.description = description
        self.expense_date = expense_date

    def __str__(self):
        return f"{self.exp_id} | {self.user_id} | {self.category_id} | {self.amount} | {self.description} | {self.expense_date}"    
         