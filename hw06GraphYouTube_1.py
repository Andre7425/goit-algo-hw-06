import networkx as nx
import matplotlib.pyplot as plt

# Створюємо граф 
G = nx.Graph()

channels = [
    ("Geek Journal", {"subs": 360}),
    ("Телебачення Торонто", {"subs": 600}),
    ("Клятий Раціоналіст", {"subs": 250}),
    ("Історія Без Міфів", {"subs": 500}),
    ("Загін Кіноманів", {"subs": 450}),
    ("Твоя Підпільна Гуманітарка", {"subs": 180}),
]
G.add_nodes_from(channels)

relationships_with_weights = [
    ("Geek Journal", "Телебачення Торонто", 1),
    ("Geek Journal", "Загін Кіноманів", 2),
    ("Телебачення Торонто", "Клятий Раціоналіст", 1),
    ("Телебачення Торонто", "Історія Без Міфів", 4),
    ("Клятий Раціоналіст", "Твоя Підпільна Гуманітарка", 2),
    ("Історія Без Міфів", "Твоя Підпільна Гуманітарка", 1),
    ("Загін Кіноманів", "Клятий Раціоналіст", 10)
]
G.add_weighted_edges_from(relationships_with_weights)

# --- ВІЗУАЛІЗАЦІЯ ---

# Заголовок вікна задається параметром 'num'
# Також трохи збільшимо розмір самого малюнка (figsize), щоб усім було просторо
plt.figure(figsize=(12, 10), num="Граф українських YouTube каналів (ДЗ теми 6)")

pos = nx.spring_layout(G, seed=42)

node_sizes = [G.nodes[node]['subs'] * 5 for node in G.nodes]

nx.draw(G, pos,
        with_labels=True,
        node_size=node_sizes,
        node_color='skyblue',
        edge_color="gray",
        font_size=10,        # Можна трохи зменшити шрифт, якщо не влазить
        font_weight="bold")

edge_labels = nx.get_edge_attributes(G, 'weight')
nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)

plt.title("Мережа взаємодій YouTube каналів")

# 0.1 означає додати 10% порожнього місця з усіх боків
plt.margins(0.1) 

plt.show()