import networkx as nx

# 1. Створення Графа (Мережа YouTube каналів)
G = nx.Graph()

channels = [
    "Geek Journal", "Телебачення Торонто", "Клятий Раціоналіст",
    "Історія Без Міфів", "Загін Кіноманів", "Твоя Підпільна Гуманітарка"
]
G.add_nodes_from(channels)

relationships = [
    ("Geek Journal", "Телебачення Торонто"),
    ("Geek Journal", "Загін Кіноманів"),
    ("Телебачення Торонто", "Клятий Раціоналіст"),
    ("Телебачення Торонто", "Історія Без Міфів"),
    ("Клятий Раціоналіст", "Твоя Підпільна Гуманітарка"),
    ("Історія Без Міфів", "Твоя Підпільна Гуманітарка"),
]
G.add_edges_from(relationships)

# 2. Виконання алгоритмів
start_node = "Загін Кіноманів"
end_node = "Твоя Підпільна Гуманітарка"

print(f"--- Порівняння шляхів від '{start_node}' до '{end_node}' ---\n")

# Алгоритм DFS (Пошук у глибину)
# Створюємо дерево обходу DFS і шукаємо шлях у ньому
dfs_tree = nx.dfs_tree(G, source=start_node)
dfs_path = nx.shortest_path(dfs_tree, source=start_node, target=end_node)

# Алгоритм BFS (Пошук у ширину)
# Функція shortest_path для незважених графів використовує BFS
bfs_path = nx.shortest_path(G, source=start_node, target=end_node)

print(f"1. DFS (Depth-First Search): {dfs_path}")
print(f"2. BFS (Breadth-First Search): {bfs_path}")

print("\n--- Результати ---")
print(f"Довжина шляху DFS: {len(dfs_path) - 1} переходів")
print(f"Довжина шляху BFS: {len(bfs_path) - 1} переходів")