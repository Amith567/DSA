# read stock price for 5 days and return price of 3 and 5 day
list=[]
print("enter price of stock")
for i in range(5):
    value=int(input(f"enter value at day {i+1} : "))
    list.append(value)

print(f"price at day 3 is {list[2]}")
print(f"price at day 5 is {list[4]}")