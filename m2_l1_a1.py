medical_cause=input("Do you have a medical cause? Y/N: ")
if(medical_cause=='Y' or 'y'):
    print("You are allowed to enter the exam")
else:
    attendance=int(input("Enter your attendence percentage"))
    if(attendance>75):
        print("You are allowed to enter the exam")
    else:
        print("You are not allowed to enter the exam")