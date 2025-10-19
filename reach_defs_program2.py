#!/usr/bin/env python3

# --- Step 5e/5f: gen/kill sets and CFG Predecessors (Program 2) ---

# gen[B]: Definitions created in block B
gen = {
    'B1': set(),
    'B2': set(),
    'B3': {'D22'},
    'B4': set(),
    'B5': set(),
    'B6': {'D23', 'D24', 'D25', 'D26', 'D27', 'D28'},
    'B7': set(),
    'B8': set(),
    'B9': {'D29', 'D30'},
    'B10': {'D31'},
    'B11': set(),
    'B12': set(),
    'B13': set(),
    'B14': set(),
    'B15': set(),
    'B16': set(),
}

# kill[B]: Definitions killed by definitions in gen[B]
kill = {
    'B1': set(),
    'B2': set(),
    'B3': set(),
    'B4': set(),
    'B5': set(),
    'B6': {'D20', 'D29', 'D31', 'D21', 'D30'},
    'B7': set(),
    'B8': set(),
    'B9': {'D20', 'D23', 'D31', 'D21', 'D24'},
    'B10': {'D20', 'D23', 'D29'},
    'B11': set(),
    'B12': set(),
    'B13': set(),
    'B14': set(),
    'B15': set(),
    'B16': set(),
}

# Predecessors for each block (from CFG)
predecessors = {
    'B1': set(),
    'B2': {'B1', 'B12'},
    'B3': {'B2'},
    'B4': {'B3'},
    'B5': {'B4'},
    'B6': {'B4'},
    'B7': {'B6'},
    'B8': {'B7'},
    'B9': {'B8'},
    'B10': {'B8'},
    'B11': {'B7'},
    'B12': {'B9', 'B10', 'B11'},
    'B13': {'B2', 'B5'}, # From loop exit 'false' and 'break'
    'B14': {'B13'},
    'B15': {'B14'},
    'B16': {'B14', 'B15'},
}

# Get all block names in order
blocks = [f'B{i}' for i in range(1, 17)] # B1 to B16

# --- Step 5g: Iterative Computation ---
in_sets = {b: set() for b in blocks}
out_sets = {b: set() for b in blocks}

# Start by adding global definitions as "reaching" the entry block
in_sets['B1'] = {'D20', 'D21'} # D20=player_money, D21=jackpot

changed = True
iteration = 0
print("Starting iterative analysis for Program 2 (slot_machine.c)...")

while changed:
    changed = False
    iteration += 1
    
    for b in blocks:
        # 1. Calculate in[B] = U out[P] for all predecessors P of B
        new_in = set()
        for p in predecessors[b]:
            new_in.update(out_sets[p])
        
        # Special case for B1 (entry block)
        if b == 'B1':
            new_in.update({'D20', 'D21'}) # Globals always reach the start
            
        in_sets[b] = new_in
        
        # 2. Calculate new out[B] = gen[B] U (in[B] - kill[B])
        new_out = gen[b].union(in_sets[b].difference(kill[b]))
        
        # 3. Check for convergence
        if new_out != out_sets[b]:
            out_sets[b] = new_out
            changed = True

print(f"\nConvergence reached after {iteration} iterations.")

# --- Final Step: Produce Results Table ---
print("\n--- Final Reaching Definitions (Program 2) ---")
print(f"{'Block':<7} | {'in[B]':<55} | {'out[B]':<55}")
print("-" * 119)

def format_set(s):
    # Helper to sort the set (e.g., D1, D2, D10) for clean printing
    if not s:
        return "{}"
    return "{" + ", ".join(sorted(list(s), key=lambda x: int(x[1:]))) + "}"

for b in blocks:
    print(f"{b:<7} | {format_set(in_sets[b]):<55} | {format_set(out_sets[b]):<55}")
