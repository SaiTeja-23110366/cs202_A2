import pygraphviz as pgv

# 1. Create a new directed graph
G = pgv.AGraph(directed=True, strict=True, rankdir='TB')
G.graph_attr['label'] = 'CFG for play_game() - hangman.c'
G.graph_attr['fontsize'] = 20
G.node_attr['shape'] = 'box'
G.node_attr['fontname'] = 'Courier'
G.node_attr['fontsize'] = 10
G.edge_attr['fontsize'] = 9

# 2. Define all the Basic Blocks (nodes)
G.add_node('B1', label='B1 (Entry)\l8: char display[...]\l9: for (i = 0; ...)\l')
G.add_node('B2', label='B2 (For Loop Body)\l10: display[i] = \'_\';\l')
G.add_node('B3', label='B3 (After For)\l12: display[word_len] = \'\\0\';\l13: printf("Welcome...")\l')
G.add_node('B4', label='B4 (While Head)\l14: while (guesses_left > 0 && ...)\l')
G.add_node('B5', label='B5 (While Body)\l15: printf("\\nWord: %s")\l...\l21: player_guess = toupper(...)\l')
G.add_node('B6', label='B6 (Check if Guessed)\l22: if (strchr(...))\l')
G.add_node('B7', label='B7 (Already Guessed)\l23: printf("You already guessed...")\l24: continue;\l')
G.add_node('B8', label='B8 (New Guess)\l26: guessed_letters[...]\l...\l29: found_in_word = check_guess(...)\l')
G.add_node('B9', label='B9 (Check if Found)\l30: if (found_in_word > 0)\l')
G.add_node('B10', label='B10 (Correct Guess)\l31: printf("Good guess!")\l32: letters_found = ...\l')
G.add_node('B11', label='B11 (Incorrect Guess)\l34: printf("Sorry...")\l35: guesses_left--\l')
G.add_node('B12', label='B12 (After Loop)\l38: print_hangman(...)\l39: printf("Final Word...")\l')
G.add_node('B13', label='B13 (Result Check)\l40: if (letters_found == word_len)\l')
G.add_node('B14', label='B14 (Win)\l41: return 1;\l')
G.add_node('B15', label='B15 (Loss)\l43: return 0;\l')
G.add_node('B16', label='B16 (Function Exit)\l', shape='ellipse', style='filled', fillcolor='gray')

# 3. Define all the edges (flow)
# For loop
G.add_edge('B1', 'B2', label='true (loop body)')
G.add_edge('B1', 'B3', label='false (loop exit)')
G.add_edge('B2', 'B1', label='loop back-edge')
G.add_edge('B3', 'B4')

# Main game loop
G.add_edge('B4', 'B5', label='true (continue loop)')
G.add_edge('B4', 'B12', label='false (exit loop)')
G.add_edge('B5', 'B6')

# Check if already guessed
G.add_edge('B6', 'B7', label='true')
G.add_edge('B6', 'B8', label='false')
G.add_edge('B7', 'B4', label='continue') # 'continue' goes to loop head

# Check if guess was correct
G.add_edge('B8', 'B9')
G.add_edge('B9', 'B10', label='true (found)')
G.add_edge('B9', 'B11', label='false (not found)')
G.add_edge('B10', 'B4', label='loop back-edge')
G.add_edge('B11', 'B4', label='loop back-edge')

# After loop
G.add_edge('B12', 'B13')

# Final result
G.add_edge('B13', 'B14', label='true (win)')
G.add_edge('B13', 'B15', label='false (loss)')
G.add_edge('B14', 'B16')
G.add_edge('B15', 'B16')


# 4. Save the graph to a file
try:
    G.layout(prog='dot')
    G.draw('hangman_cfg.png')
    print("Success: CFG graph 'hangman_cfg.png' has been generated!")
    print("You can open it to view the graph.")
except Exception as e:
    print(f"Error generating graph: {e}")
    print("Please ensure Graphviz is installed correctly.")

# 5. --- Activity 3 (Program 3) ---
#    Calculate and print Cyclomatic Complexity

# N = Number of Nodes (Basic Blocks)
n_nodes = len([n for n in G.nodes() if n.name.startswith('B')])

# E = Number of Edges (Control Flow Edges)
e_edges = G.number_of_edges()

# Cyclomatic Complexity (CC) = E - N + 2
cc = e_edges - n_nodes + 2

print("\n--- Cyclomatic Complexity Metrics (Program 3) ---")
print(f"Program: hangman.c (play_game function)")
print(f"Number of Nodes (N):     {n_nodes}")
print(f"Number of Edges (E):     {e_edges}")
print(f"Cyclomatic Complexity (CC): {cc}")

# Append metrics to the main table
try:
    with open("metrics_table.csv", "a") as f:
        f.write(f"Program 3 (hangman.c),{n_nodes},{e_edges},{cc}\n")
    print("\nMetrics appended to 'metrics_table.csv'")
    print("\nAll 3 programs have been analyzed!")
except IOError as e:
    print(f"\nError appending to metrics_table.csv: {e}")
