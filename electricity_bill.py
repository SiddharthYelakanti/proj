units = int(input("Enter the number of units consumed: "))

if(units < 50):  #for the first 50 units it is 10 rs per unit
    amount = units * 10
    tax = 25

elif(units <= 100 ): #for the next 50 units it is 13 rs per unit
    amount  = (50*10) + ((units-50) *13)
    tax = 35    

else: #after 100 units it is 15 rs per unit 
    amount = (50*10) + (50*13) + ((units-100)*15) 
    tax = 50

total =  amount + tax
print("You electcicty bill is : ", total)    

