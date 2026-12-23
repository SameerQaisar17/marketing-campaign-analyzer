import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# ==========================================
# 1. LOAD DATASET
# ==========================================

BASE_DIR = Path(__file__).resolve().parent
file_path = BASE_DIR / "marketing_campaign.csv"

if not file_path.exists():
    raise FileNotFoundError(
        "Dataset not found. Run download_dataset.py first."
    )

df = pd.read_csv(file_path, sep=None, engine="python")

print("\nMARKETING CAMPAIGN PERFORMANCE ANALYZER")
print("=" * 55)

# ==========================================
# 2. CLEAN DATA
# ==========================================

df.columns = df.columns.str.strip()

required_columns = [
    "ID", "Year_Birth", "Income",
    "MntWines", "MntFruits", "MntMeatProducts",
    "MntFishProducts", "MntSweetProducts",
    "MntGoldProds", "Response"
]

missing_columns = [
    col for col in required_columns if col not in df.columns
]

if missing_columns:
    raise ValueError(
        f"Dataset is missing required columns: {missing_columns}"
    )

df = df.drop_duplicates()

numeric_columns = [
    "Year_Birth", "Income",
    "MntWines", "MntFruits", "MntMeatProducts",
    "MntFishProducts", "MntSweetProducts",
    "MntGoldProds"
]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df = df.dropna(subset=numeric_columns)

df = df[df["Income"] > 0]
df = df[df["Year_Birth"] > 1900]

# ==========================================
# 3. CUSTOMER ANALYSIS
# ==========================================

spending_columns = [
    "MntWines",
    "MntFruits",
    "MntMeatProducts",
    "MntFishProducts",
    "MntSweetProducts",
    "MntGoldProds"
]

df["Total_Spending"] = df[spending_columns].sum(axis=1)

current_year = pd.Timestamp.now().year
df["Age"] = current_year - df["Year_Birth"]

total_customers = len(df)
average_income = df["Income"].mean()
average_spending = df["Total_Spending"].mean()
total_spending = df["Total_Spending"].sum()

# ==========================================
# 4. CAMPAIGN PERFORMANCE
# ==========================================

campaign_columns = [
    col for col in
    ["AcceptedCmp1", "AcceptedCmp2", "AcceptedCmp3",
     "AcceptedCmp4", "AcceptedCmp5"]
    if col in df.columns
]

for col in campaign_columns + ["Response"]:
    df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0)

campaign_acceptance = df[campaign_columns].sum()

total_acceptances = campaign_acceptance.sum()

response_count = df["Response"].sum()
response_rate = (response_count / total_customers) * 100

if campaign_columns:
    campaign_rates = (
        df[campaign_columns].mean() * 100
    )
else:
    campaign_rates = pd.Series(dtype=float)

# ==========================================
# 5. PRINT RESULTS
# ==========================================

print("\nCUSTOMER OVERVIEW")
print("-" * 40)

print(f"Total customers: {total_customers:,}")
print(f"Average customer income: ${average_income:,.2f}")
print(f"Average customer spending: ${average_spending:,.2f}")
print(f"Total customer spending: ${total_spending:,.2f}")

print("\nMARKETING CAMPAIGN RESULTS")
print("-" * 40)

print(f"Total campaign acceptances: {total_acceptances:,}")
print(f"Final campaign responses: {response_count:,}")
print(f"Final campaign response rate: {response_rate:.2f}%")

print("\nINDIVIDUAL CAMPAIGN ACCEPTANCE")
print("-" * 40)

for campaign, acceptances in campaign_acceptance.items():
    print(f"{campaign}: {acceptances:,}")

print("\nPRODUCT SPENDING")
print("-" * 40)

for product in spending_columns:
    print(
        f"{product}: "
        f"${df[product].sum():,.2f}"
    )

# ==========================================
# 6. CUSTOMER INSIGHTS
# ==========================================

print("\nBUSINESS INSIGHTS")
print("-" * 40)

best_product = df[spending_columns].sum().idxmax()
best_campaign = (
    campaign_acceptance.idxmax()
    if len(campaign_acceptance) > 0
    else "Not available"
)

print(f"Most popular spending category: {best_product}")
print(f"Best campaign by acceptances: {best_campaign}")

print(
    f"Customers responding to the final campaign: "
    f"{response_rate:.2f}%"
)

# ==========================================
# 7. CREATE VISUALIZATIONS
# ==========================================

sns.set_theme(style="whitegrid")

fig, axes = plt.subplots(2, 2, figsize=(16, 11))

# Product spending
product_totals = df[spending_columns].sum().sort_values(
    ascending=False
)

sns.barplot(
    x=product_totals.values,
    y=product_totals.index,
    ax=axes[0, 0]
)

axes[0, 0].set_title("Spending by Product Category")
axes[0, 0].set_xlabel("Total Spending")
axes[0, 0].set_ylabel("Product Category")

# Campaign acceptance
if len(campaign_acceptance) > 0:
    sns.barplot(
        x=campaign_acceptance.index,
        y=campaign_acceptance.values,
        ax=axes[0, 1]
    )

    axes[0, 1].set_title("Campaign Acceptance")
    axes[0, 1].set_xlabel("Campaign")
    axes[0, 1].set_ylabel("Number of Acceptances")
else:
    axes[0, 1].set_visible(False)

# Customer age distribution
sns.histplot(
    df["Age"],
    bins=20,
    kde=True,
    ax=axes[1, 0]
)

axes[1, 0].set_title("Customer Age Distribution")
axes[1, 0].set_xlabel("Age")
axes[1, 0].set_ylabel("Number of Customers")

# Income vs spending
sns.scatterplot(
    data=df,
    x="Income",
    y="Total_Spending",
    alpha=0.6,
    ax=axes[1, 1]
)

axes[1, 1].set_title("Customer Income vs Total Spending")
axes[1, 1].set_xlabel("Annual Income")
axes[1, 1].set_ylabel("Total Spending")

plt.suptitle(
    "Marketing Campaign Performance Analysis",
    fontsize=17,
    fontweight="bold"
)

plt.tight_layout()

output_file = BASE_DIR / "marketing_analysis.png"

plt.savefig(
    output_file,
    dpi=300,
    bbox_inches="tight"
)

print(f"\nAnalysis chart saved to: {output_file}")

plt.show()

print("\nMARKETING ANALYSIS COMPLETED SUCCESSFULLY!")