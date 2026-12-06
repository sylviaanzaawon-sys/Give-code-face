#Ask the user to enter the transfer amount
Amount = float(input("Enter Amount to send: "))
#Check if the amount is invalid
if Amount <0 or Amount == 0:
      print("Error: Invalid transfer amount")
else:
    #Determine the transaction fee
    if Amount <= 100:
        fee = 1
    elif Amount <= 1000:
        fee = 5
    else:
        fee = 10
#Calculate the total amount
total = Amount + fee
#Display the results
print("Transfer Amount: cedis", Amount)
print("Transaction fee: cedis", fee)
print("Total amount: cedis", total)