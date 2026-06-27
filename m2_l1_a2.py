units=int(input("Enter the amount of units you used:"))

if(units>50):
    amount=units*5
    surcharge=20
elif(units>60):
    amount=20+(units-50)*10
    surcharge=40
elif(units>70):
    amount=40+(units-60)*20
    surcharge=80
else:
    print("Please use units more than 50")
total=amount+surcharge
print(f"The total amount you need to pay is {total}")