class LinkedList:
    def __init__(self,value):
        self.data=value
        self.next=None

def TraverseLinkedList(head):
    temp=head
    while temp:
        print(temp.data,end='')
        if temp.next:
            print(' -> ',end="")
        temp=temp.next
    print()

def InsertBegin(head,val):
    newNode=LinkedList(val)
    newNode.next=head
    head=newNode

def InsertEnd(head,val):
    newNode=LinkedList(val)
    if head is None:
        return
    temp=head
    while temp.next is not None:
        temp=temp.next
    temp.next=newNode

def InsertAtPOS(head,val,pos):
    if pos<1:
        print('Enter a valid position !.')
        return
    
    newNode=LinkedList(val)
    if pos==1:
        newNode.next=head
        return
    
    temp=head
    for _ in range(pos-2):
        if temp.next is None:
            print('No element in this position !.')
            return
        temp=temp.next
    newNode.next=temp.next
    temp.next=newNode

def DeleteBegin(head):
    if head is None:
        print('Linked list is empty !.')
        return 
    temp=head
    head=head.next
    temp=None
    
def DeleteEnd(head):
    if head is None:
        print('Linkedlist is empty !.')
    temp=head
    while temp.next.next is not None:
        temp=temp.next
    temp.next=None

def DeleteAtPOS(head,pos):
    if head is None:
        print('LinkedList is empty !.')
    if pos==1:
        temp=head
        head=temp.next
        return
    


head=LinkedList(1)
head.next=LinkedList(2)
head.next.next=LinkedList(3)
head.next.next.next=LinkedList(4)

TraverseLinkedList(head)
InsertBegin(head,0)
# TraverseLinkedList(head)
# InsertEnd(head,5)
# InsertEnd(head,9)
# TraverseLinkedList(head)
# InsertAtPOS(head,10,0)
# InsertAtPOS(head,11,1)
# InsertAtPOS(head,12,3)
# DeleteEnd(head)
DeleteAtPOS(head,1)
TraverseLinkedList(head)
# print(head.data)