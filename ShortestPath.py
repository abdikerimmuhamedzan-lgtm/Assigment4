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

    def dijkstra(self, start):
        if start not in self.adj_list:
            return

        distances = {}
        previous = {}
        unvisited = []

        for vertex in self.adj_list:
            distances[vertex] = float('inf')
            previous[vertex] = None
            unvisited.append(vertex)

        distances[start] = 0

        while len(unvisited) > 0:
            current_vertex = None
            min_dist = float('inf')
            
            for vertex in unvisited:
                if distances[vertex] < min_dist:
                    min_dist = distances[vertex]
                    current_vertex = vertex

            if current_vertex is None:
                break

            unvisited.remove(current_vertex)

            for edge in self.adj_list.get(current_vertex, []):
                neighbor = edge[0]
                weight = edge[1]
                if neighbor in unvisited:
                    new_distance = distances[current_vertex] + weight
                    if new_distance < distances[neighbor]:
                        distances[neighbor] = new_distance
                        previous[neighbor] = current_vertex

        for vertex in self.adj_list:
            if distances[vertex] == float('inf'):
                print(f"Path {start} to {vertex}: Unreachable")
            else:
                path = []
                current = vertex
                while current is not None:
                    path.insert(0, current)
                    current = previous[current]
                
                print(f"Path {start} to {vertex}: Distance = {distances[vertex]}, Path = {' -> '.join(path)}")


g = Graph()
g.add_edge("A", "B", 4)
g.add_edge("A", "C", 2)
g.add_edge("B", "C", 1)
g.add_edge("B", "D", 5)
g.add_edge("C", "D", 8)
g.add_edge("C", "E", 10)
g.add_edge("D", "E", 2)

g.dijkstra("A")