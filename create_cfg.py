import pygraphviz as pgv

# 1. Create a new directed graph
G = pgv.AGraph(directed=True, strict=True, rankdir='TB')
G.graph_attr['label'] = 'CFG for main() - tetris.c'
G.graph_attr['fontsize'] = 20
G.node_attr['shape'] = 'box'
G.node_attr['fontname'] = 'Courier'
G.node_attr['fontsize'] = 10
G.edge_attr['fontsize'] = 9

# 2. Define all the Basic Blocks (nodes)
G.add_node('B1', label='B1 (Entry)\l86: srand(time(NULL));\l87: new_piece();\l')
G.add_node('B2', label='B2\l88: while (1)\l')
G.add_node('B3', label='B3\l89: if (_kbhit())\l')
G.add_node('B4', label='B4\l90: char key = _getch();\l91: switch (key)\l')
G.add_node('B5', label="B5\l93: if (!check_collision(current.x - 1, ...))\l")
G.add_node('B6', label='B6\l94: current.x--;\l')
G.add_node('B7', label='B7\l95: break;\l')
G.add_node('B8', label="B8\l97: if (!check_collision(current.x + 1, ...))\l")
G.add_node('B9', label='B9\l98: current.x++;\l')
G.add_node('B10', label='B10\l99: break;\l')
G.add_node('B11', label="B11\l101: if (!check_collision(current.x, ...))\l")
G.add_node('B12', label='B12\l102: current.y++;\l')
G.add_node('B13', label='B13\l103: break;\l')
G.add_node('B14', label='B14\l105: rotate_piece();\l106: break;\l')
G.add_node('B15', label='B15\l108: exit(0);\l')
G.add_node('B16', label='B16 (Switch Join)\l111: static int counter = 0;\l')
G.add_node('B17', label='B17\l112: if (++counter % 5 == 0)\l')
G.add_node('B18', label="B18\l113: if (!check_collision(current.x, ...))\l")
G.add_node('B19', label='B19\l114: current.y++;\l')
G.add_node('B20', label='B20 (Else)\l116: merge_piece();\l117: clear_lines();\l118: new_piece();\l')
G.add_node('B21', label='B21 (If/Else Join)\l120: counter = 0;\l')
G.add_node('B22', label='B22\l122: draw();\l123: Sleep(100);\l')
G.add_node('B23 (Unreachable)', label='B23\l125: return 0;\l', shape='ellipse', style='dotted')
G.add_node('Program Exit', shape='ellipse', style='filled', fillcolor='gray')

# 3. Define all the edges (flow)
G.add_edge('B1', 'B2')
G.add_edge('B2', 'B3', label='loop body')
G.add_edge('B3', 'B4', label='true')
G.add_edge('B3', 'B16', label='false')
G.add_edge('B4', 'B5', label="case 'a'")
G.add_edge('B4', 'B8', label="case 'd'")
G.add_edge('B4', 'B11', label="case 's'")
G.add_edge('B4', 'B14', label="case 'w'")
G.add_edge('B4', 'B15', label="case 'q'")
G.add_edge('B4', 'B16', label='default')
G.add_edge('B5', 'B6', label='true')
G.add_edge('B5', 'B7', label='false')
G.add_edge('B6', 'B7')
G.add_edge('B7', 'B16', label='break')
G.add_edge('B8', 'B9', label='true')
G.add_edge('B8', 'B10', label='false')
G.add_edge('B9', 'B10')
G.add_edge('B10', 'B16', label='break')
G.add_edge('B11', 'B12', label='true')
G.add_edge('B11', 'B13', label='false')
G.add_edge('B12', 'B13')
G.add_edge('B13', 'B16', label='break')
G.add_edge('B14', 'B16', label='break')
G.add_edge('B15', 'Program Exit')
G.add_edge('B16', 'B17')
G.add_edge('B17', 'B18', label='true')
G.add_edge('B17', 'B22', label='false')
G.add_edge('B18', 'B19', label='true (no collision)')
G.add_edge('B18', 'B20', label='false (collision)')
G.add_edge('B19', 'B21')
G.add_edge('B20', 'B21')
G.add_edge('B21', 'B22')
G.add_edge('B22', 'B2', label='loop back-edge')

# 4. Save the graph to a file
try:
    G.layout(prog='dot')
    G.draw('main_cfg.png')
    print("Success: CFG graph 'main_cfg.png' has been generated!")
except Exception as e:
    print(f"Error generating graph: {e}")
    print("Please ensure Graphviz is installed correctly.")

# 5. --- NEW: Activity 3 ---
#    Calculate and print Cyclomatic Complexity
#    The assignment requires this to be automated. 

# N = Number of Nodes (Basic Blocks) 
# We count only our defined Basic Blocks (B1, B2, etc.),
# not helper nodes like 'Program Exit'.
n_nodes = len([n for n in G.nodes() if n.name.startswith('B')])

# E = Number of Edges (Control Flow Edges) 
e_edges = G.number_of_edges()

# Cyclomatic Complexity (CC) = E - N + 2 
cc = e_edges - n_nodes + 2

print("\n--- Cyclomatic Complexity Metrics ---")
print(f"Program: tetris.c (main function)")
print(f"Number of Nodes (N):     {n_nodes}")
print(f"Number of Edges (E):     {e_edges}")
print(f"Cyclomatic Complexity (CC): {cc}")

# Also create the table for the report [cite: 101]
with open("metrics_table.csv", "w") as f:
    f.write("Program No.,No. Of Nodes (N),No. Of Edges (E),Cyclomatic Complexity (CC)\n")
    f.write(f"Program 1 (tetris.c),{n_nodes},{e_edges},{cc}\n")

print("\nMetrics saved to 'metrics_table.csv'")
