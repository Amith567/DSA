def enque(value):
    print(f"{value} Added to the array.")
    array.append(value)
def deque():
    if len(array)==0:
        print("Array is empty.")
    else:
        print(f"{array[-1]} Is deleted from array.")
        array.pop()
def display():
    if len(array)==0:
        print("Array is empty.")
    else:
        print(array)
array=[]
run=True
while run:
    print("*" * 10 + "\nQueue Operations\n" + "*" * 10)
    choice=int(input("1.Enque()\n2.Deque()\n3.Display()\n4.Exit()\nEnter your choice : "))
    if choice==1:
        item=int(input("Enter the number : "))
        enque(item)
    elif choice==2:
        deque()
    elif choice==3:
        display()
    elif choice==4:
        exit()
    else:
        print("Invalid value !.")
    answer=input("Do you want to continue ? (y / n) : ")
    run=(answer=='y')
