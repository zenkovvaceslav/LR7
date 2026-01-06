class Graf:
    def __init__(self, name):
        self.name = name
        self.children = []

    def add(self, child):
        self.children.append(child)

class AdjacencyList:
    def __init__(self):
        self.adj = {}

    def build_from_root(self, root):
        stack = [(root, None)]
        while stack:
            node, parent = stack.pop()
            if parent:
                self.adj.setdefault(parent.name, []).append(node.name)
            if node.name not in self.adj:
                self.adj[node.name] = []
            for child in node.children:
                stack.append((child, node))

    def to_materialized_path(self):
        paths = {}
        queue = [(k, k) for k in self.adj if not any(k in v for v in self.adj.values())]
        visited = set()
        while queue:
            node, path = queue.pop(0)
            if node in visited:
                continue
            visited.add(node)
            paths[node] = path
            for child in self.adj.get(node, []):
                queue.append((child, path + "/" + child))
        return MaterializedPath(paths)

    def __repr__(self):
        return f"AdjacencyList({self.adj})"

class MaterializedPath:
    def __init__(self, paths=None):
        self.paths = paths if paths else {}

    def to_adjacency_list(self):
        adj = {}
        for node in self.paths:
            adj[node] = []
        for path in self.paths.values():
            parts = path.split("/")
            for i in range(len(parts) - 1):
                adj[parts[i]].append(parts[i + 1])
        return AdjacencyListFromDict(adj)

    def __repr__(self):
        return f"MaterializedPath({self.paths})"

#вспомогательный класс для создания Adjacency из словаря
class AdjacencyListFromDict(AdjacencyList):
    def __init__(self, adj_dict):
        self.adj = adj_dict

root = Graf("FRUITS")

citrus = Graf("CITRUS")
berries = Graf("BERRIES")
tropical = Graf("TROPICAL")

orange = Graf("ORANGE")
lemon = Graf("LEMON")
strawberry = Graf("STRAWBERRY")
blueberry = Graf("BLUEBERRY")
mango = Graf("MANGO")
pineapple = Graf("PINEAPPLE")

root.add(citrus)
root.add(berries)
root.add(tropical)

citrus.add(orange)
citrus.add(lemon)

berries.add(strawberry)
berries.add(blueberry)

tropical.add(mango)
tropical.add(pineapple)

#создаем Adjacency
adj_list = AdjacencyList()
adj_list.build_from_root(root)

print("Adjacency List:")
for parent, children in adj_list.adj.items():
    for child in children:
        print(f"{parent} => {child}")

# конвертируем в Materialized
mp = adj_list.to_materialized_path()
print("\nMaterialized Path:")
for node, path in mp.paths.items():
    print(f"{node}: {path}")

#обратно в Adjacency
adj_from_mp = mp.to_adjacency_list()
print("\nAdjacency List (from Materialized Path):")
for parent, children in adj_from_mp.adj.items():
    for child in children:
        print(f"{parent} => {child}")