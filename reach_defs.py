# --- Step 4a/4b: gen/kill sets and CFG Predecessors ---
# All definitions (D-List) as strings
all_defs = {f'D{i}' for i in range(19)} # D0 to D18

# gen[B]: Definitions created in block B
gen = {
    'B1': {'D3', 'D4', 'D5'},
    'B2': set(),
    'B3': set(),
    'B4': {'D6'},
    'B5': set(),
    'B6': {'D7'},
    'B7': set(),
    'B8': set(),
    'B9': {'D8'},
    'B10': set(),
    'B11': set(),
    'B12': {'D9'},
    'B13': set(),
    'B14': {'D10'},
    'B15': set(),
    'B16': {'D11'},
    'B17': {'D12'},
    'B18': set(),
    'B19': {'D13'},
    'B20': {'D3', 'D4', 'D5', 'D14', 'D15', 'D16', 'D17'},
    'B21': {'D18'},
    'B22': set(),
    'B23': set(),
}

# kill[B]: Definitions killed by definitions in gen[B]
kill = {
    'B1': {'D7', 'D8', 'D9', 'D13', 'D10'},
    'B2': set(),
    'B3': set(),
    'B4': set(),
    'B5': set(),
    'B6': {'D3', 'D8'},
    'B7': set(),
    'B8': set(),
    'B9': {'D3', 'D7'},
    'B10': set(),
    'B11': set(),
    'B12': {'D4', 'D13'},
    'B13': set(),
    'B14': {'D5'},
    'B15': set(),
    'B16': {'D12', 'D18'},
    'B17': {'D11', 'D18'},
    'B18': set(),
    'B19': {'D4', 'D9'},
    'B20': {'D0', 'D2', 'D7', 'D8', 'D9', 'D10', 'D13'},
    'B21': {'D11', 'D12'},
    'B22': set(),
    'B23': set(),
}

# Predecessors for each block (from CFG)
predecessors = {
    'B1': set(),
    'B2': {'B1', 'B22'},
    'B3': {'B2'},
    'B4': {'B3'},
    'B5': {'B4'},
    'B6': {'B5'},
    'B7': {'B5', 'B6'},
    'B8': {'B4'},
    'B9': {'B8'},
    'B10': {'B8', 'B9'},
    'B11': {'B4'},
    'B12': {'B11'},
    'B13': {'B11', 'B12'},
    'B14': {'B4'},
    'B15': {'B4'},
    'B16': {'B3', 'B4', 'B7', 'B10', 'B13', 'B14'},
    'B17': {'B16'},
    'B18': {'B17'},
    'B19': {'B18'},
    'B20': {'B18'},
    'B21': {'B19', 'B20'},
    'B22': {'B17', 'B21'},
    'B23': set(),
}

# Get all block names in order
blocks = [f'B{i}' for i in range(1, 24)]

# --- Step 4c: Iterative Computation ---
in_sets = {b: set() for b in blocks}
out_sets = {b: set() for b in blocks}

# Start by adding global definitions as "reaching" the entry block
in_sets['B1'] = {'D0', 'D2'} # D0=score, D2=board

changed = True
iteration = 0
print("Starting iterative analysis...")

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
            new_in.update({'D0', 'D2'}) # Globals always reach the start
            
        in_sets[b] = new_in
        
        # 2. Calculate new out[B] = gen[B] U (in[B] - kill[B])
        new_out = gen[b].union(in_sets[b].difference(kill[b]))
        
        # 3. Check for convergence
        if new_out != out_sets[b]:
            out_sets[b] = new_out
            changed = True

print(f"\nConvergence reached after {iteration} iterations.")

# --- Final Step: Produce Results Table ---
print("\n--- Final Reaching Definitions ---")
print(f"{'Block':<7} | {'gen[B]':<30} | {'in[B]':<55} | {'out[B]':<55}")
print("-" * 145)

def format_set(s):
    # Helper to sort the set (e.g., D1, D2, D10) for clean printing
    if not s:
        return "{}"
    return "{" + ", ".join(sorted(list(s), key=lambda x: int(x[1:]))) + "}"

for b in blocks:
    print(f"{b:<7} | {format_set(gen[b]):<30} | {format_set(in_sets[b]):<55} | {format_set(out_sets[b]):<55}")
