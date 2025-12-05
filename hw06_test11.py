import networkx as nx
import matplotlib.pyplot as plt

# 1. Створюємо порожній граф
G = nx.Graph()

# 2. Додаємо вершини (Канали) з атрибутом "subscribers" (кількість підписників у тисячах)
# Дані приблизні, для прикладу
channels = [
    ("Geek Journal", {"subs": 360}),
    ("Телебачення Торонто", {"subs": 600}),
    ("Клятий Раціоналіст", {"subs": 250}),
    ("Історія Без Міфів", {"subs": 500}),
    ("Загін Кіноманів", {"subs": 450}),
    ("Твоя Підпільна Гуманітарка", {"subs": 180}),
]

G.add_nodes_from(channels)

# 3. Додаємо ребра (Зв'язки - хто з ким робив колаборації або згадував)
relationships = [
    ("Geek Journal", "Телебачення Торонто"),
    ("Geek Journal", "Загін Кіноманів"),
    ("Телебачення Торонто", "Клятий Раціоналіст"),
    ("Телебачення Торонто", "Історія Без Міфів"),
    ("Клятий Раціоналіст", "Твоя Підпільна Гуманітарка"),
    ("Історія Без Міфів", "Твоя Підпільна Гуманітарка"),
    ("Загін Кіноманів", "Geek Journal"), # Повтор не страшно, networkx зрозуміє
]

G.add_edges_from(relationships)

# --- АНАЛІЗ ---
print(f"Кількість каналів (вершин): {G.number_of_nodes()}")
print(f"Кількість зв'язків (ребер): {G.number_of_edges()}")

# Ступінь вершин (хто має найбільше зв'язків)
degrees = dict(G.degree())
print("\nКількість зв'язків у кожного канала:")
for channel, degree in degrees.items():
    print(f"- {channel}: {degree}")


# --- ВІЗУАЛІЗАЦІЯ ---
plt.figure(figsize=(10, 8))

# Вираховуємо розмір вузла залежно від підписників
# (беремо значення 'subs' і множимо на коефіцієнт для масштабу)
node_sizes = [G.nodes[node]['subs'] * 5 for node in G.nodes()]

# Вираховуємо колір вузла залежно від кількості зв'язків
node_colors = [degrees[node] for node in G.nodes()]

# Розташування вершин (алгоритм spring_layout намагається гарно розкласти граф)
pos = nx.spring_layout(G, seed=42)

nx.draw(
    G, pos,
    with_labels=True,
    node_size=node_sizes,    # Розмір залежить від підписників
    node_color=node_colors,  # Колір залежить від кількості друзів
    cmap=plt.cm.Blues,       # Кольорова гама (від світлого до темного синього)
    edge_color="gray",
    font_size=10,
    font_weight="bold"
)

plt.title("Мережа взаємодій україномовних YouTube каналів")
plt.show()