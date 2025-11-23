# Let us say your expense for every month are listed below,
# January - 2200
# February - 2350
# March - 2600
# April - 2130
# May - 2190
# Create a list to store these monthly expenses and using that find out,

# 1. In Feb, how many dollars you spent extra compare to January?
# 2. Find out your total expense in first quarter (first three months) of the year.
# 3. Find out if you spent exactly 2000 dollars in any month
# 4. June month just finished and your expense is 1980 dollar. Add this item to our monthly expense list
# 5. You returned an item that you bought in a month of April and
# got a refund of 200$. Make a correction to your monthly expense list
# based on this

expense_list=[2200,2350,2600,2130,2190]
result1=expense_list[1]-expense_list[0]
result2=expense_list[0]+expense_list[1]+expense_list[2]
result3=[]
for i in expense_list:
    if i==2000:
        result3.append(int(i))
expense_list.append(1980)
result4=expense_list[5]
expense_list[3]=expense_list[3]-200
result5=expense_list[3]
print(f"in februvary how many doller spent extra compare to januvary : {result1}")
print(f"total expense of first quater of the year (first 3 months) : {result2}")
print("no month has exactly 2000" if not result3 else f"month spended {result3}")
print(f"expense of june month is {result4}")
print(f"updated expense of april is {result5}")
        