# Name: <Your Name>
# Roll Number: <Your Roll Number>
# Unit: 5
# Question Number: 5.3 - Executive Business Analytics Dashboard

import numpy as np
import matplotlib.pyplot as plt

def main():
    np.random.seed(7)
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
              "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    revenue = np.array([120, 135, 142, 150, 165, 178, 170, 185, 195, 210, 225, 240])
    expenses = np.array([90, 95, 100, 105, 112, 118, 115, 122, 130, 138, 145, 152])
    profit = revenue - expenses
    ad_spend = np.array([10, 12, 14, 13, 16, 18, 17, 19, 21, 23, 25, 28])

    categories = ["Electronics", "Clothing", "Home", "Books"]
    cat_sales = [680, 420, 390, 210]
    order_values = np.random.normal(loc=85, scale=22, size=150).clip(20, 160)

    fig, axes = plt.subplots(2, 2, figsize=(12, 8))
    fig.suptitle("Executive Business Analytics Dashboard (12 Months)", fontsize=14, fontweight="bold")

    # 1. Line Plot: Revenue vs Expenses
    axes[0, 0].plot(months, revenue, marker="o", label="Revenue", color="#2c7bb6")
    axes[0, 0].plot(months, expenses, marker="s", label="Expenses", color="#d7191c")
    axes[0, 0].set_title("Monthly Revenue vs Expenses")
    axes[0, 0].set_ylabel("Amount ($k)")
    axes[0, 0].legend()
    axes[0, 0].grid(True, linestyle="--", alpha=0.5)

    # 2. Scatter Plot: Ad Spend vs Profit
    axes[0, 1].scatter(ad_spend, profit, color="#1a9641", s=70, edgecolor="black")
    axes[0, 1].set_title("Ad Spend vs Profit")
    axes[0, 1].set_xlabel("Ad Spend ($k)")
    axes[0, 1].set_ylabel("Profit ($k)")
    axes[0, 1].grid(True, linestyle="--", alpha=0.5)

    # 3. Bar Chart: Category-wise Sales
    axes[1, 0].bar(categories, cat_sales, color=["#4c72b0", "#dd8452", "#55a868", "#8172b2"])
    axes[1, 0].set_title("Category-Wise Sales")
    axes[1, 0].set_ylabel("Sales ($k)")
    axes[1, 0].grid(axis="y", linestyle="--", alpha=0.5)

    # 4. Histogram: Order Value Distribution
    axes[1, 1].hist(order_values, bins=12, color="#64b5cd", edgecolor="black", alpha=0.85)
    axes[1, 1].set_title("Order Value Distribution")
    axes[1, 1].set_xlabel("Order Value ($)")
    axes[1, 1].set_ylabel("Frequency")
    axes[1, 1].grid(axis="y", linestyle="--", alpha=0.5)

    plt.tight_layout(rect=[0, 0, 1, 0.95])
    plt.savefig("dashboard.png", dpi=150)
    plt.close()
    print("Saved dashboard.png.")

if __name__ == "__main__":
    main()
