print("Select your ride: ")
print(" 1. Motorcycle")
print("2. Car")
ride=int(input("Select your ride: "))

if(ride==1):
    print("Which type bike of do you want to use? ")
    print("1. Kawasaki Ninja H2r")
    print("2. BMW Sr 100")
    bike=int(input("Enter the type of bike you want to use: "))
    if(bike==1):
        print("Your ride is Kawasaki Ninja H2r")
    else:
        print("Your ride is a BMW Sr 100")
elif(ride==2):
    print("Which type of car do you want to use? ")
    print("1. BMW M4 2022 comp.")
    print("2. Porche 911 Gt3 r8 spyder")
    car=int(input("Enter the type of car you want to use: "))
    if(car==1):
        print("Your ride is a BMW M4 2022 comp.")
    else:
        print("Your ride is a Porche 911 Gt3 r8 spyder")
