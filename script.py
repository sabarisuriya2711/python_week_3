class Treenode:
    def __init__(self,name,designation):
        self.name = name
        self.designation = designation
        self.children = []
        self.parent = None

    def add_child(self,child):
        child.parent = self
        self.children.append(child)

    def get_level(self):
        level = 0
        p = self.parent

        while p:
            level += 1
            p = p.parent

        return level

    def print_tree(self,mode):
        spaces = " " * (self.get_level()) * 3
        prefix = spaces + "|__" if self.parent else ""
        if mode == "name":
            print(prefix + self.name)
        elif mode == "designation":
            print(prefix + self.designation)
        elif mode == "both":
            print(prefix + self.name +"(" + self.designation + ")")
        else:
            raise ValueError("Invalid mode")

        for child in self.children:
            child.print_tree(mode)



def build_management_tree():

    root = Treenode("Nilupul","CEO")

    chinmay = Treenode("chinmay","CTO")
    vishwa = Treenode("Vishwa", "Infrastructure Head")
    Aamir = Treenode("Aamir", "Application  Head")

    chinmay.add_child(vishwa)
    chinmay.add_child(Aamir)



    vishwa.add_child(Treenode("Dhaval","cloud Manager"))
    vishwa.add_child(Treenode("Abhijit","App Manager"))


    Gels = Treenode("Gels","HR Head")
    Gels.add_child(Treenode("Peter","Recruitment Manager"))
    Gels.add_child(Treenode("Waqas","Policy Manager"))

    root.add_child(chinmay)
    root.add_child(Gels)

    return root

if __name__=='__main__':
    root_node = build_management_tree()
    root_node.print_tree('name')
    root_node.print_tree("designation")
    root_node.print_tree("both")

    pass