
print("DISCOUNT CALCULATOR")

amount = float(input("Enter purchase amount: "))

if amount < 2000:
    discount = amount * 5 / 100
elif amount <= 5000:
    discount = amount * 10 / 100
else:
    discount = amount * 15 / 100

final_amount = amount - discount

print("\n--- BILL DETAILS ---")
print("Purchase Amount: Rs.", amount)
print("Discount: Rs.", discount)
print("Final Amount: Rs.", final_amount)
