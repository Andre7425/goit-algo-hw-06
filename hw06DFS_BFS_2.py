import networkx as nx

# 1. Відновлюємо граф з попереднього кроку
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
# Додаємо "швидкий шлях", щоб заплутати алгоритми
G.add_edge("Загін Кіноманів", "Клятий Раціоналіст")
# 2. Реалізація пошуку шляхів
start_node = "Загін Кіноманів"
end_node = "Твоя Підпільна Гуманітарка"

print(f"Шукаємо шлях від '{start_node}' до '{end_node}':\n")

# --- DFS (Depth-First Search) ---
# Пошук у глибину
dfs_tree = nx.dfs_tree(G, source=start_node)
# 2. Знаходимо шлях у цьому дереві
try:
    dfs_path = nx.shortest_path(dfs_tree, source=start_node, target=end_node)
    print(f"DFS (шлях у глибину): {dfs_path}")
except nx.NetworkXNoPath:
    print(f"DFS: Шлях не знайдено")

# --- BFS (Breadth-First Search) ---
# Пошук у ширину (в networkx shortest_path для незважених графів використовує BFS)
try:
    bfs_path = nx.shortest_path(G, source=start_node, target=end_node)
    print(f"BFS (шлях у ширину):  {bfs_path}")
except nx.NetworkXNoPath:
    print(f"BFS: Шлях не знайдено")

# Для наочності виведемо довжину шляхів. Порівняємо їх.
if 'dfs_path' in locals() and 'bfs_path' in locals():
    print(f"\nДовжина шляху DFS: {len(dfs_path) - 1} ребер")
    print(f"Довжина шляху BFS: {len(bfs_path) - 1} ребер")