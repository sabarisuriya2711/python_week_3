class Graph:
    def __init__(self,edges):
        self.edges = edges
        self.graph_d = {}
        for start, end in self.edges:
            if start in self.edges:
                self.graph_d[start].append(end)
            else:
                self.graph_d[start] = [end]
        print("Graph dictionay",self.graph_d)

    def get_path(self,start,end,path=[]):
        path = path + [start]
        if start == end:
            return [path]

        if start not in self.graph_d:
            return []

        paths = []

        for node in self.graph_d[start]:
            if node not in path:
                new_paths = self.get_path(node,end,path)
                for p in new_paths:
                    paths.append(p)
        return paths

    def get_shortest_path(self,start,end,path=[]):

        path = path + [start]

        if start == end:
            return [path]

        if start not in self.graph_d:
            return None

        shortest_paths = None
        for node in self.graph_d[start]:
            if node not in path:
                sp = self.get_shortest_path(node,end,path)
                if sp:
                 if sp is None or len(sp) < len(shortest_paths) :
                    shortest_paths = sp

        return shortest_paths




if __name__ == '__main__':
    routes = [
        ("Mumbai","pairs"),
        ("Mumbai", "dubai"),
        ("pairs", "dubai"),
        ("pairs", "New york"),
        ("dubai", "New York"),
        ("New York", "toronto")
       ]

    g = Graph(routes)

    start = "Mumbai"
    end = "New York"
    print(f"Shortesh path between {start} and {end}",g.get_shortest_path(start,end))

