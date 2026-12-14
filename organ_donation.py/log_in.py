"""Logging the organ donation page """
name=""
age=0
phone_num=0
adddress=""
request=""
    
def logger():
        name=input("Enter your name = ")
        age=int(input("Enter your age = "))
        phone_num=int(input("Enter your phone number = "))
        address=input("Enter your address with house number = ")
        request=input("enter your are donor or recipient = ")
    
        return name,age,phone_num,address,request



