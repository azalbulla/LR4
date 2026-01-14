from collections import deque


class Graph:
    def __init__(self):
        self.nodes = {}

    def add_node(self, value):
        if value not in self.nodes:
            self.nodes[value] = []

    def add_edge(self, from_node, to_node, weight=1):
        if from_node not in self.nodes:
            self.add_node(from_node)
        if to_node not in self.nodes:
            self.add_node(to_node)

        # проверка чтобы не добавлять дубликаты
        for neighbor, w in self.nodes[from_node]:
            if neighbor == to_node:
                return

        self.nodes[from_node].append((to_node, weight))

    # dfs
    def dfs(self, start, visited=None):
        if visited is None:
            visited = []

        if start not in visited:
            visited.append(start)
            if start in self.nodes:
                for neighbor, weight in self.nodes[start]:
                    if neighbor not in visited:
                        self.dfs(neighbor, visited)

        return visited

    def bfs(self, start):
        visited = []
        queue = deque([start])

        while queue:
            node = queue.popleft()
            if node not in visited:
                visited.append(node)
                if node in self.nodes:
                    for neighbor, weight in self.nodes[node]:
                        if neighbor not in visited:
                            queue.append(neighbor)
        return visited

    def print_graph(self):
        for node in sorted(self.nodes.keys()):
            neighbors = self.nodes[node]
            neighbor_str = ', '.join([f"{n}({w})" for n, w in neighbors])
            print(f"{node}: {neighbor_str}")


# тест 1 - обычный граф
print("=== Тест 1: Обычный граф ===")
g1 = Graph()

edges1 = [
    (1, 2), (1, 3), (2, 4), (2, 5),
    (3, 6), (4, 7), (5, 7), (6, 7)
]

for from_node, to_node in edges1:
    g1.add_edge(from_node, to_node)

print("Структура графа:")
g1.print_graph()
print("DFS от 1:", g1.dfs(1))
print("BFS от 1:", g1.bfs(1))
print()

# тест 2 - взвешенный граф
print("=== Тест 2: Взвешенный граф ===")
g2 = Graph()

edges2 = [
    ("A", "B", 5), ("A", "C", 3),
    ("B", "D", 2), ("B", "E", 4),
    ("C", "E", 6), ("D", "F", 1),
    ("E", "F", 3), ("A", "F", 10)
]

for from_node, to_node, weight in edges2:
    g2.add_edge(from_node, to_node, weight)

print("Структура графа:")
g2.print_graph()
print("DFS от A:", g2.dfs("A"))
print("BFS от A:", g2.bfs("A"))
print()

# тест 3 - граф с циклами
print("=== Тест 3: Граф с циклами ===")
g3 = Graph()

edges3 = [
    (1, 2), (1, 3), (2, 4),
    (3, 4), (4, 1),  # цикл 1-3-4-1
    (2, 5), (5, 6), (6, 2)  # цикл 2-5-6-2
]

for from_node, to_node in edges3:
    g3.add_edge(from_node, to_node)

print("Структура графа:")
g3.print_graph()
print("DFS от 1:", g3.dfs(1))
print("BFS от 1:", g3.bfs(1))
print()

# тест 4 - несвязный граф
print("=== Тест 4: Несвязный граф ===")
g4 = Graph()

edges4 = [
    (1, 2), (1, 3),  # компонента 1
    (4, 5), (5, 6),  # компонента 2
    (7, 8), (8, 9), (9, 7)  # компонента 3 с циклом
]

for from_node, to_node in edges4:
    g4.add_edge(from_node, to_node)

print("Структура графа:")
g4.print_graph()
print("DFS от 1:", g4.dfs(1))
print("BFS от 1:", g4.bfs(1))
print("DFS от 4:", g4.dfs(4))
print("BFS от 7:", g4.bfs(7))

# дополнительный тест - пустой граф
print("\n=== Дополнительно: Пустой граф ===")
g5 = Graph()
print("DFS от 1 в пустом графе:", g5.dfs(1))
print("BFS от 1 в пустом графе:", g5.bfs(1))
