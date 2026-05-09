import heapq
from collections import defaultdict


class Graph:
    def __init__(self, vertices):
        self.vertices = vertices
        self.adj = defaultdict(list)

    def add_edge(self, u, v, w):
        self.adj[u].append((w, v))
        self.adj[v].append((w, u))          


class PrimMST:
    def __init__(self, graph, start):
        self.graph   = graph
        self.start   = start
        self.key     = {}
        self.parent  = {}
        self.in_mst  = {}

    def initialize(self):
        for v in self.graph.vertices:
            self.key[v]    = float('inf')
            self.parent[v] = None
            self.in_mst[v] = False
        self.key[self.start] = 0            

    def build_min_heap(self):
        heap = [(self.key[v], v) for v in self.graph.vertices if not self.in_mst[v]]
        heapq.heapify(heap)
        return heap

    def extract_min(self, heap):
        while heap:
            w, u = heapq.heappop(heap)
            if not self.in_mst[u]:
                return u
        return None

    def relax_neighbors(self, u, heap):
        for w, v in self.graph.adj[u]:
            if not self.in_mst[v] and w < self.key[v]:
                self.key[v]    = w          
                self.parent[v] = u         
                heapq.heappush(heap, (w, v))

    def run(self):
        self.initialize()
        heap = self.build_min_heap()

        while heap:
            u = self.extract_min(heap)      
            if u is None:
                break

            self.in_mst[u] = True           

            self.relax_neighbors(u, heap)   

        return self.parent

    def print_mst(self):
        print(f"{'Edge':<12} {'Weight':>6}")
        print("-" * 20)
        total = 0
        for v, u in self.parent.items():
            if u is not None:
                print(f"{u} -- {v}     {self.key[v]:>6}")
                total += self.key[v]
        print("-" * 20)
        print(f"{'Total MST Weight:':<12} {total:>6}")


vertices = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i']

g = Graph(vertices)

edges = [
    ('a','b', 4), ('a','h', 8),
    ('b','c', 8), ('b','h',11),
    ('c','i', 2), ('c','d', 7), ('c','f', 4),
    ('h','i', 7), ('h','g', 1),
    ('i','g', 6),
    ('g','f', 2),
    ('d','f',14), ('d','e', 9),
    ('e','f',10)
]

for u, v, w in edges:
    g.add_edge(u, v, w)

start = 'a'
prim  = PrimMST(g, start)
prim.run()

print(f"\nMST edges (Prim's, starting from '{start}'):\n")
prim.print_mst()