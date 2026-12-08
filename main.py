# Asks user for their distance, peak time and if he or she is a student or not
user_name = input("Enter your name: ")
student = input("Are you a student? (yes/no): ")
distance = float(input("Enter the distance in kilometers: "))
peak_time = input("Is it peak time? (yes/no): ")


# verification of user inputs
if  distance <= 0 :
    print("Distance can not be  zero or negative")
elif student == ""  or peak_time == "" or user_name == "":
    print("please enter all the required information")
elif student != "yes" and student != "no":
    print("please enter yes or no for student")
elif peak_time != "yes" and peak_time != "no":
    print("please enter yes or no for peak time")
else:
    print("Thank you for providing the right information. Calculating your fare...")


    #checks if it is peak time and the user is a student and calculates the transport cost and adds discount
    if peak_time == "yes" and student == "yes":
        Transport_fare = distance * 1.5
        Discount_percent = 0.5
        Discount_amount = Transport_fare * (Discount_percent / 100) 
        User_fare = Transport_fare - Discount_amount
        print(user_name," your fare with discount: GH₵", User_fare)

    # calculates for transport cost if it is not peak time but the user is a student and adds discount
    elif student =="yes" and peak_time == "no": 
        Discount_percent = 0.5
        Transport_fare = distance * 2.5
        Discount_amount = Transport_fare * (Discount_percent / 100) 
        User_fare = Transport_fare - Discount_amount
        print(user_name," your fare with discount: GH₵", User_fare)
    #calculates for transport cost  if it is not peak time and the user is not a student
    elif student == "no" and peak_time == "yes":
        Transport_fare= distance * 3.5
        discount_percent = 0.5
        Discount_amount = Transport_fare * (discount_percent / 100)
        User_fare = Transport_fare - Discount_amount
        print(user_name," your fare with no discount: GH₵", User_fare)
    else:
        Transport_fare = distance * 4.5
        print(user_name," your fare with no discount: GH₵", Transport_fare)
