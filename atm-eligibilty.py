balance = int(input("Enter the Balance :"))
withdraw = int(input("Enter the Withdrawl amount :"))

if withdraw <= balance :
    print ("Withdrawal successful")

else:
    print("Insufficient balance")