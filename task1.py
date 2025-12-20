import networkx as nx
import matplotlib.pyplot as plt

def create_kyiv_metro():
    G = nx.Graph()

    # Red Line (M1)
    red_line = [
        "Akademmistechko", "Zhitomyrska", "Sviatoshyn", "Nyvky", "Beresteiska", 
        "Shuliavska", "Polytekhnichnyi Instytut", "Vokzalna", "Universytet", 
        "Teatralna", "Khreshchatyk", "Arsenalna", "Dnipro", "Hidropark", 
        "Livoberezhna", "Darnytsia", "Chernihivska", "Lisova"
    ]
    G.add_nodes_from(red_line, line="M1", color="red")
    for i in range(len(red_line) - 1):
        G.add_edge(red_line[i], red_line[i+1], weight=2)

    # Blue Line (M2)
    blue_line = [
        "Heroiv Dnipra", "Minska", "Obolon", "Pochaivna", "Tarasa Shevchenka", 
        "Kontraktova Ploshcha", "Poshtova Ploshcha", "Maidan Nezalezhnosti", 
        "Ploshcha Ukrainskykh Heroiv", "Olimpiiska", "Palats Ukrainy", "Lybidska", 
        "Demiivska", "Holosiivska", "Vasylkivska", "Vystavkovyi Tsentr", 
        "Ipodrom", "Teremky"
    ]
    G.add_nodes_from(blue_line, line="M2", color="blue")
    for i in range(len(blue_line) - 1):
        G.add_edge(blue_line[i], blue_line[i+1], weight=2)

    # Green Line (M3)
    green_line = [
        "Syrets", "Dorohozhychi", "Lukianivska", "Zoloti Vorota", 
        "Palats Sportu", "Klovska", "Pecherska", "Druzhby Narodiv", 
        "Vydubychi", "Slavutych", "Osokorky", "Pozniaky", "Kharkivska", 
        "Vyrlytsia", "Boryspilska", "Chervonyi Khutir"
    ]
    G.add_nodes_from(green_line, line="M3", color="green")
    for i in range(len(green_line) - 1):
        G.add_edge(green_line[i], green_line[i+1], weight=2)

    # Transfer hubs
    transfers = [
        ("Teatralna", "Zoloti Vorota"),
        ("Khreshchatyk", "Maidan Nezalezhnosti"),
        ("Ploshcha Ukrainskykh Heroiv", "Palats Sportu")
    ]
    for u, v in transfers:
        G.add_edge(u, v, weight=5) # Transfers take more time

    return G

def analyze_graph(G):
    print("--- Kyiv Metro Graph Analysis ---")
    print(f"Number of nodes: {G.number_of_nodes()}")
    print(f"Number of edges: {G.number_of_edges()}")
    
    # Degrees
    degrees = dict(G.degree())
    print("\nNode Degrees:")
    for node, degree in sorted(degrees.items(), key=lambda item: item[1], reverse=True):
        print(f"{node}: {degree}")

    # Centrality
    print("\nTop 5 Centrality (betweenness):")
    centrality = nx.betweenness_centrality(G)
    for node, value in sorted(centrality.items(), key=lambda item: item[1], reverse=True)[:5]:
        print(f"{node}: {value:.4f}")

def visualize_graph(G):
    plt.figure(figsize=(15, 12))
    pos = nx.spring_layout(G, seed=42)
    
    # Get colors
    node_colors = [G.nodes[n].get('color', 'gray') for n in G.nodes()]
    
    nx.draw(G, pos, with_labels=True, node_color=node_colors, 
            node_size=500, font_size=8, font_weight="bold", edge_color="gray")
    
    plt.title("Kyiv Metro Network Model")
    plt.savefig("metro_graph.png")
    print("\nVisualization saved as 'metro_graph.png'")
    # plt.show() # Can't show directly here, but will save to file

if __name__ == "__main__":
    metro = create_kyiv_metro()
    analyze_graph(metro)
    visualize_graph(metro)
