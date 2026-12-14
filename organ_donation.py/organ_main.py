"""Main Program for organ donation project  """
from details_list import details
from log_in import logger
from doctor_spec import doctor
from donor import donor
from recipient import reci
from receipt import print_receipt

name=None
age=0
address=None
phone_num=0

while True:
    print("==========ORGAN DONATION SYSTEM============")
    print("1. Details for all donation")
    print("2. logging ------")
    print("3. Doctor Specialist List--------")
    print("4. Donor--------")
    print("5. Recipient--------")
   
    choice=int(input("Enter your choice = "))
    match choice:
        case 1:
            details()
        case 2:
            name,age,phone_num,address,request=logger()
           
        case 3:
            if name==None:
                print("Please logging details first")
            else:
                doctor()
        case 4:
            if name==None:
                print("Please logging details first")
            else:
                blood,organ,request=donor()
                print_receipt(name,age,phone_num,address,blood,organ,request)

        case 5:
            if name==None:
                print("Please logging details first")
            else:
                blood,organ,request=reci() 
                print_receipt(name,age,phone_num,address,blood,organ,request)
                

