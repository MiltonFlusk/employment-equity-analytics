import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load annual summary
df = pd.read_csv(
    "data/processed/summaries/annual_workforce_summary.csv"
)

# Create output directory
output_dir = Path("outputs/figures")
output_dir.mkdir(parents=True, exist_ok=True)

# Create chart
plt.figure(figsize=(11, 6))

plt.plot(
    df["submission_year"],
    df["total_workforce"],
    marker="o",
    linewidth=2
)

plt.title(
    "Annual Workforce Across 500 Employers (2013–2024)",
    fontsize=14
)

plt.xlabel("Submission Year")
plt.ylabel("Total Workforce")

plt.xticks(df["submission_year"], rotation=45)

plt.grid(True, alpha=0.3)

plt.tight_layout()

# Save chart
output_path = output_dir / "annual_workforce_trend.png"

plt.savefig(
    output_path,
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print(f"Chart saved to: {output_path}")
