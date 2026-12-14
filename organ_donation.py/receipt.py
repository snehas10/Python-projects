"""receipt of all donation """
from datetime import datetime

def print_receipt(name, age, phone_num, address, blood, organ, request):


    now=datetime.now()

    date=now.strftime("%d-%m-%Y")
    time=now.strftime("%I:%M:%S:%p")

    print("\n" + "=" * 40)
    print("      ORGAN DONATION RECEIPT")
    print("=" * 40)
    
    print(f"Date         : {date}")
    print(f"Time         : {time}")


    print(f"Role         : {request}")
    print(f"Name         : {name}")
    print(f"Age          : {age}")
    print(f"Phone Number : {phone_num}")
    print(f"Address      : {address}")
    print(f"Blood Group  : {blood}")
    print(f"Organ        : {organ}")

    print("=" * 40)
    print("Registration Successful!")
    print("Thank you for using our system.")
    print("=" * 40)