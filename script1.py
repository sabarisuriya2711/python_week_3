class Node:
    def __init__(self,data=None,next=None):
        self.data = data
        self.next = next

class Linkedlist:
    def __init__(self):
        self.head = None

    def insert_at_begining(self, data):
        newnode = Node(data,self.head)
        self.head = newnode

    def print(self):
        if self.head is None:
            print("The linked list is empty")
            return

        itr = self.head
        llstr = ""
        while itr:
            llstr += str(itr.data) + '-->'
            itr = itr.next
        print(llstr)

    def insert_at_end(self,data):
      if self.head is None:
          self.head = Node(data,None)
          return
      itr = self.head
      while itr.next:
            itr = itr.next
      itr.next = Node(data,None)

    def insert_values(self,data):
        self.head = None
        for data in data:
          self.insert_at_end(data)

    def get_length(self):
        itr = self.head
        count= 0
        while itr:
            count+=1
            itr = itr.next
            return count
    def remove_at(self,index):
        if index<0 or index>self.get_length():
            raise Exception("index out of range")

        if  index==0:
            self.head = self.head.next
            return
        count=0
        itr = self.head
        while itr:
            if count==index-1:
                itr.next=itr.next.next
                break
            itr = itr.next
            count+=1

ll= Linkedlist()
ll.insert_values(["suriya","loves","varsha","darling"])
print("Length:",ll.get_length())
ll.print()
ll.remove_at(3)
ll.print()