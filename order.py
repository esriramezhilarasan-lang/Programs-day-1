


order_amount = float(input("Enter order amount: "))
location = input("Enter delivery location (local/national/international): ").lower()


shipping_cost = 0


if order_amount >= 1000:
    if location in ['local', 'national']:
        shipping_cost = 0
    elif location == 'international':
        shipping_cost = 500
    else:
        print("Invalid location entered.")
        exit()
else:
    if location == 'local':
        shipping_cost = 50
    elif location == 'national':
        shipping_cost = 100
    elif location == 'international':
        shipping_cost = 500
    else:
        print("Invalid location entered.")
        exit()


final_amount = order_amount + shipping_cost


print(f"Shipping Cost: {shipping_cost}")
print(f"Final Amount: {final_amount}")