"""---Recivier of organ--"""
import random

amount=0
def reci():
   while True:
        print("""1. BLOOD  ---
2. KIDNEY---
3. EYES -----
4. HEART -----
5. LIVER -----
6. LUNGS ----- 
""")
        organ=int(input("Which orgran wants to donate select 1 to 6 ="))
        match organ:
            case 1:
                blood=input("Which blood group you want = ")
                print("blood available or not")
                choose=["available","not Available"]
                status=random.choice(choose)
                print(f"'{status}'")
                if status.lower() == "available":
                    print("Blood is available ")
                    print("Dr. Sharma")
                    print("successfully added donation")
                    return blood ,"blood", "Recipient"
                else:
                    print("Blood is not available")
                    #amount=amount-1000
                    print("Now we will donate some money to you - 500")
                    return blood ,"blood", "Recipient"
            case 2:
                permiss=input("Enter yes/no for kidney = ")
                num=int(input("how manu kidney you want 1/2 = "))
                if permiss.lower() == "yes":
                    blood=input("Enter your blood grp = ")
                    print("Dr. Verma")
                    print("successfully add kidney ")
                    return blood,"kideny","Recipient"
                else:
                    print("Donation cancelled")
                    return "None","Kidney","Recipient"

            case 3:
                eyes=input("enter yes/no for eyes = ")
                num=int(input("enter how many eyes you want 1/2 = "))
                if eyes.lower() == "yes":
                    blood=input("Enter your blood grp = ")
                    print("Dr. Joshi")
                    print("successfully add eyes ")
                    return blood,"eyes","Recipient"
                else:
                    print("Donation cancelled")
                    return "None","eyes","Recipient"

            case 4:
                heart=input("enter yes/no for heart = ")
                if heart.lower() == "yes":
                    blood=input("Enter your blood grp = ")
                    print("Dr. Nagle")
                    print("successfully add heart")
                    return blood,"heart","Recipient"
                else:
                    print("Donation cancelled")
                    return "None","heart","Recipient"

            case 5:
                liver=input("enter yes/no for liver = ") 
                if liver.lower() == "yes":
                    blood=input("Enter your blood grp = ")
                    print("Dr. Jain")
                    print("successfully add liver ")
                    return blood,"liver","Recipientr"
                else:
                    print("Donation cancelled")
                    return "None","liver","Recipient"

            case 6:
                lungs=input("enter yes/no for lung = ")
                if lungs.lower() == "yes":
                    blood=input("Enter your blood grp = ")
                    print("Dr. Roy")
                    print("successfully add lungs ")
                    return blood,"lungs","Recipient"
                else:
                    print("Donation cancelled")
                    return "None","lungs","Recipient"
 
            case _:
                print("exit")
                break

