import pygraphviz as pgv

# 1. Create a new directed graph
G = pgv.AGraph(directed=True, strict=True, rankdir='TB')
G.graph_attr['label'] = 'CFG for main() - slot_machine.c'
G.graph_attr['fontsize'] = 20
G.node_attr['shape'] = 'box'
G.node_attr['fontname'] = 'Courier'
G.node_attr['fontsize'] = 10
G.edge_attr['fontsize'] = 9

# 2. Define all the Basic Blocks (nodes)
G.add_node('B1', label='B1 (Entry)\l1: srand(...)\l2: print_welcome()\l')
G.add_node('B2', label='B2 (Loop Head)\l3: while (player_money >= SPIN_COST)\l')
G.add_node('B3', label='B3\l4: bet = get_bet()\l')
G.add_node('B4', label='B4\l5: if (bet == 0)\l')
G.add_node('B5', label='B5 (Quit)\l6: printf("You cashed out...")\l7: break;\l')
G.add_node('B6', label='B6\l9: player_money = ...\l10: jackpot = ...\l11: printf("Spinning...")\l12: sleep(1)\l13: spin_reels(...)\l14: print_reels(...)\l15: winnings = ...\l')
G.add_node('B7', label='B7 (Win Check)\l16: if (winnings > 0)\l')
G.add_node('B8', label='B8 (Jackpot Check)\l17: if (winnings == jackpot)\l')
G.add_node('B9', label='B9 (Jackpot Win)\l18: printf("!!! JACKPOT !!!")\l19: printf("You win...")\l20: player_money = ...\l21: jackpot = 10000\l')
G.add_node('B10', label='B10 (Regular Win)\l23: printf("You won...")\l24: player_money = ...\l')
G.add_node('B11', label='B11 (Loss)\l27: printf("Sorry, you lost...")\l')
G.add_node('B12', label='B12 (Loop Join)\l29: update_score(0)\l')
G.add_node('B13', label='B13 (Game Over)\l31: printf("...GAME OVER...")\l')
G.add_node('B14', label='B14\l32: if (player_money < SPIN_COST)\l')
G.add_node('B15', label='B15\l33: printf("You\'re out of money!")\l')
G.add_node('B16', label='B16 (End)\l35: printf("Final score...")\l36: return 0;\l')
G.add_node('Program Exit', shape='ellipse', style='filled', fillcolor='gray')

# 3. Define all the edges (flow)
G.add_edge('B1', 'B2')

# Main loop
G.add_edge('B2', 'B3', label='true (continue loop)')
G.add_edge('B2', 'B13', label='false (exit loop)') # Exit loop

G.add_edge('B3', 'B4')
G.add_edge('B4', 'B5', label='true (bet == 0)')
G.add_edge('B4', 'B6', label='false')
G.add_edge('B5', 'B13', label='break') # Break goes after loop

G.add_edge('B6', 'B7')
G.add_edge('B7', 'B8', label='true (win > 0)')
G.add_edge('B7', 'B11', label='false (no win)')

# Win logic
G.add_edge('B8', 'B9', label='true (jackpot)')
G.add_edge('B8', 'B10', label='false (regular win)')

# Join after win/loss
G.add_edge('B9', 'B12')
G.add_edge('B10', 'B12')
G.add_edge('B11', 'B12')

# Loop back
G.add_edge('B12', 'B2', label='loop back-edge')

# After loop
G.add_edge('B13', 'B14')
G.add_edge('B14', 'B15', label='true')
G.add_edge('B14', 'B16', label='false')
G.add_edge('B15', 'B16')
G.add_edge('B16', 'Program Exit')


# 4. Save the graph to a file
try:
    G.layout(prog='dot')
    G.draw('slot_machine_cfg.png')
    print("Success: CFG graph 'slot_machine_cfg.png' has been generated!")
    print("You can open it to view the graph.")
except Exception as e:
    print(f"Error generating graph: {e}")
    print("Please ensure Graphviz is installed correctly.")

# 5. --- Activity 3 (Program 2) ---
#    Calculate and print Cyclomatic Complexity

# N = Number of Nodes (Basic Blocks)
n_nodes = len([n for n in G.nodes() if n.name.startswith('B')])

# E = Number of Edges (Control Flow Edges)
e_edges = G.number_of_edges()

# Cyclomatic Complexity (CC) = E - N + 2
cc = e_edges - n_nodes + 2

print("\n--- Cyclomatic Complexity Metrics (Program 2) ---")
print(f"Program: slot_machine.c (main function)")
print(f"Number of Nodes (N):     {n_nodes}")
print(f"Number of Edges (E):     {e_edges}")
print(f"Cyclomatic Complexity (CC): {cc}")

# Append metrics to the main table
try:
    with open("metrics_table.csv", "a") as f:
        f.write(f"Program 2 (slot_machine.c),{n_nodes},{e_edges},{cc}\n")
    print("\nMetrics appended to 'metrics_table.csv'")
except IOError as e:
    print(f"\nError appending to metrics_table.csv: {e}")
