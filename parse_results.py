import json
import csv
import os
from collections import defaultdict

# --- 1. DEFINE 2024 CWE TOP 25 LIST ---
# Source: https://cwe.mitre.org/top25/archive/2024/2024_cwe_top25.html
CWE_TOP_25_2024 = {
    "CWE-79", "CWE-787", "CWE-89", "CWE-352", "CWE-22", "CWE-125", "CWE-78",
    "CWE-416", "CWE-862", "CWE-434", "CWE-94", "CWE-20", "CWE-77", "CWE-287",
    "CWE-269", "CWE-502", "CWE-200", "CWE-863", "CWE-918", "CWE-119",
    "CWE-476", "CWE-798", "CWE-190", "CWE-400", "CWE-306"
}

def is_in_top_25(cwe_id):
    """Checks if a CWE ID is in the Top 25 list."""
    if not cwe_id:
        return False
    if not cwe_id.startswith("CWE-"):
        cwe_id = f"CWE-{cwe_id}"
    return cwe_id in CWE_TOP_25_2024

def parse_bandit(json_file):
    """Parses a Bandit JSON output file and returns a list of CWE IDs."""
    cwes = []
    try:
        with open(json_file, 'r') as f:
            data = json.load(f)
        for result in data.get('results', []):
            cwe_id = result.get('issue_cwe', {}).get('id')
            if cwe_id:
                cwes.append(f"CWE-{cwe_id}")
    except Exception as e:
        print(f"Error parsing Bandit file {json_file}: {e}")
    return cwes

def parse_semgrep(json_file):
    """Parses a Semgrep JSON output file and returns a list of CWE IDs."""
    cwes = []
    try:
        with open(json_file, 'r') as f:
            data = json.load(f)
        for result in data.get('results', []):
            cwe_tags = result.get('extra', {}).get('metadata', {}).get('cwe', [])
            if not isinstance(cwe_tags, list):
                cwe_tags = [cwe_tags]
            
            for tag in cwe_tags:
                cwe_id = tag.split(':')[0]
                if cwe_id.startswith("CWE-"):
                    cwes.append(cwe_id)
    except Exception as e:
        print(f"Error parsing Semgrep file {json_file}: {e}")
    return cwes

def parse_snyk(json_file):
    """Parses a Snyk (SARIF format) JSON output file and returns a list of CWE IDs."""
    cwes = []
    rules_map = {} # This will map ruleId to a list of CWEs
    
    try:
        with open(json_file, 'r') as f:
            data = json.load(f)
        
        for run in data.get('runs', []):
            # 1. Build a map of all rules and their CWEs
            for rule in run.get('tool', {}).get('driver', {}).get('rules', []):
                rule_id = rule.get('id')
                cwe_list_from_rule = rule.get('properties', {}).get('cwe', [])
                
                if rule_id and cwe_list_from_rule:
                    formatted_cwes = []
                    for cwe_id in cwe_list_from_rule:
                        if cwe_id.startswith("CWE-"):
                            formatted_cwes.append(cwe_id)
                        else:
                            formatted_cwes.append(f"CWE-{cwe_id}")
                    rules_map[rule_id] = formatted_cwes
            
            # 2. Go through all results and use the map
            for result in run.get('results', []):
                rule_id = result.get('ruleId')
                if rule_id in rules_map:
                    cwes.extend(rules_map[rule_id])
                    
    except Exception as e:
        print(f"Error parsing Snyk file {json_file}: {e}")
    return cwes

def calculate_iou(set1, set2):
    """Calculates the Intersection over Union (Jaccard Index) of two sets."""
    intersection = len(set1.intersection(set2))
    union = len(set1.union(set2))
    if union == 0:
        return 0.0
    return intersection / union

def main():
    scan_dir = 'scan_results'
    projects = ['flask', 'pandas', 'scikit-learn']
    tools = ['bandit', 'semgrep', 'snyk']
    
    cwe_counts = defaultdict(int)
    all_findings = {} # (project, tool) -> [CWEs]
    tool_cwe_sets = defaultdict(set) # tool -> {unique CWEs}

    print("--- PHASE 3: DATA PROCESSING ---")
    print("Starting processing of 9 scan files...")

    for project in projects:
        for tool in tools:
            filename = f"{tool}_{project}.json"
            filepath = os.path.join(scan_dir, filename)
            
            if not os.path.exists(filepath):
                print(f"Warning: File not found {filepath}")
                continue

            cwe_list = []
            if tool == 'bandit':
                cwe_list = parse_bandit(filepath)
            elif tool == 'semgrep':
                cwe_list = parse_semgrep(filepath)
            elif tool == 'snyk':
                cwe_list = parse_snyk(filepath)
            
            all_findings[(project, tool)] = cwe_list
            tool_cwe_sets[tool].update(cwe_list) # Add to unique set for this tool
            
            for cwe_id in cwe_list:
                cwe_counts[(project, tool, cwe_id)] += 1

    print("Aggregation complete. Writing to results.csv...")
    output_csv_file = 'results.csv'
    csv_header = ['Project_name', 'Tool_name', 'CWE_ID', 'Number of Findings', 'Is_In_CWE_Top_25?']
    
    with open(output_csv_file, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(csv_header)
        for (project, tool, cwe_id), count in sorted(cwe_counts.items()):
            is_top_25 = is_in_top_25(cwe_id)
            writer.writerow([project, tool, cwe_id, count, is_top_25])
    print(f"Successfully created {output_csv_file}")
    print("--- PHASE 3 COMPLETE ---")

    # ===================================================================
    # --- PHASE 4: ANALYSIS (NEW) ---
    # ===================================================================
    print("\n\n--- PHASE 4: ANALYSIS ---")

    # --- Part A: Tool-level CWE Coverage Analysis ---
    print("\n--- Tool-level CWE Top 25 Coverage ---")
    
    bandit_cwes = tool_cwe_sets['bandit']
    semgrep_cwes = tool_cwe_sets['semgrep']
    snyk_cwes = tool_cwe_sets['snyk']
    
    total_top_25_list_size = len(CWE_TOP_25_2024)
    print(f"Total CWEs in 2024 Top 25 list: {total_top_25_list_size}")
    
    bandit_top_25_found = bandit_cwes.intersection(CWE_TOP_25_2024)
    semgrep_top_25_found = semgrep_cwes.intersection(CWE_TOP_25_2024)
    snyk_top_25_found = snyk_cwes.intersection(CWE_TOP_25_2024)
    
    bandit_coverage = (len(bandit_top_25_found) / total_top_25_list_size) * 100
    semgrep_coverage = (len(semgrep_top_25_found) / total_top_25_list_size) * 100
    snyk_coverage = (len(snyk_top_25_found) / total_top_25_list_size) * 100
    
    print(f"Bandit:  Found {len(bandit_top_25_found)} Top 25 CWEs. Coverage: {bandit_coverage:.2f}%")
    print(f"Semgrep: Found {len(semgrep_top_25_found)} Top 25 CWEs. Coverage: {semgrep_coverage:.2f}%")
    print(f"Snyk:    Found {len(snyk_top_25_found)} Top 25 CWEs. Coverage: {snyk_coverage:.2f}%")

    # --- Part B: Pairwise Agreement (IoU) Analysis ---
    iou_bandit_semgrep = calculate_iou(bandit_cwes, semgrep_cwes)
    iou_bandit_snyk = calculate_iou(bandit_cwes, snyk_cwes)
    iou_semgrep_snyk = calculate_iou(semgrep_cwes, snyk_cwes)
    
    print("\n--- Pairwise Agreement (IoU) Matrix ---")
    print(f"{'':<10} | {'Bandit':<10} | {'Semgrep':<10} | {'Snyk':<10}")
    print(f"{'-'*10} | {'-'*10} | {'-'*10} | {'-'*10}")
    print(f"{'Bandit':<10} | {1.0:<10.3f} | {iou_bandit_semgrep:<10.3f} | {iou_bandit_snyk:<10.3f}")
    print(f"{'Semgrep':<10} | {iou_bandit_semgrep:<10.3f} | {1.0:<10.3f} | {iou_semgrep_snyk:<10.3f}")
    print(f"{'Snyk':<10} | {iou_bandit_snyk:<10.3f} | {iou_semgrep_snyk:<10.3f} | {1.0:<10.3f}")
    print("\n--- ANALYSIS COMPLETE ---")

if __name__ == "__main__":
    main()
