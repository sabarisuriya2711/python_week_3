class Node:
    def __init__(self,data=None):
        self.data = data
        self.pointer = None

class Linkedlist:
    def __init__(self):
        self.head = None

    def add(self,data):
        Newnode = Node(data)

        if self.head is None:
            self.head = Newnode
        else:
            cur = self.head
            while cur.pointer is not None:
                cur = cur.pointer
            cur.pointer = Newnode

    def print(self):
        cur = self.head
        while cur is not None:
            print(cur.data,end=" ")
            cur = cur.pointer
        print()

    def remove(self, data):
        if self.head is None:
            print("The linked list is empty")


        if self.head.data == data:
            self.head = self.head.pointer

        cur = self.head
        while cur.pointer is not None and cur.pointer.data != data:
            cur = cur.pointer

        if cur.pointer is not None:
            cur.pointer = cur.pointer.pointer
        else:
             print(data,"is not present in the linked list")

linkedlist = Linkedlist()
linkedlist.remove()
linkedlist.print()
