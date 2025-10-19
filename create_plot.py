import matplotlib.pyplot as plt
import numpy as np

print("Generating CWE Top 25 Coverage plot...")

# --- Data from our analysis step ---
tools = ['Bandit', 'Semgrep', 'Snyk']
coverage_percentages = [28.00, 24.00, 16.00]
# ----------------------------------

# Create the bar chart
plt.figure(figsize=(10, 6))
bars = plt.bar(tools, coverage_percentages, color=['#1f77b4', '#ff7f0e', '#2ca02c'])

# Add labels and title
plt.xlabel('Analysis Tool', fontsize=12)
plt.ylabel('CWE Top 25 Coverage (%)', fontsize=12)
plt.title('CWE Top 25 Coverage by SAST Tool', fontsize=14, fontweight='bold')
plt.ylim(0, 100) # Set Y-axis from 0 to 100 for percentage
plt.grid(axis='y', linestyle='--', alpha=0.7)

# Add the percentage value on top of each bar
for bar in bars:
    yval = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2.0, yval + 2, f'{yval:.2f}%', 
             ha='center', va='bottom', fontsize=11, fontweight='bold')

# Save the plot to a file
output_filename = 'cwe_top25_coverage.png'
plt.savefig(output_filename)

print(f"Successfully saved plot as '{output_filename}'")
