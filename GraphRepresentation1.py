class Graph:
    def __init__(self):
        self.adj_list = {}

    def add_vertex(self, v):
        if v not in self.adj_list:
            self.adj_list[v] = []

    def add_edge(self, v, w, weight):
        if v not in self.adj_list:
            self.add_vertex(v)
        if w not in self.adj_list:
            self.add_vertex(w)
        self.adj_list[v].append([w, weight])
        self.adj_list[w].append([v, weight])

    def print_graph(self):
        for vertex in self.adj_list:
            edges = []
            for edge in self.adj_list[vertex]:
                edges.append(f"({edge[0]}, {edge[1]})")
            print(f"{vertex}: {', '.join(edges)}")


g = Graph()

g.add_vertex('A')
g.add_vertex('B')
g.add_vertex('C')
g.add_vertex('D')
g.add_vertex('E')
g.add_vertex('F')

g.add_edge('B', 'A', 14)
g.add_edge('C', 'B', 15)
g.add_edge('D', 'C', 11)
g.add_edge('E', 'C', 1)
g.add_edge('F', 'B', 8)
g.add_edge('A', 'C', 6)
g.add_edge('D', 'E', 1)

g.print_graph() 