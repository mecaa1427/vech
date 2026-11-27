vehicle = input("enter vehicle type: ")
hours = int(input("enter parking hours: "))
number = int(input("enter vehicle number: "))
num = int(input("enter number of vehicles: "))

if vehicle == "two wheeler":
   rate = 20
elif vehicle == "four wheeler":
   rate = 50 
elif vehicle == "heavy vehicle":
   rate = 100
else:
    rate = 0

fee = rate * hours 
revenue = fee * num

print ("vehicle type:", vehicle)
print("parking hours:", hours)
print ("parking fee:", fee)
print("vehicle number:", number)
print("number of vehicles:", num)
print("total revenue:", revenue)