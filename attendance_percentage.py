att_percent = float(input("Enter the attendance percentage: "))
if att_percent < 75:
    medical_cause = input("Do you have a medical cause?:  ")
    if medical_cause == 'yes':
        print("You are allowed to write the exam")
    else:
        print("You are not allowed to write the exam")
else:
    print("Congratulations! Your attendance percentage is above 75%. Hence, you are allowed to write the exam.")
          
