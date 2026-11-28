class BST:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

    def add_child(self, data):
        if self.data == data:
            return

        if data < self.data:
            if self.left:
                self.left.add_child(data)
            else:
                self.left = BST(data)
        else:
            if self.right:
                self.right.add_child(data)
            else:
                self.right = BST(data)

    def in_order_travarsal(self):
        elements = []
        # visit left
        if self.left:
            elements += self.left.in_order_travarsal()

        # visit node
        elements.append(self.data)


        if self.right:
            elements += self.right.in_order_travarsal()

        return elements

    def search(self, val):
      if self.data == val:
          return True

      if val < self.data:
            if self.left:
             return self.left.search(val)

            else:
             return False

      if val > self.data:
            if self.right:
              return self.right.search(val)

            else:
              return False

    def find_min(self):
      if self.left is None:
            return self.data
      else:
            return self.left.find_min()

    def find_max(self):
      if self.right is None:
            return self.data
      else:
            return self.right.find_max()

    def delete(self, val):
        if val < self.data:
            if self.left:
                self.left = self.left.delete(val)
        elif val > self.data:
            if self.right:
                self.right = self.right.delete(val)
        else:
            if self.left is None and self.right is None:
                return None
            if self.left is None:
                return self.right
            if self.right is None:
                return self.left
            max_val = self.left.find_max()
            self.data = max_val
            self.left = self.left.delete(max_val)
        return self





def build_bst(elements):
    print("Building BST all the elements ",elements)
    root = BST(elements[0])

    for i in range(1,len(elements)):
        root.add_child(elements[i])

    return root

if __name__ == "__main__":
    num = [17,4,1,20,9,23,18,34]
    tree = build_bst(num)
    tree.delete(20)
    print("After delete 20",tree.in_order_travarsal())
    tree.delete(18)
    print("After delete 18", tree.in_order_travarsal())


