# Bonus calculator based on years of experience

experience = int(input("Enter your years of experience: "))

if experience < 1:
    bonus = 0   # No bonus
elif experience <= 3:
    bonus = 5000
elif experience <= 5:
    bonus = 10000
elif experience <= 10:
    bonus = 20000
else:
    bonus = 50000

print(f"Your bonus is: ₹{bonus}")