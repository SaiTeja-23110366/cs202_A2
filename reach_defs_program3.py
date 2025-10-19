# gen[B]: Definitions created in block B
gen = {
    'B1': set(),
    'B2': {'D40'},
    'B3': {'D41', 'D42', 'D43', 'D44', 'D45'},
    'B4': set(),
    'B5': {'D46', 'D47'},
    'B6': set(),
    'B7': set(),
    'B8': {'D48', 'D49', 'D50', 'D51', 'D52'},
    'B9': set(),
    'B10': {'D53'},
    'B11': {'D54'},
    'B12': set(),
    'B13': set(),
    'B14': set(),
    'B15': set(),
    'B16': set(),
}

# kill[B]: Definitions killed by definitions in gen[B]
kill = {
    'B1': set(),
    'B2': {'D41', 'D52'},
    'B3': {'D40', 'D52', 'D48', 'D50', 'D49', 'D53', 'D54'},
    'B4': set(),
    'B5': set(), # D46, D47 are new defs for a local var, kill nothing
    'B6': set(),
    'B7': set(),
    'B8': {'D42', 'D43', 'D40', 'D41'}, # Kills old defs of guessed_letters, num_guessed, display
    'B9': set(),
    'B10': {'D44'}, # Kills D44 (letters_found = 0)
    'B11': {'D45'}, # Kills D45 (guesses_left = MAX)
    'B12': set(),
    'B13': set(),
    'B14': set(),
    'B15': set(),
    'B16': set(),
}

# Predecessors for each block (from CFG script)
predecessors = {
    'B1': set(),
    'B2': {'B1', 'B2'},
    'B3': {'B1'},
    'B4': {'B3', 'B7', 'B10', 'B11'},
    'B5': {'B4'},
    'B6': {'B5'},
    'B7': {'B6'},
    'B8': {'B6'},
    'B9': {'B8'},
    'B10': {'B9'},
    'B11': {'B9'},
    'B12': {'B4'},
    'B13': {'B12'},
    'B14': {'B13'},
    'B15': {'B13'},
    'B16': {'B14', 'B15'},
}

# Get all block names in order
blocks = [f'B{i}' for i in range(1, 17)] # B1 to B16

# --- Step 6g: Iterative Computation ---
in_sets = {b: set() for b in blocks}
out_sets = {b: set() for b in blocks}

# No global definitions to inject for this function
in_sets['B1'] = set()

changed = True
iteration = 0
print("Starting iterative analysis for Program 3 (hangman.c)...")

while changed:
    changed = False
    iteration += 1
    
    for b in blocks:
        # 1. Calculate in[B] = U out[P] for all predecessors P of B
        new_in = set()
        for p in predecessors[b]:
            new_in.update(out_sets[p])
        
        in_sets[b] = new_in
        
        # 2. Calculate new out[B] = gen[B] U (in[B] - kill[B])
        new_out = gen[b].union(in_sets[b].difference(kill[b]))
        
        # 3. Check for convergence
        if new_out != out_sets[b]:
            out_sets[b] = new_out
            changed = True

print(f"\nConvergence reached after {iteration} iterations.")

# --- Final Step: Produce Results Table ---
print("\n--- Final Reaching Definitions (Program 3) ---")
print(f"{'Block':<7} | {'in[B]':<55} | {'out[B]':<55}")
print("-" * 119)

def format_set(s):
    # Helper to sort the set (e.g., D40, D41) for clean printing
    if not s:
        return "{}"
    return "{" + ", ".join(sorted(list(s), key=lambda x: int(x[1:]))) + "}"

for b in blocks:
    print(f"{b:<7} | {format_set(in_sets[b]):<55} | {format_set(out_sets[b]):<55}")
