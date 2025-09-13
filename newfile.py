# Movie Ticket Price Calculator

age = int(input("Enter your age: "))
student = input("Are you a student? (yes/no): ").lower()

# Base price based on age
if age < 12:
    price = 100
elif age <= 18:
    price = 150
else:
    price = 200

# Apply discount if student
if student == "yes":
    price = price * 0.8   # 20% discount

print("Final Ticket Price: ₹", int(price))


        
