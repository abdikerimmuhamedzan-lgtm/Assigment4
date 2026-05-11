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

    def dfs(self, start):
        visited = []
        order = []

        def dfs_recursive(v):
            visited.append(v)
            order.append(v)
            for edge in self.adj_list.get(v, []):
                neighbor = edge[0]
                if neighbor not in visited:
                    dfs_recursive(neighbor)

        if start in self.adj_list:
            dfs_recursive(start)
        
        print("DFS:", " -> ".join(order))

    def bfs(self, start):
        if start not in self.adj_list:
            return

        visited = [start]
        queue = [start]
        order = []

        while len(queue) > 0:
            v = queue.pop(0)
            order.append(v)
            for edge in self.adj_list.get(v, []):
                neighbor = edge[0]
                if neighbor not in visited:
                    visited.append(neighbor)
                    queue.append(neighbor)
                    
        print("BFS:", " -> ".join(order))

g = Graph()
g.add_edge("A", "B", 4)
g.add_edge("A", "C", 2)
g.add_edge("B", "C", 1)
g.add_edge("B", "D", 5)
g.add_edge("C", "D", 8)

g.dfs("A")
g.bfs("A")