def stack_push(val):
    stack.append(val)
    print(f'{val} push into stack succesfully !.'.upper())

def stack_pop():
    if len(stack)==0:
        print('Stack is empty !.'.upper())
    else:
        val=stack.pop()
        print(f'{val} pop from stack succesfully !.'.upper())

def stack_display():
    if len(stack)==0:
        print('stack is empty !.'.upper())
    else:
        print('elements : '.upper(),end='-> ')
        for i in range(len(stack)):
            print(stack[i],end=' ')
        print()

def stack_top_element():
    if len(stack)==0:
        print('stack is empty !.'.upper())
    else:
        print(f'{stack[-1]} is the top element !.'.upper())

def stack_is_empty():
    if len(stack)==0:
        print("Stack is empty.".upper())
    else:
        print('stack is not empty !.'.upper())

stack=[]
run=True
while run:
    print('Stack Operations'.center(30,'-').upper())
    print("1.Push\n2.Pop\n3.Display\n4.Top element\n5.Is Empty\n6.Exit".upper())
    choice=int(input("Enter your choice : ".upper()))
    if choice==1:
        val=int(input("Enter the value : ".upper()))
        stack_push(val)
    elif choice==2:
        stack_pop()
    elif choice==3:
        stack_display()
    elif choice==4:
        stack_top_element()
    elif choice==5:
        stack_is_empty()
    elif choice==6:
        exit()
    else:
        print("Invalid choice !.".upper())
    run=input("Do you want to continue (y / n) ? :  ".upper())
    run=True if run=='y' else False



