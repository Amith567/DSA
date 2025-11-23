# Create a list of all odd numbers between 1 and a max number. Max number is something you need to take from a user using input() function

max_num=int(input("enter a number  : "))
odd_list=[]
for i in range (1,max_num):
    if i%2!=0:
        odd_list.append(i)
print(f"odd no upto {max_num} is : {odd_list}")