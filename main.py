# Asks user for their distance and time

Name = input("Enter your name: ")
student = input("Are you a student? (yes/no): ")
distance = int(input("Enter the distance in kilometers: "))
peak_time = input("Is it peak time? (yes/no): ")


# verification of user inputs 
if  distance <= 0:
    print("Distance can not be  zero or negative")

if student =="" or name =="":
  print("Invalid inputs)


#checks if it is peak time
if peak_time == "yes" and student == "yes":
#calculates for the transport cost if it is peak time and adds discount percent
    Discount_percent = 2.5
    Transport_fare = distance * 0.5
    Discount_amount = Transport_fare * (Discount_percent / 100) 
    User_fare = Transport_fare - Discount_amount
    print("User fare with discount:", User_fare)
# calculates for transport cost if it is not peak time
else:
    Transport_fare = distance * 0.5
    print("User fare no discount:", Transport_fare)
