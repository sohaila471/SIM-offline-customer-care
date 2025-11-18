mobile_balance= 55
data= 1.0 
sms= 15
print( " Dear Customer welcome to SIM CUSTOMER CARE  ")
print(" for check Moble Balance click  1 ")
print( " for checking Data click 2 ")
print(" for cheking sms click 3")
print( " for Recharge click 4 ")
print(" to Exist click 5 ")

user_choice=int(input( " enter a number (1-5) : "))
if user_choice== 1:
    print(" your Balance is : " , mobile_balance, "Rupees") 
if user_choice==2 :
    print( " your data balance is:",data,"GB")
if user_choice==3 :
    print(" you hava " ,sms, " SMS ")
if user_choice==4:
    recharge_amount= int(input(" enter the amount of recharge :"))
    mobile_balance+= recharge_amount
    print(" Recharge successful! your new balance : ",mobile_balance,"Rs")
if user_choice==5:
    print(" Thank you")

