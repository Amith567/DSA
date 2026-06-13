def insert_front(val):
    print(f"{val} Inserted front on the queue !.")
    array.insert(0,val)
def insert_last(val):
    print(f"{val} Inserted at the end of the queue !.")
    array.append(val)
def delete_frond():
    if len(array)==0:
        print("Deque is empty !.")
    else:
        print(f"{array[0]} Is deleted from queue !.")
        array.pop(0)
def delete_last():
    if len(array)==0:
        print("Deque is empty.")
    else:
        print(f"{array[-1]} Is deleted from queue !.")
        array.pop()

run=True
array=[]
while run:
    print("\nDoubleEnded Queue Operations\n".center(40,'*'))
    choice=int(input("1.Insert Front\n2.Insert Last\n3.Delete Front\n4.Delete Last\n5.Display\n6.Exit\n\nEnter your choice : "))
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
        if len(array)==0:
            print('Deque is empty !.')
        print(array)
    elif choice==6:
        exit()
    else:
        print("Invalid input, try again !")
        exit()
    iterate=input("Do you want to continue ? (y / n) : ").lower()
    run=(iterate=="y")
