# Day 1: Shopping Bill Calculator
# Calculates the total bill and applies a 10% discount for bills of ₹1,000 or more.

name = input("Enter the name: ")
product_name = input("Enter the product name: ")
product_price = float(input("Enter the product price: "))
quantity = int(input("Enter the quantity: "))

total = product_price * quantity

if total >= 1000:
    discount = total * 10 / 100
    print("Your bill has a 10% discount")
else:
    discount = 0
    print("Sorry! No discount is available")

final_bill = total - discount

print(f"Name: {name}")
print(f"Product name: {product_name}")
print(f"Product price: {product_price}")
print(f"Quantity: {quantity}")
print(f"Discount: {discount}")
print(f"Final bill: {final_bill}")
