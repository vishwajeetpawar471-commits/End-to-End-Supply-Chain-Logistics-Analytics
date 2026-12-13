
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import matplotlib.dates as mdates

from pathlib import Path
from mysql_connection import get_connection


# ==========================================
# PROJECT CONFIGURATION
# ==========================================

output_folder = Path("reports/figures")
output_folder.mkdir(parents=True, exist_ok=True)

connection = None

print("=" * 55)
print("SUPPLY CHAIN - PROFESSIONAL DATA VISUALIZATION")
print("=" * 55)


try:
    # ==========================================
    # STEP 1: LOAD DATA
    # ==========================================

    connection = get_connection()

    print("\nLoading data from MySQL...")

    df = pd.read_sql_query(
        "SELECT * FROM supply_chain_cleaned",
        connection
    )

    print("Data loaded successfully:", df.shape)

    # Data preparation
    df["order_date"] = pd.to_datetime(df["order_date"])
    df["sales"] = pd.to_numeric(df["sales"])
    df["order_profit"] = pd.to_numeric(df["order_profit"])

    # Common formatting
    plt.rcParams["figure.figsize"] = (12, 7)
    plt.rcParams["font.size"] = 10
    plt.rcParams["axes.titleweight"] = "bold"


    # ==========================================
    # CHART 1: DELIVERY STATUS DISTRIBUTION
    # ==========================================

    print("\nCreating Chart 1: Delivery Status...")

    status_counts = df["delivery_status"].value_counts()
    total_items = status_counts.sum()

    fig, ax = plt.subplots(figsize=(11, 6))

    bars = ax.bar(
        status_counts.index,
        status_counts.values
    )

    for bar, value in zip(bars, status_counts.values):
        percentage = value / total_items * 100

        ax.annotate(
            f"{value:,}\n({percentage:.1f}%)",
            xy=(bar.get_x() + bar.get_width() / 2, bar.get_height()),
            xytext=(0, 5),
            textcoords="offset points",
            ha="center",
            fontsize=9
        )

    ax.set_title(
        "Delivery Status Distribution",
        fontsize=16,
        pad=20
    )

    ax.set_xlabel("Delivery Status")
    ax.set_ylabel("Number of Order Items")

    ax.yaxis.set_major_formatter(
        ticker.StrMethodFormatter("{x:,.0f}")
    )

    ax.tick_params(axis="x", rotation=15)
    ax.grid(axis="y", alpha=0.3)
    ax.set_axisbelow(True)

    plt.tight_layout()

    plt.savefig(
        output_folder / "delivery_status.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()


    # ==========================================
    # CHART 2: MONTHLY SALES TREND
    # ==========================================

    print("Creating Chart 2: Monthly Sales...")

    df["month"] = df["order_date"].dt.to_period("M")

    monthly_sales = (
        df.groupby("month")["sales"]
        .sum()
        .sort_index()
    )

    monthly_sales.index = monthly_sales.index.to_timestamp()

    fig, ax = plt.subplots(figsize=(14, 7))

    ax.plot(
        monthly_sales.index,
        monthly_sales.values,
        marker="o",
        linewidth=2,
        markersize=5
    )

    # Highlight highest sales month
    peak_date = monthly_sales.idxmax()
    peak_value = monthly_sales.max()

    ax.annotate(
        f"Peak: {peak_value:,.0f}",
        xy=(peak_date, peak_value),
        xytext=(10, 15),
        textcoords="offset points",
        arrowprops={"arrowstyle": "->"}
    )

    ax.set_title(
        "Monthly Sales Performance",
        fontsize=16,
        pad=20
    )

    ax.set_xlabel("Month")
    ax.set_ylabel("Total Sales")

    ax.yaxis.set_major_formatter(
        ticker.StrMethodFormatter("{x:,.0f}")
    )

    ax.xaxis.set_major_locator(
        mdates.MonthLocator(interval=3)
    )

    ax.xaxis.set_major_formatter(
        mdates.DateFormatter("%b %Y")
    )

    ax.grid(True, alpha=0.3)
    ax.set_axisbelow(True)

    plt.xticks(rotation=30)
    plt.tight_layout()

    plt.savefig(
        output_folder / "monthly_sales.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()


    # ==========================================
    # CHART 3: LATE DELIVERY BY SHIPPING MODE
    # ==========================================

    print("Creating Chart 3: Shipping Mode...")

    df["is_late"] = (
        df["delivery_status"] == "Late delivery"
    )

    shipping_summary = (
        df.groupby("shipping_mode")
        .agg(
            total_items=("is_late", "size"),
            late_items=("is_late", "sum")
        )
    )

    shipping_summary["late_rate"] = (
        shipping_summary["late_items"]
        / shipping_summary["total_items"] * 100
    )

    shipping_summary = shipping_summary.sort_values(
        "late_rate",
        ascending=False
    )

    fig, ax = plt.subplots(figsize=(11, 6))

    bars = ax.bar(
        shipping_summary.index,
        shipping_summary["late_rate"]
    )

    for bar, rate in zip(
        bars,
        shipping_summary["late_rate"]
    ):
        ax.annotate(
            f"{rate:.2f}%",
            xy=(bar.get_x() + bar.get_width() / 2, bar.get_height()),
            xytext=(0, 5),
            textcoords="offset points",
            ha="center",
            fontsize=10,
            fontweight="bold"
        )

    ax.set_title(
        "Late Delivery Rate by Shipping Mode",
        fontsize=16,
        pad=20
    )

    ax.set_xlabel("Shipping Mode")
    ax.set_ylabel("Late Delivery Rate (%)")

    ax.set_ylim(0, 110)

    ax.yaxis.set_major_formatter(
        ticker.PercentFormatter(xmax=100)
    )

    ax.grid(axis="y", alpha=0.3)
    ax.set_axisbelow(True)

    plt.tight_layout()

    plt.savefig(
        output_folder / "shipping_mode_late_rate.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()


    # ==========================================
    # CHART 4: TOP 10 PRODUCT CATEGORIES BY PROFIT
    # ==========================================

    print("Creating Chart 4: Category Profit...")

    category_profit = (
        df.groupby("category_name")["order_profit"]
        .sum()
        .nlargest(10)
        .sort_values()
    )

    fig, ax = plt.subplots(figsize=(12, 7))

    bars = ax.barh(
        category_profit.index,
        category_profit.values
    )

    for bar, value in zip(
        bars,
        category_profit.values
    ):
        ax.annotate(
            f"{value:,.0f}",
            xy=(bar.get_width(), bar.get_y() + bar.get_height() / 2),
            xytext=(6, 0),
            textcoords="offset points",
            va="center",
            fontsize=9
        )

    ax.set_title(
        "Top 10 Product Categories by Profit",
        fontsize=16,
        pad=20
    )

    ax.set_xlabel("Total Profit")
    ax.set_ylabel("Product Category")

    ax.xaxis.set_major_formatter(
        ticker.StrMethodFormatter("{x:,.0f}")
    )

    ax.grid(axis="x", alpha=0.3)
    ax.set_axisbelow(True)

    plt.tight_layout()

    plt.savefig(
        output_folder / "category_profit.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()


    # ==========================================
    # FINAL SUMMARY
    # ==========================================

    print("\n" + "=" * 55)
    print("ALL VISUALIZATIONS CREATED SUCCESSFULLY!")
    print("=" * 55)

    print("\nGenerated Files:")

    for file in sorted(output_folder.glob("*.png")):
        print(file)

    print("\nTotal Charts:", len(list(output_folder.glob("*.png"))))


except Exception as error:
    print("\nERROR:", error)

finally:
    if connection and connection.is_connected():
        connection.close()
        print("\nMySQL connection closed.")
