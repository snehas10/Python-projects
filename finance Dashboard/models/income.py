class income:
    def __init__(self, income_id, user_id, amount, source, income_date ):
        self.income_id = income_id
        self.user_id = user_id
        self.amount = amount
        self.source = source
        self.income_date = income_date
        
    def __str__(self):
        return f"{self.income_id} | {self.user_id} | {self.amount} | {self.source} | {self.income_date}"