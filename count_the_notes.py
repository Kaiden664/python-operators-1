amount = int(input("please enter the ammount that you would like to withdraw:"))
bill_1 = amount//100
bill_2 = (amount%100)//50
bill_3 = ((amount%100)%50)//10
print("bill of 100 dollars:", bill_1)
print("bill of 50 dollars:", bill_2)
print("bill of 20 dollars:", bill_3)
