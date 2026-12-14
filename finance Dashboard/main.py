from service.user_service  import UserService
from models.user import user

from service.income_service import IncomeService
from models.income import income

from service.category_service import CategoryService
from models.category import category

from service.budget_service import BudgetService
from models.budget import budget

from service.expenses_service import ExpensesService
from models.expense import expenses

from service.financial_summary_service import FinancialSummaryService

from service.report_service import ReportService

def home_dashboard(user_id):
    while True:
            print("""======================================
                PERSONAL FINANCE DASHBOARD       
        ========================================
        1. Income Management
        2. Expense Management
        3. Category Management
        4. Budget Management
        5. Financial Summary
        6. Reports
        7. Logout""")
            choice=int(input("enter your choice = "))
            match choice:
                case 1:
                 while True:
                    print("""\n==========================================
                    \nINCOME MANAGEMENT
                    \n===============================
                    1. Add Income
                    2. View Income
                    3. Update Income
                    4. Delete Income
                    5. Back""")
                    income_choice=int(input("enter your income department choice = "))
                    match income_choice:
                        
                        case 1:
                            print("------- ADD INCOME---------- ")
                            print("logged in user_id -",user_id)

                            income_id=int(input("enter income id  = "))
                
                            amount = float(input("enter your income = "))
                            source = input("enter your income source ")
                            income_date=input("enter income date (YYYY-MM-DD) = ")

                            Income_obj=income(income_id,user_id,amount,source,income_date)
                            service = IncomeService()
                            result = service.add_income(Income_obj)
                            if result:
                                print("Income added successfully")
                        case 2:
                                print("\n========== VIEW INCOME ==========")
                                print()
                                service = IncomeService()
                                result = service.getdata()
                                if result:
                                    for row in result:
                                        print(row)
                                else:
                                    print("No income found")   
                        case 3:
                                print("\n=====UPDATE INCOME BY INCOME_ID=======")
                                income_id=int(input("enter your income id = "))

                               
                                amount = float(input("Enter new amount = "))
                                source = input("Enter new income source = ") 
                                income_date = input("Enter new income date = ")

                                income_obj = income(
                                    income_id,
                                    0,
                                    amount,
                                    source,
                                    income_date
                                )

                                service = IncomeService()

                                result = service.update_by_income_id(income_id, income_obj)

                                if result >0:
                                    print("Income updated successfully")
                                else:
                                    print("income id  not found ")


                        case 4:
                            print("\n========== DELETE INCOME ==========")
                            income_id = int(input("Enter income id to delete = "))
                            service = IncomeService()

                            result = service.deleteData(income_id)
                            if result>0:
                                print("Income deleted successfully")  
                            else:
                                print("Income id not found")
                        case 5:
                            break

                        case _:
                            print("Invalid choice")                   


                case 2:
                   while True:

                    print("\n========== EXPENSE MANAGEMENT ==========")
                    print("1. Add Expense")
                    print("2. View Expense")
                    print("3. Update Expense")
                    print("4. Delete Expense")
                    print("5. Back")

                    expense_choice = int(input("Enter your choice = "))

                    match expense_choice:

                        case 1:
                            print("Expense Management")
                            print("logged in user_id -",user_id)
                            exp_id=input("Enter expense id (ex E01) = ")
                            user_id=int(input("enter user id  = "))
                            category_id=int(input("enter your category Id = "))
                            amount=float(input("enter amount = "))
                            description=input("Enter your description = ")
                            expenses_date=input("enter your expenses date (YYYY=MM-DD) = ")

                            exp_obj=expenses(exp_id,user_id,category_id,amount,description,expenses_date)
                            service = ExpensesService()
                            result = service.add_expenses(exp_obj)
                            if result:
                                print("add succesfull")                            
                        case 2:
                            print("\n========== VIEW EXPENSE ==========")
                            service = ExpensesService()
                            result = service.getdata()
                            if result:
                                for row in result:
                                    print(row)
                            else:
                                print("No expense found")

                        case 3:

                            print("\n========== UPDATE EXPENSE ==========")

                            exp_id = input("Enter expense id to update = ")
                            amount = float(input("Enter new amount = "))
                            description = input("Enter new description = ")
                            expense_date = input("Enter new expense date = ")

                            expense_obj = expenses(
                                exp_id,
                                0,
                                0,
                                amount,
                                description,
                                expense_date
                            )

                            service = ExpensesService()

                            result = service.update_by_exp_id(exp_id, expense_obj)

                            if result > 0:
                                print("Expense updated successfully")
                            else:
                                print("Expense ID not found")
                        case 4:

                            print("\n========== DELETE EXPENSE ==========")
                            exp_id = input("Enter expense id to delete = ")
                            service = ExpensesService()
                            result = service.deleteData(exp_id)
                            if result > 0:
                                print("Expense deleted successfully")
                            else:
                                print("Expense ID not found")
                        case 5:
                            break

                        case _:
                            print("Invalid choice")

                case 3:
                    while True:

                        print("\n========== CATEGORY MANAGEMENT ==========")
                        print("1. Add Category")
                        print("2. View Category")
                        print("3. Update Category")
                        print("4. Delete Category")
                        print("5. Back")

                        category_choice = int(input("Enter your choice = "))

                        match category_choice:

                            case 1:
                                print("\n========== ADD CATEGORY ==========")
                                print("Insert into Category Management")
                                category_id=int(input("enter your category Id = "))
                                category_name=input("enter your category name = ")
                                category_type=input("enter your category type = ")

                                category_obj=category(category_id,category_name,category_type)
                                service = CategoryService()
                                result = service.add_category(category_obj)
                                if result:
                                    print("Category added succesfully")

                            case 2:
                                    print("\n========== VIEW CATEGORY ==========")
                                    service = CategoryService()
                                    result = service.getdata()
                                    if result:
                                        for row in result:
                                            print(row)
                                    else:
                                        print("No category found")

                            case 3:
                                print("\n========== UPDATE CATEGORY ==========")
                                category_id = int(input("Enter category id to update = "))

                                category_name = input("Enter new category name = ")
                                category_type=input("enter new category type = ")

                                category_obj = category(
                                    category_id,
                                    category_name,
                                    category_type
                                )

                                service = CategoryService()

                                result = service.update_by_categoryId(
                                    category_id,
                                    category_obj
                                )

                                if result > 0:
                                    print("Category updated successfully")
                                else:
                                    print("Category ID not found")


                            case 4:
                                print("\n========== DELETE CATEGORY ==========")

                                category_id = int(
                                    input("Enter category id to delete = "))
                                service = CategoryService()

                                result = service.deleteData(category_id)

                                if result > 0:
                                    print("Category deleted successfully")
                                else:
                                    print("Category ID not found")


                            case 5:
                                break


                            case _:
                                print("Invalid choice")
                case 4:
                    while True:

                        print("\n========== BUDGET MANAGEMENT ==========")
                        print("1. Add Budget")
                        print("2. View Budget")
                        print("3. Update Budget")
                        print("4. Delete Budget")
                        print("5. Back")

                        budget_choice = int(input("Enter your choice = "))                        
                        match budget_choice:
                            case 1:

                                print("Budget Management")
                                print("logged in user_id -",user_id)
                                budget_id=input("enter budget id  = ")
                                user_id=int(input("enter your user_id = "))
                                category_id=int(input("enter your category_id = "))
                                amount=float(input("enter your amount = "))
                                month=input("enter your month  = ")

                                budget_obj=budget(budget_id,user_id,category_id,amount,month)
                                service = BudgetService()
                                result = service.add_budget(budget_obj)
                                if result:
                                    print("budget added succesfully")
                            case 2:

                                print("\n========== VIEW BUDGET ==========")
                                service = BudgetService()
                                result = service.getdata()
                                if result:
                                    for row in result:
                                        print(row)
                                else:
                                    print("No budget found")


                            case 3:
                                print("\n========== UPDATE BUDGET ==========")
                                budget_id = int(input("Enter budget id to update = "))
                                amount = float(input("Enter new budget amount = "))                                
                                month = input("Enter new month = ")
                                
                                budget_obj = budget(
                                    budget_id,
                                    0,
                                    0,
                                    amount,
                                    month
                                )
                                service = BudgetService()
                                result = service.update_by_budget_id(
                                    budget_id,
                                    budget_obj
                                )
                                if result > 0:
                                    print("Budget updated successfully")

                                else:
                                    print("Budget ID not found")


                            case 4:

                                print("\n========== DELETE BUDGET ==========")

                                budget_id = input("Enter budget id to delete = ")                           
                                service = BudgetService()

                                result = service.deleteData(budget_id)
                                

                                if result > 0:
                                    print("Budget deleted successfully")

                                else:
                                    print("Budget ID not found")
                            case 5:
                                break
                            case _:
                                print("Invalid choice")

                case 5:

                    print("\n========== FINANCIAL SUMMARY ==========")

                    service = FinancialSummaryService()

                    total_income = service.get_total_income()
                    total_expense = service.get_total_expense()
                    total_budget = service.get_total_budget()

                    current_balance = total_income - total_expense
                    budget_remaining = total_budget - total_expense

                    print("\nTOTAL INCOME      =", total_income)
                    print("TOTAL EXPENSE     =", total_expense)
                    print("CURRENT BALANCE   =", current_balance)
                    print("TOTAL BUDGET      =", total_budget)
                    print("BUDGET REMAINING  =", budget_remaining)

                case 6:
                    while True:
                        print("\n========== REPORTS ==========")
                        print("1. MONTHLY INCOME")
                        print("2. MONTHLY EXPENSE")
                        print("3. CATEGORY-WISE EXPENSE")
                        print("4. INCOME VS EXPENSE")
                        print("5. BUDGET VS EXPENSE")
                        print("6. YEARLY FINANCIAL SUMMARY")
                        print("7. BACK")

                        report_choice = int(input("Enter your choice = "))
                        service = ReportService()
                        match report_choice:
                            case 1:
                                print("\n========== MONTHLY INCOME ==========")

                                result = service.monthly_income()

                                for row in result:
                                    print("MONTH =", row[0], "| TOTAL INCOME =", row[1])

                            case 2:
                                print("\n========== MONTHLY EXPENSE ==========")
                                result = service.monthly_expense()
                                for row in result:
                                    print("MONTH =", row[0], "| TOTAL EXPENSE =", row[1])

                            case 3:
                                print("\n========== CATEGORY-WISE EXPENSE ==========")
                                result = service.category_wise_expense()
                                for row in result:
                                    print("CATEGORY =", row[0], "| TOTAL EXPENSE =", row[1])

                            case 4:
                                print("\n========== INCOME VS EXPENSE ==========")
                                result = service.income_vs_expense()
                                print("TOTAL INCOME  =", result[0])
                                print("TOTAL EXPENSE =", result[1])
                                print("BALANCE       =", result[0] - result[1])


                            case 5:
                                print("\n========== BUDGET VS EXPENSE ==========")
                                result = service.budget_vs_expense()
                                print("TOTAL BUDGET  =", result[0])
                                print("TOTAL EXPENSE =", result[1])
                                print("REMAINING     =", result[0] - result[1])


                            case 6:
                                print("\n========== YEARLY FINANCIAL SUMMARY ==========")
                                result = service.yearly_financial_summary()
                                for row in result:
                                    print("YEAR =", row[0], "| TOTAL INCOME =", row[1])


                            case 7:
                                break

                            case _:
                                print("Invalid choice")                       

                

                case 7:
                    print("Logout")
                    break

                case _:
                    print("Invalid choice")




print("================================")
while True:
    print("""======================================
        PERSONAL FINANCE DASHBOARD
=======================================
1. REGISTER 
2. LOGIN 
3. EXIT """)
    choice=int(input("enter your choice = "))
    match choice:
        case 1:
            print("""Registration form""")
            user_id=int(input("enter user id  = "))
            user_name=input("enter user name = ")
            email=input("enter user email = ")
            password=input("enter your password  = ")
            service=UserService()
            user_obj=user(user_id,user_name,email,password)
            service.register(user_obj)
            print("user registered successfully")
        case 2:
            print("login user")
            user_id=int(input("enter your user id  = "))
            password=input("enter your passwrod = ")

            service=UserService()
            result=service.login(user_id,password)
            print(result)

            if result == "login successful":
                print("welcome to personal finance dashboard")
                home_dashboard(user_id)


            elif result == "User not registered":
                print("please register first.") 

            else:
                print("please enter the correct password ")
        case 3:
            print("Thank you for using personal finance dashboard")
            break
