def push(ite):
    print(f"{ite} pushed into array.")
    array.append(ite)
def pop():
    if len(array)==0:
        print("Stack is empty.")
    else:
        print(f"{array[-1]} Item removed.")
        array.pop()
def display():
    print(array)
def is_empty():
    if len(array)==0:
        print("Stack is empty.")
def top():
    print(f"array[0] is top of stack.")


array=[]
run=True
while run:
    print("*" * 10+"\nStack Operations\n"+"*" * 10)
    print("1.Push()\n2.Pop()\n3.View()\n4.Top()\n5.IsEmpty()\n6.Exit()")
    choice=int(input("Enter your choice : "))
    if choice==1:
        item=int(input("Enter the item : "))
        push(item)
    elif choice==2:
        pop()
    elif choice==3:
        display()
    elif choice==4:
        top()
    elif choice==5:
        is_empty()
    elif choice==6:
        print()
        exit()
    else:
        print("Invalid choice !.")

    run=input("Do you want to continue (y / n) ? :  ")
    run=True if run=='y' else False



