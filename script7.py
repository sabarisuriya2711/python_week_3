class Treenode:
    def __init__(self, location):
        self.location = location
        self.children = []
        self.parent = None

    def add_child(self, child):
        child.parent = self
        self.children.append(child)

    def get_level(self):
        level = 0
        p = self.parent
        while p:
            level += 1
            p = p.parent
        return level

    def print_tree(self, level):
      if self.get_level() == level:
         spaces = " " * self.get_level() * 3
         prefix = spaces + "|__"
         print(prefix + self.location)
      for child in self.children:
            child.print_tree(level)

def build_location_tree():

    root = Treenode("Global")

    india = Treenode("India")
    USA = Treenode("USA")

    Gujarat = Treenode("Gujarat")

    Gujarat.add_child(Treenode("Ahmedabad"))
    Gujarat.add_child(Treenode("Baroda"))

    Karnataka = Treenode("Karnataka")

    Karnataka.add_child(Treenode("Bangluru"))
    Karnataka.add_child(Treenode("Mysore"))

    Jersey = Treenode("New Jersey")

    Jersey.add_child(Treenode("Princetion"))
    Jersey.add_child(Treenode("Trenton"))

    California = Treenode("California")

    California.add_child(Treenode("San Fracisco"))
    California.add_child(Treenode("Mountian View"))
    California.add_child(Treenode("Palo Alto"))

    india.add_child(Gujarat)
    india.add_child(Karnataka)

    USA.add_child(Jersey)
    USA.add_child(California)

    root.add_child(india)
    root.add_child(USA)

    return root

if __name__ == '__main__':
    root = build_location_tree()
    root.print_tree(2)