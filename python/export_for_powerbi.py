
import pandas as pd
from pathlib import Path
from mysql_connection import get_connection


# ==========================================
# PROJECT CONFIGURATION
# ==========================================

output_folder = Path("reports/exports")
output_folder.mkdir(parents=True, exist_ok=True)

connection = None

print("=" * 55)
print("SUPPLY CHAIN - POWER BI DATA EXPORT")
print("=" * 55)


try:
    # ==========================================
    # STEP 1: LOAD DATA FROM MYSQL
    # ==========================================

    connection = get_connection()

    print("\nLoading cleaned data from MySQL...")

    df = pd.read_sql_query(
        "SELECT * FROM supply_chain_cleaned",
        connection
    )

    print("Data loaded:", df.shape)

    # ==========================================
    # STEP 2: DATA TYPE CONVERSION
    # ==========================================

    df["order_date"] = pd.to_datetime(df["order_date"])

    numeric_columns = [
        "sales",
        "order_profit",
        "benefit_per_order",
        "quantity",
        "actual_shipping_days",
        "scheduled_shipping_days"
    ]

    for col in numeric_columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df["is_late"] = (
        df["delivery_status"] == "Late delivery"
    )

    df["is_loss"] = df["order_profit"] < 0

    # ==========================================
    # EXPORT 1: OVERALL KPI SUMMARY
    # ==========================================

    print("\nExporting 1: Overall KPI Summary...")

    total_sales = df["sales"].sum()
    total_profit = df["order_profit"].sum()

    kpi_summary = pd.DataFrame([{
        "total_order_items": df["order_item_id"].nunique(),
        "total_orders": df["order_id"].nunique(),
        "total_customers": df["customer_id"].nunique(),
        "total_quantity": df["quantity"].sum(),
        "total_sales": total_sales,
        "total_profit": total_profit,
        "profit_margin_pct": (
            total_profit / total_sales * 100
            if total_sales else 0
        ),
        "late_delivery_items": df["is_late"].sum(),
        "late_delivery_rate_pct": (
            df["is_late"].mean() * 100
        ),
        "loss_making_items": df["is_loss"].sum()
    }])

    kpi_summary.to_csv(
        output_folder / "overall_kpi_summary.csv",
        index=False,
        encoding="utf-8-sig"
    )

    # ==========================================
    # EXPORT 2: MONTHLY SALES AND PROFIT
    # ==========================================

    print("Exporting 2: Monthly Sales and Profit...")

    df["month"] = df["order_date"].dt.to_period("M").astype(str)

    monthly_summary = (
        df.groupby("month")
        .agg(
            order_items=("order_item_id", "nunique"),
            total_orders=("order_id", "nunique"),
            total_sales=("sales", "sum"),
            total_profit=("order_profit", "sum"),
            quantity_sold=("quantity", "sum"),
            late_items=("is_late", "sum")
        )
        .reset_index()
        .sort_values("month")
    )

    monthly_summary["profit_margin_pct"] = (
        monthly_summary["total_profit"]
        / monthly_summary["total_sales"] * 100
    )

    monthly_summary["late_delivery_rate_pct"] = (
        monthly_summary["late_items"]
        / monthly_summary["order_items"] * 100
    )

    monthly_summary.to_csv(
        output_folder / "monthly_sales_profit.csv",
        index=False,
        encoding="utf-8-sig"
    )

    # ==========================================
    # EXPORT 3: DELIVERY PERFORMANCE
    # ==========================================

    print("Exporting 3: Delivery Performance...")

    delivery_summary = (
        df.groupby("delivery_status")
        .agg(
            order_items=("order_item_id", "nunique"),
            total_sales=("sales", "sum"),
            total_profit=("order_profit", "sum")
        )
        .reset_index()
    )

    delivery_summary["percentage_of_items"] = (
        delivery_summary["order_items"]
        / delivery_summary["order_items"].sum() * 100
    )

    delivery_summary.to_csv(
        output_folder / "delivery_performance.csv",
        index=False,
        encoding="utf-8-sig"
    )

    # ==========================================
    # EXPORT 4: SHIPPING MODE PERFORMANCE
    # ==========================================

    print("Exporting 4: Shipping Mode Performance...")

    shipping_summary = (
        df.groupby("shipping_mode")
        .agg(
            total_items=("order_item_id", "nunique"),
            late_items=("is_late", "sum"),
            total_sales=("sales", "sum"),
            total_profit=("order_profit", "sum"),
            avg_actual_shipping_days=("actual_shipping_days", "mean"),
            avg_scheduled_shipping_days=("scheduled_shipping_days", "mean")
        )
        .reset_index()
    )

    shipping_summary["late_delivery_rate_pct"] = (
        shipping_summary["late_items"]
        / shipping_summary["total_items"] * 100
    )

    shipping_summary.to_csv(
        output_folder / "shipping_mode_performance.csv",
        index=False,
        encoding="utf-8-sig"
    )

    # ==========================================
    # EXPORT 5: PRODUCT CATEGORY PROFITABILITY
    # ==========================================

    print("Exporting 5: Category Profitability...")

    category_summary = (
        df.groupby("category_name")
        .agg(
            total_items=("order_item_id", "nunique"),
            total_orders=("order_id", "nunique"),
            quantity_sold=("quantity", "sum"),
            total_sales=("sales", "sum"),
            total_profit=("order_profit", "sum")
        )
        .reset_index()
        .sort_values("total_profit", ascending=False)
    )

    category_summary["profit_margin_pct"] = (
        category_summary["total_profit"]
        / category_summary["total_sales"] * 100
    )

    category_summary.to_csv(
        output_folder / "category_profitability.csv",
        index=False,
        encoding="utf-8-sig"
    )

    # ==========================================
    # EXPORT 6: REGIONAL PERFORMANCE
    # ==========================================

    print("Exporting 6: Regional Performance...")

    regional_summary = (
        df.groupby("order_region")
        .agg(
            total_items=("order_item_id", "nunique"),
            late_items=("is_late", "sum"),
            total_orders=("order_id", "nunique"),
            total_sales=("sales", "sum"),
            total_profit=("order_profit", "sum")
        )
        .reset_index()
    )

    regional_summary["late_delivery_rate_pct"] = (
        regional_summary["late_items"]
        / regional_summary["total_items"] * 100
    )

    regional_summary["profit_margin_pct"] = (
        regional_summary["total_profit"]
        / regional_summary["total_sales"] * 100
    )

    regional_summary.to_csv(
        output_folder / "regional_performance.csv",
        index=False,
        encoding="utf-8-sig"
    )

    # ==========================================
    # FINAL VERIFICATION
    # ==========================================

    print("\n" + "=" * 55)
    print("POWER BI EXPORT COMPLETED SUCCESSFULLY!")
    print("=" * 55)

    exported_files = sorted(output_folder.glob("*.csv"))

    for file in exported_files:
        print(f"{file.name} | {file.stat().st_size:,} bytes")

    print("\nTotal CSV files exported:", len(exported_files))

    print("\nOVERALL KPI PREVIEW:")
    print(kpi_summary.T)

except Exception as error:
    print("\nEXPORT FAILED:", error)

finally:
    if connection and connection.is_connected():
        connection.close()
        print("\nMySQL connection closed.")
