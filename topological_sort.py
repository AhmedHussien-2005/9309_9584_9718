from collections import defaultdict

class Graph:
    def __init__(self, vertices):
        self.V = vertices
        self.adj = defaultdict(list)

    def add_edge(self, u, v):
        self.adj[u].append(v)

    def _dfs(self, node, visited, stack):
        visited.add(node)
        for neighbor in self.adj[node]:
            if neighbor not in visited:
                self._dfs(neighbor, visited, stack)
        stack.append(node)          

    def topological_sort(self):
        visited = set()
        stack = []

        for node in range(self.V):
            if node not in visited:
                self._dfs(node, visited, stack)

        return reversed(stack)          


g = Graph(8)                        
edges = [(7,5),(7,6),(5,2),(5,4),(6,4),(6,3),(2,1),(3,1),(1,0)]

for u, v in edges:
    g.add_edge(u, v)

result = g.topological_sort()
print("Topological Sort :", *result)