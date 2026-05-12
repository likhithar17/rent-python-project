## inputs we need from the user
#total rent
# total food ordered for snacking
# electricity units spent
# charge per unit
# number ofpersons living in room
## outputs we need to give the user
# total amount to be paid by the user

rent = float(input("Enter the hostel rent: "))
food = float(input("Enter the total food ordered for snacking: "))
electricity = float(input("Enter the total electricity units spent: "))
charge = float(input("Enter the charge per unit: "))
persons = int(input("Enter the number of persons living in the room: "))
total_bill = electricity * charge
total_amount = (rent + food + total_bill) / persons
print("Total amount to be paid by each person: ", total_amount)