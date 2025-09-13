def triangle_type(a, b, c):
    # Check validity
    if a + b <= c or a + c <= b or b + c <= a:
        return "Not a triangle ❌"

    # Check type
    if a == b == c:
        return "Equilateral 🔺"
    elif a == b or b == c or a == c:
        return "Isosceles 🔺"
    else:
        return "Scalene 🔺"

# Test it
a = float(input("Enter side a: "))
b = float(input("Enter side b: "))
c = float(input("Enter side c: "))

print(triangle_type(a, b, c))