def insert_front(val):
    print(f"{val} Inserted front on the queue.")
    array.insert(0,val)
def insert_last(val):
    print(f"{val} Inserted at the end of the queue.")
    array.append(val)
def delete_frond():
    if len(array)==0:
        print("Array is empty.")
    else:
        print(f"{array[0]} Is deleted from queue.")
        array.pop(0)
def delete_last():
    if len(array)==0:
        print("Array is empty.")
    else:
        print(f"{array[-1]} Is deleted from queue.")
        array.pop()

run=True
array=[]
while run:
    print(" * " * 15 + "\nDoubleEnded Queue Operations\n" + " * " *15)
    choice=int(input("1.Insert front()\n2.Insert last()\n3.Delete front()\n4.Delete last()\n5.View()\n\nEnter your choice : "))
    if choice==1:
        value=int(input("Enter the value : "))
        insert_front(value)
    elif choice==2:
        value=int(input("Enter the value : "))
        insert_last(value)
    elif choice==3:
        delete_frond()
    elif choice==4:
        delete_last()
    elif choice==5:
        print(array)
    else:
        print("Invalid input, try again !")
        exit()
    iterate=input("Do you want to continue ? (y / n) : ").lower()
    run=(iterate=="y")
