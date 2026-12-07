# Asks user for their distance, peak time and if they are a student or not
user_name = input("Enter your name: ")
student = input("Are you a student? (yes/no): ")
distance = int(input("Enter the distance in kilometers: "))
peak_time = input("Is it peak time? (yes/no): ")


# verification of user input
if  distance <= 0:
    print("Distance can not be  zero or negative")

if student == ""  or peak_time == "" or user_name == "":
    print("please enter all the required information")


#checks if it is peak time
if peak_time == "yes" and student == "yes":
#calculates for the transport cost if it is peak time and adds discount 
    Discount_percent = 2.5
    Transport_fare = distance * 0.5
    Discount_amount = Transport_fare * (Discount_percent / 100) 
    User_fare = Transport_fare - Discount_amount
    print("User fare with discount:", User_fare)

# calculates for transport cost if it is not peak time but the user is a student and adds discount
elif student =="yes" and peak_time == "no":
    Discount_percent = 0.5
    Transport_fare = distance * 0.5
    Discount_amount = Transport_fare * (Discount_percent / 100) 
    User_fare = Transport_fare - Discount_amount
    print("User fare with discount:", User_fare)
#calculates for transport cost  if it is not peak time and the user is not a student
else:
    Transport_fare = distance * 0.5
    print("User fare no discount:", Transport_fare)
