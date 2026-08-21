purchase_amount = int(input("Enter purchase amount :"))
member = input("Are you a member?")

if purchase_amount >= 5000 or member == ("yes"):
    print("Discount available")

else:
    print("No discount")