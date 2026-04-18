print("Select the type of ride: ")
print("1 . Bike")
print("2 . Car")

choice = int(input("Enter your choice: "))
if (choice == 1):
    print("What type of bike?")
    print("1 . Bullet bike")
    print("2 . Sports bike")

    choice1 = int(input("Enter your custom choice: "))   
    if choice1 == 1:
      print("You have selected Bullet bike . Enjoy your ride!") 
    else:
        print("You have selected Sports bike . Enjoy your ride!") 
else:
   print("What type of car?")
   print("1 . SUV")
   print("2 . Sedan")

   choice2 = int(input("Enter your custom choice: "))
   if choice2 == 2:
    print("You have selected SUV . Enjoy your ride!")
   else:
    print("You have selected Sedan . Enjoy your ride!")