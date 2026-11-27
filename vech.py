vehicle = input("enter vehicle type: ")
hours = int(input("enter parking hours: "))

if vehicle == "two wheeler":
   rate = 20
elif vehicle == "four wheeler":
   rate = 50 
elif vehicle == "heavy vehicle":
   rate = 100
else:
    rate = 0

fee = rate * hours 

print ("vehicle type:", vehicle)
print("parking hours:", hours)
print ("parking fee:", fee)