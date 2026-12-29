print("\n============================ ")
print("HOSPITAL APPOINTMENT SYSTEM")
print("============================== ")
name = input("Enter Patient Name: ")
age = int(input("Enter the age: "))
card=input("Do you have Health Card(yes/no): ")
wait=int(input("How many day have you been waiting: "))
fee=500
print("\n-----APPOINTMENT DETAILS-----")
print("Patient Name: ",name)
print("Age: ",age)
print("Health Card: ",card)
print("Appointment Fee: ",fee)
if age<=1:
    print("Invalid Age")
else:
    print("Valid Age")
if card=="no":
    print("Health card required")
else:
    print("Access Granted")
if wait>=30:
    print("Priority Appointment")
else:
    print("regular Appointment")