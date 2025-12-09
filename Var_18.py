import collections
import heapq

# 1. Неорієнтований граф
graph_undirected = {
    'A': ['B', 'C', 'E'],
    'B': ['A', 'D', 'F'],
    'C': ['A', 'E', 'F'],
    'D': ['B', 'E', 'F'],
    'E': ['A', 'C', 'D', 'F'],
    'F': ['B', 'C', 'D', 'E']
}

# 2. Орієнтований граф
graph_directed = {
    'A': ['B', 'C', 'E'],
    'B': ['D', 'F'],
    'C': ['E', 'F'],
    'D': ['E', 'F'],
    'E': ['F'],
    'F': []
}

# 3. Зважений граф
graph_weighted = {
    'A': {'B': 5, 'C': 6, 'E': 3},
    'B': {'A': 5, 'D': 4, 'E': 4},
    'C': {'A': 6, 'E': 7, 'F': 6},
    'D': {'B': 4, 'E': 2, 'F': 5},
    'E': {'A': 3, 'B': 4, 'C': 7, 'D': 2, 'F': 3},
    'F': {'C': 6, 'D': 5, 'E': 3}
}

nodes = sorted(list(graph_undirected.keys()))

print("--- ЗАВДАННЯ 2: МАТРИЦІ (для неорієнтованого графа) ---")

def print_matrix(matrix, headers):
    print("  " + " ".join(headers))
    for i, row in enumerate(matrix):
        print(f"{headers[i]} " + " ".join(map(str, row)))

# Матриця суміжності
adj_matrix = [[0] * len(nodes) for _ in range(len(nodes))]
for i, u in enumerate(nodes):
    for j, v in enumerate(nodes):
        if v in graph_undirected[u]:
            adj_matrix[i][j] = 1

print("\nМатриця суміжності:")
print_matrix(adj_matrix, nodes)

# Матриця інцидентності
edges = []
seen_edges = set()
for u in nodes:
    for v in graph_undirected[u]:
        edge_pair = tuple(sorted((u, v)))
        if edge_pair not in seen_edges:
            edges.append(edge_pair)
            seen_edges.add(edge_pair)

inc_matrix = [[0] * len(edges) for _ in range(len(nodes))]
edge_names = []
for j, (u, v) in enumerate(edges):
    edge_names.append(f"{u}{v}")
    u_idx = nodes.index(u)
    v_idx = nodes.index(v)
    inc_matrix[u_idx][j] = 1
    inc_matrix[v_idx][j] = 1

print("\nМатриця інцидентності (рядки-вершини, стовпці-ребра):")
print("   " + " ".join(f"{name:>2}" for name in edge_names))
for i, row in enumerate(inc_matrix):
    row_str = "  ".join(map(str, row))
    print(f"{nodes[i]}  {row_str}")


print("\n--- ЗАВДАННЯ 3: ОБХІД ГРАФА ---")

# BFS - Пошук у ширину
def bfs(graph, start):
    visited = set()
    queue = collections.deque([start])
    visited.add(start)
    path = []
    while queue:
        vertex = queue.popleft()
        path.append(vertex)
        for neighbor in sorted(graph[vertex]):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return path

# DFS - Пошук у глибину
def dfs(graph, start, visited=None, path=None):
    if visited is None: visited = set()
    if path is None: path = []
    visited.add(start)
    path.append(start)
    for neighbor in sorted(graph[start]):
        if neighbor not in visited:
            dfs(graph, neighbor, visited, path)
    return path

print(f"BFS (у ширину) від A: {bfs(graph_undirected, 'A')}")
print(f"DFS (у глибину) від A: {dfs(graph_undirected, 'A')}")

print("\n--- ЗАВДАННЯ 4: ЕЙЛЕРІВ ТА ГАМІЛЬТОНІВ ЦИКЛИ ---")
# Ейлерів цикл
degrees = {node: len(neighbors) for node, neighbors in graph_undirected.items()}
odd_degrees = [n for n, d in degrees.items() if d % 2 != 0]

print(f"Степені вершин: {degrees}")
if len(odd_degrees) == 0:
    print("Граф є Ейлеровим.")
elif len(odd_degrees) == 2:
    print(f"Граф напівейлерів - має шлях між {odd_degrees}.")
else:
    print(f"Граф не є Ейлеровим, непарних вершин: {len(odd_degrees)}.")
def hamilton(graph, path):
    if len(path) == len(nodes):
        if path[0] in graph[path[-1]]: 
            return path + [path[0]]
        else:
            return None
    
    for neighbor in sorted(graph[path[-1]]):
        if neighbor not in path:
            res = hamilton(graph, path + [neighbor])
            if res: return res
    return None

ham_cycle = hamilton(graph_undirected, ['A'])
if ham_cycle:
    print(f"Гамільтонів цикл знайдено: {ham_cycle}")
else:
    print("Гамільтонів цикл не знайдено.")


print("\n--- ЗАВДАННЯ 5: УСІ ПРОСТІ ШЛЯХИ ---")
def find_all_paths(graph, start, end, path=[]):
    path = path + [start]
    if start == end:
        return [path]
    if start not in graph:
        return []
    paths = []
    for node in sorted(graph[start]):
        if node not in path:
            newpaths = find_all_paths(graph, node, end, path)
            for newpath in newpaths:
                paths.append(newpath)
    return paths

all_paths = find_all_paths(graph_undirected, 'A', 'F')
print(f"Прості шляхи між A та F ({len(all_paths)} шт.):")
for p in all_paths:
    print(" -> ".join(p))


print("\n--- ЗАВДАННЯ 6: АЛГОРИТМ ДЕЙКСТРИ ---")

def dijkstra(graph, start, end):
    queue = [(0, start, [start])]
    visited = set()
    min_dist = {node: float('inf') for node in graph}
    min_dist[start] = 0
    
    while queue:
        (cost, node, path) = heapq.heappop(queue)
        if node not in visited:
            visited.add(node)
            if node == end:
                return (cost, path)
            
            for neighbor, weight in graph[node].items():
                if neighbor not in visited:
                    old_cost = min_dist[neighbor]
                    new_cost = cost + weight
                    if new_cost < old_cost:
                        min_dist[neighbor] = new_cost
                        heapq.heappush(queue, (new_cost, neighbor, path + [neighbor]))
    return float('inf'), []

dist, path = dijkstra(graph_weighted, 'A', 'F')
print(f"Найкоротший шлях від A до F: {path} з вагою {dist}")


print("\n--- ЗАВДАННЯ 7: ЗВ'ЯЗНІСТЬ ---")
def get_reachable(graph, start):
    visited = set()
    stack = [start]
    while stack:
        node = stack.pop()
        if node not in visited:
            visited.add(node)
            if node in graph:
                stack.extend(set(graph[node]) - visited)
    return visited

is_strongly_connected = True
for n in nodes:
    reachable = get_reachable(graph_directed, n)
    if len(reachable) != len(nodes):
        is_strongly_connected = False
        break

if is_strongly_connected:
    print("Граф сильно зв'язний.")
else:
    print("Граф НЕ є сильно зв'язним.")
    print("Компоненти: Кожна вершина сама по собі або групи вершин.")