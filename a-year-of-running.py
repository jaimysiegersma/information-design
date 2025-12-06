import pandas as pd
import matplotlib.pyplot as plt

# 1. LOAD DATA
# Read the CSV file directly
df = pd.read_csv('a-year-of-running-2025-dec-distance-per-month.csv')

# Inspect the first few rows to ensure it loaded correctly
print(df.head())

# 2. PROCESS DATA
# Calculate Cumulative Sum (The Area Chart Data)
df['Monthly Cumulative Distance (kM)'] = df['Monthly Distance (kM)'].cumsum()

# 3. VISUALIZATION
# Create the figure and the primary axis (for the bars)
fig, ax1 = plt.subplots(figsize=(10, 6))

# Plot Bar Chart (Monthly Distance) on Axis 1
bars = ax1.bar(df['Month Year'], df['Monthly Distance (kM)'], color='#007acc', label='Monthly KM', alpha=0.6)
ax1.set_ylabel('Monthly Distance (km)', color='#007acc', fontsize=12)
ax1.tick_params(axis='y', labelcolor='#007acc')
ax1.set_xlabel('Month', fontsize=12)

# Create a twin axis sharing the same x-axis
ax2 = ax1.twinx()

# Plot Area Chart (Cumulative) on Axis 2
# We use plot() then fill_between() to create the area effect
ax2.plot(df['Month Year'], df['Monthly Cumulative Distance (kM)'], color='#ff7f0e', label='Total Year Volume', linewidth=2)
ax2.fill_between(df['Month Year'], df['Monthly Cumulative Distance (kM)'], color='#ff7f0e', alpha=0.2)

ax2.set_ylabel('Cumulative Distance (km)', color='#ff7f0e', fontsize=12)
ax2.tick_params(axis='y', labelcolor='#ff7f0e')

# Formatting
plt.title('Running Progress in 2025: Monthly vs Cumulative', fontsize=16)
ax1.grid(True, which='major', axis='y', linestyle='--', alpha=0.5)

# Add data labels on bars
for bar in bars:
    height = bar.get_height()
    ax1.text(bar.get_x() + bar.get_width()/2., height,
             f'{height}', ha='center', va='bottom')

plt.tight_layout()
plt.savefig('running_chart.png') # Saves the image to your folder
print("Chart saved as running_chart.png")
plt.show() # Opens the window