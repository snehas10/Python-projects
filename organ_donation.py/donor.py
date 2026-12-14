"""Donor can donate organ with our system"""


a=0
def donor():
    while True:
        print("""1. BLOOD DONATION ---
2. KIDNEY DONATION---
3. EYES DONATION-----
4. HEART DONATON-----
5. MONEY DONATION----- 
6. LIVER DONATION-----
7. LUNGS DONAITON----- 
""")
        number=int(input("Which orgran wants to donate select 1 to 7 = "))
        match number:
            case 1:
                blood=input("Enter your blood group = ")
                print("blood is successfully added")
                print("Dr.sharma")
                return blood ,"blood", "donor"

                
            case 2:
                permiss=input("Enter yes/no for kidney donate = ")
                
                if permiss.lower() == "yes":
                    blood=input("Enter your blood grp = ")
                    print("successfully add donation ")
                    print("Dr.Verma")
                    return blood,"kidney","donor"
                else:
                    print("Donation cancelled")
                    return "None","Kidney","donor"
            

            case 3:
                eyes=input("enter yes/no for eyes donation = ")
                if eyes.lower() == "yes":
                    blood=input("Enter your blood grp = ")
                    print("successfully add donation ")
                    print("Dr. Joshi")
                    return blood,"eyes","donor"
                else:
                    print("Donation cancelled")
                    return "None","eyes","donor"

            case 4:
                heart=input("enter yes/no for heart donation = ")
                if heart.lower() == "yes":
                    blood=input("Enter your blood grp = ")
                    print("successfully add donation ")
                    print("Dr. Nagle")
                    return blood,"heart","donor"
                else:
                    print("Donation cancelled")
                    return "None","heart","donor"


            case 5:
                money=input("enter yes/no for monyer donation = ")
                amount=int(input("how much money you want to donate = "))
                a=a+amount
                print("successfull add donation")
                print("Dr. Patidar")
                return money,"money","donor"

            case 6:
                liver=input("enter yes/no for liver donation = ") 
                if liver.lower() == "yes":
                    blood=input("Enter your blood grp = ")
                    print("successfully add donation ")
                    print("Dr. Jain")
                    return blood,"liver","donor"
                else:
                    print("Donation cancelled")
                    return "None","liver","donor"


            case 7:
                lungs=input("enter yes/no for lung donation = ")
                if lungs.lower() == "yes":
                    blood=input("Enter your blood grp = ")
                    print("successfully add donation ")
                    print("Dr. Roy")
                    return blood,"lungs","donor"
                else:
                    print("Donation cancelled")
                    return "None","lungs","donor"


            case _:
                print("exit")
                break

            

                




        