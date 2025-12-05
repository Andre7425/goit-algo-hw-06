import networkx as nx

# 1. Створення Графа
G = nx.Graph()

channels = [
    "Geek Journal", "Телебачення Торонто", "Клятий Раціоналіст",
    "Історія Без Міфів", "Загін Кіноманів", "Твоя Підпільна Гуманітарка"
]
G.add_nodes_from(channels)

# Додаємо ребра з ВАГАМИ (weight)
# weight - це умовна "відстань" або "складність переходу"
relationships_with_weights = [
    ("Geek Journal", "Телебачення Торонто", 1),    # Дуже тісний зв'язок
    ("Geek Journal", "Загін Кіноманів", 2),
    ("Телебачення Торонто", "Клятий Раціоналіст", 1),
    ("Телебачення Торонто", "Історія Без Міфів", 4),
    ("Клятий Раціоналіст", "Твоя Підпільна Гуманітарка", 2),
    ("Історія Без Міфів", "Твоя Підпільна Гуманітарка", 1),
    # Те саме "пряме" ребро, але з великою вагою (складний шлях)
    ("Загін Кіноманів", "Клятий Раціоналіст", 10)
]

# Додаємо ребра з атрибутом weight
G.add_weighted_edges_from(relationships_with_weights)

# 2. Реалізація алгоритму Дейкстри

print("--- Знаходження найкоротших шляхів (Алгоритм Дейкстри) ---\n")

# Варіант 1: Шлях між двома конкретними вершинами
start_node = "Загін Кіноманів"
end_node = "Твоя Підпільна Гуманітарка"

try:
    # Функція dijkstra_path повертає список вершин
    shortest_path = nx.dijkstra_path(G, source=start_node, target=end_node, weight='weight')
    
    # Функція dijkstra_path_length повертає сумарну вагу
    path_length = nx.dijkstra_path_length(G, source=start_node, target=end_node, weight='weight')
    
    print(f"Найкоротший шлях від '{start_node}' до '{end_node}':")
    print(f"Маршрут: {shortest_path}")
    print(f"Сумарна вага (довжина): {path_length}")

except nx.NetworkXNoPath:
    print("Шлях не знайдено")


print("\n--- Найкоротші шляхи від 'Загін Кіноманів' до всіх інших ---")

# Варіант 2: Знаходження шляхів до всіх вершин від однієї (single_source_dijkstra)
# Повертає два словника: {вершина: довжина} та {вершина: шлях}
lengths, paths = nx.single_source_dijkstra(G, source=start_node, weight='weight')

for target, length in lengths.items():
    if target != start_node:
        print(f"До '{target}': вага {length}, шлях {paths[target]}")