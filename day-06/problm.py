# s = int(input("enter the value:"))
# pen_cost = int(input("enter the value:"))
# pencil_cost = int(input("enter the value:"))
# total_pens = s//pen_cost
# remaining_amount = s % pen_cost
# print("total pens he can buy with his money:",total_pens)
# print ("remaining amount after he boughts pens:",remaining_amount)

# #what if he has to buy 5 pens and 3 pencils and a 2 scale how much remaining he gets and
# s = int(input("enter the value:"))
# one_pen = 3
# one_pencil = 4
# one_scale = 9
# total_spend = 5*one_pen + 3*one_pencil + 2*one_scale
# remaining_amount = s % total_spend
# print("total remaining he has after the spends",remaining_amount)

#conditional statements------------------------------------------------------------------
Amount = int(input("enter the value:"))
B = 150
M = 120
if ( Amount >= B):
    print("he will eat biryani cause he got enough amount to bought biryani")
    
elif (Amount >= M):
    print("he will eat biryani cause he got enough amount to bought meals")
else:
    print("he can't buy both cause he don't have enough")
