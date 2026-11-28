from sys import prefix


class TreeNode:
    def __init__(self,data):
        self.data = data
        self.children = []
        self.parent = None

    def add_child(self,child):
        child.parent=self
        self.children.append(child)

    def print_tree(self):
        space = " " * self.get_level() * 3
        prefix = space + "|__" if self.data else ""
        print(prefix + self.data)
        for child in self.children:
           child.print_tree()

    def get_level(self):
        level = 0
        p = self.parent
        while p:
            level += 1
            p = p.parent
        return level

def build_product_tree():
    root = TreeNode("electronics")

    laptop = TreeNode("laptop")
    laptop.add_child(TreeNode("Acer"))
    laptop.add_child(TreeNode("HP"))
    laptop.add_child(TreeNode("Dell"))

    cell_phone = TreeNode("cell_phone")
    cell_phone.add_child(TreeNode("IQ"))
    cell_phone.add_child(TreeNode("vivo"))
    cell_phone.add_child(TreeNode("Oppo"))

    tv = TreeNode("tv")
    tv.add_child(TreeNode("LG"))
    tv.add_child(TreeNode("samsung"))

    root.add_child(laptop)
    root.add_child(cell_phone)
    root.add_child(tv)
    print(tv.get_level())

    return root


if __name__=="__main__":
    root = build_product_tree()
    print(root.get_level())
    root.print_tree()
    pass
