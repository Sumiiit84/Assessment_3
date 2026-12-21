class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        
class SLL:
    def __init__(self):
        self.head = None
    
    def append(self, data):
        temp = Node(data)
        if self.head == None:
            self.head = temp
            return
        else:
            t1 = self.head
            while t1.next != None:
                t1 = t1.next
            
            t1.next = temp
    
    def middle(self):
        slow = self.head
        fast = self.head
        while(fast and fast.next ):
            slow = slow.next
            fast = fast.next.next
        print("Find Middle data :- " , slow.data)
        
    def display(self):
        temp = self.head
        while(temp != None):
            print(temp.data , end=' -> ')
            temp = temp.next
        print("NULL")

obj = SLL()
obj.append(1)
obj.append(2)
obj.append(3)
obj.append(4)
obj.append(5)
obj.append(6)
obj.display()
obj.middle()