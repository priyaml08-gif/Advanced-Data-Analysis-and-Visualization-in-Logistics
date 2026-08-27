import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os
from scipy import stats

def run_eda_and_visualizations():
    # Create directory for chart output
    os.makedirs("images", exist_ok=True)
    
    # Load dataset
    df = pd.read_csv("logistics_dataset.csv")
    print(f"Loaded dataset with {len(df)} records and {len(df.columns)} columns.")
    
    # Set plotting aesthetic defaults
    plt.rcParams['font.sans-serif'] = 'Segoe UI'
    plt.rcParams['font.family'] = 'sans-serif'
    sns.set_theme(style="whitegrid")
    
    # Custom Palette
    NAVY = "#1B365D"
    BLUE = "#2C5E8A"
    TEAL = "#008080"
    ORANGE = "#E65100"
    RED = "#C62828"
    GRAY = "#616161"
    
    # ==========================================
    # 1. CALCULATE DESCRIPTIVE STATISTICS
    # ==========================================
    num_cols = ["Distance_km", "Shipment_Weight_kg", "Shipment_Volume_m3", 
                "Promised_Delivery_Days", "Actual_Delivery_Days", "Delay_Days", 
                "Transportation_Cost_USD", "Fuel_Cost_USD", "Cost_Per_Km", 
                "Carbon_Emissions_kgCO2", "Customer_Rating"]
    
    stats_dict = []
    for col in num_cols:
        series = df[col]
        q25, q75 = series.quantile(0.25), series.quantile(0.75)
        stats_dict.append({
            "Variable": col,
            "Mean": round(series.mean(), 2),
            "Median": round(series.median(), 2),
            "Std Dev": round(series.std(), 2),
            "Variance": round(series.var(), 2),
            "IQR": round(q75 - q25, 2),
            "Min": round(series.min(), 2),
            "Max": round(series.max(), 2),
            "Skewness": round(series.skew(), 2),
            "Kurtosis": round(series.kurtosis(), 2)
        })
    stats_df = pd.DataFrame(stats_dict)
    stats_df.to_csv("eda_summary_statistics.csv", index=False)
    print("Exported eda_summary_statistics.csv")
    
    # Carrier Summary Table
    carrier_summary = df.groupby("Carrier_Name").agg(
        Total_Shipments=("Shipment_ID", "count"),
        On_Time_Rate=("Delivery_Status", lambda x: round((x == "On-Time").mean() * 100, 1)),
        Avg_Delay_Days=("Delay_Days", "mean"),
        Avg_Cost=("Transportation_Cost_USD", "mean"),
        Avg_Customer_Rating=("Customer_Rating", "mean")
    ).reset_index()
    carrier_summary.to_csv("carrier_summary.csv", index=False)
    
    # Transport Mode Summary Table
    mode_summary = df.groupby("Transport_Mode").agg(
        Total_Shipments=("Shipment_ID", "count"),
        Avg_Distance=("Distance_km", "mean"),
        Avg_Lead_Time=("Actual_Delivery_Days", "mean"),
        Avg_Cost_Per_Km=("Cost_Per_Km", "mean"),
        Avg_Carbon=("Carbon_Emissions_kgCO2", "mean"),
        On_Time_Rate=("Delivery_Status", lambda x: round((x == "On-Time").mean() * 100, 1))
    ).reset_index()
    mode_summary.to_csv("mode_summary.csv", index=False)

    # ==========================================
    # 2. GENERATE HIGH-RES CHARTS
    # ==========================================
    
    # ------------------------------------------
    # CHART 1: Lead Time & Delay Distribution
    # ------------------------------------------
    fig, ax = plt.subplots(1, 2, figsize=(14, 5), dpi=300)
    
    sns.histplot(df["Actual_Delivery_Days"], kde=True, ax=ax[0], color=BLUE, bins=15, line_kws={'linewidth': 2})
    ax[0].set_title("Distribution of Actual Delivery Lead Times", fontsize=13, fontweight='bold', pad=12)
    ax[0].set_xlabel("Actual Delivery Days", fontsize=11)
    ax[0].set_ylabel("Shipment Volume / Frequency", fontsize=11)
    ax[0].axvline(df["Actual_Delivery_Days"].mean(), color=RED, linestyle='--', label=f"Mean: {df['Actual_Delivery_Days'].mean():.2f} days")
    ax[0].axvline(df["Actual_Delivery_Days"].median(), color=TEAL, linestyle='-', label=f"Median: {df['Actual_Delivery_Days'].median():.2f} days")
    ax[0].legend()
    
    sns.histplot(df["Delay_Days"], kde=True, ax=ax[1], color=ORANGE, bins=12, line_kws={'linewidth': 2})
    ax[1].set_title("Distribution of Delivery Delays (Days)", fontsize=13, fontweight='bold', pad=12)
    ax[1].set_xlabel("Delay Days", fontsize=11)
    ax[1].set_ylabel("Frequency", fontsize=11)
    ax[1].axvline(df["Delay_Days"].mean(), color=RED, linestyle='--', label=f"Mean Delay: {df['Delay_Days'].mean():.2f} days")
    ax[1].legend()
    
    plt.tight_layout()
    plt.savefig("images/chart1_lead_time_delay_dist.png", bbox_inches='tight')
    plt.close()
    print("Saved chart1_lead_time_delay_dist.png")

    # ------------------------------------------
    # CHART 2: Transportation Cost Drivers
    # ------------------------------------------
    plt.figure(figsize=(10, 6), dpi=300)
    sns.scatterplot(
        data=df, 
        x="Shipment_Weight_kg", 
        y="Transportation_Cost_USD", 
        hue="Transport_Mode", 
        style="Transport_Mode",
        palette=[BLUE, ORANGE, TEAL, NAVY], 
        alpha=0.7, 
        s=60
    )
    sns.regplot(
        data=df, 
        x="Shipment_Weight_kg", 
        y="Transportation_Cost_USD", 
        scatter=False, 
        color=GRAY, 
        line_kws={"linestyle":"--", "linewidth":1.5, "label":"Global Trendline"}
    )
    plt.title("Transportation Cost ($) vs. Shipment Weight (kg) by Transport Mode", fontsize=14, fontweight='bold', pad=15)
    plt.xlabel("Shipment Weight (kg)", fontsize=12)
    plt.ylabel("Transportation Cost (USD $)", fontsize=12)
    plt.legend(title="Transport Mode", bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.tight_layout()
    plt.savefig("images/chart2_cost_vs_weight_distance.png", bbox_inches='tight')
    plt.close()
    print("Saved chart2_cost_vs_weight_distance.png")

    # ------------------------------------------
    # CHART 3: Carrier On-Time Performance Benchmark
    # ------------------------------------------
    carrier_perf = df.groupby("Carrier_Name").agg(
        On_Time_Pct=("Delivery_Status", lambda x: (x == "On-Time").mean() * 100),
        Avg_Delay=("Delay_Days", "mean")
    ).sort_values(by="On_Time_Pct", ascending=True)

    fig, ax1 = plt.subplots(figsize=(10, 5), dpi=300)
    
    bars = ax1.barh(carrier_perf.index, carrier_perf["On_Time_Pct"], color=BLUE, height=0.55, label="On-Time Delivery %")
    ax1.set_xlabel("On-Time Delivery Rate (%)", fontsize=12, color=BLUE, fontweight='bold')
    ax1.set_xlim(0, 100)
    ax1.set_title("Carrier Reliability Benchmarking: On-Time % and Average Delay", fontsize=14, fontweight='bold', pad=15)
    
    # Add values on bars
    for bar in bars:
        w = bar.get_width()
        ax1.text(w + 1.5, bar.get_y() + bar.get_height()/2, f"{w:.1f}%", ha='left', va='center', fontweight='bold', color=BLUE)

    ax2 = ax1.twiny()
    ax2.plot(carrier_perf["Avg_Delay"], carrier_perf.index, color=RED, marker='o', linewidth=2.5, markersize=8, label="Avg Delay (Days)")
    ax2.set_xlabel("Average Delay Days", fontsize=12, color=RED, fontweight='bold')
    ax2.grid(False)
    
    # Combined Legend
    lines1, labels1 = ax1.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax1.legend(lines1 + lines2, labels1 + labels2, loc="lower right")

    plt.tight_layout()
    plt.savefig("images/chart3_carrier_performance.png", bbox_inches='tight')
    plt.close()
    print("Saved chart3_carrier_performance.png")

    # ------------------------------------------
    # CHART 4: Correlation Matrix Heatmap
    # ------------------------------------------
    plt.figure(figsize=(10, 8), dpi=300)
    corr_vars = ["Distance_km", "Shipment_Weight_kg", "Shipment_Volume_m3", 
                 "Actual_Delivery_Days", "Delay_Days", "Transportation_Cost_USD", 
                 "Fuel_Cost_USD", "Carbon_Emissions_kgCO2", "Customer_Rating"]
    corr_matrix = df[corr_vars].corr()
    
    mask = np.triu(np.ones_like(corr_matrix, dtype=bool))
    sns.heatmap(
        corr_matrix, 
        mask=mask, 
        annot=True, 
        fmt=".2f", 
        cmap="coolwarm", 
        vmax=1.0, 
        vmin=-1.0, 
        linewidths=1, 
        cbar_kws={"shrink": 0.8}
    )
    plt.title("Multivariate Pearson Correlation Matrix of Logistics Variables", fontsize=14, fontweight='bold', pad=15)
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.savefig("images/chart4_correlation_matrix.png", bbox_inches='tight')
    plt.close()
    print("Saved chart4_correlation_matrix.png")

    # ------------------------------------------
    # CHART 5: Root Cause Breakdown of Delays
    # ------------------------------------------
    delayed_df = df[df["Delay_Days"] > 0]
    delay_pivot = pd.crosstab(delayed_df["Origin_Warehouse"], delayed_df["Delay_Reason"], normalize='index') * 100
    
    fig, ax = plt.subplots(figsize=(11, 6), dpi=300)
    delay_pivot.plot(kind='bar', stacked=True, ax=ax, colormap='viridis', edgecolor='white')
    plt.title("Root Cause Distribution of Shipping Delays by Origin Warehouse Hub", fontsize=14, fontweight='bold', pad=15)
    plt.xlabel("Origin Warehouse Hub", fontsize=12)
    plt.ylabel("Proportion of Delayed Shipments (%)", fontsize=12)
    plt.xticks(rotation=15, ha='right')
    plt.legend(title="Primary Delay Cause", bbox_to_anchor=(1.05, 1), loc='upper left')
    
    for c in ax.containers:
        # Add labels inside bars if large enough
        labels = [f"{v.get_height():.1f}%" if v.get_height() > 8 else "" for v in c]
        ax.bar_label(c, labels=labels, label_type='center', color='white', fontsize=8, fontweight='bold')
        
    plt.tight_layout()
    plt.savefig("images/chart5_delay_reasons_by_hub.png", bbox_inches='tight')
    plt.close()
    print("Saved chart5_delay_reasons_by_hub.png")

    # ------------------------------------------
    # CHART 6: Customer Satisfaction vs Delays
    # ------------------------------------------
    plt.figure(figsize=(10, 6), dpi=300)
    sns.boxplot(
        data=df, 
        x="Delivery_Status", 
        y="Customer_Rating", 
        hue="Transport_Mode", 
        palette=[BLUE, ORANGE, TEAL, NAVY]
    )
    plt.title("Customer Satisfaction Ratings (1-5) by Delivery Status and Transport Mode", fontsize=14, fontweight='bold', pad=15)
    plt.xlabel("Delivery Performance Status", fontsize=12)
    plt.ylabel("Customer Satisfaction Rating", fontsize=12)
    plt.legend(title="Transport Mode", bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.tight_layout()
    plt.savefig("images/chart6_customer_satisfaction.png", bbox_inches='tight')
    plt.close()
    print("Saved chart6_customer_satisfaction.png")

    # ------------------------------------------
    # CHART 7: Cost Efficiency vs Carbon Footprint
    # ------------------------------------------
    mode_metrics = df.groupby("Transport_Mode").agg(
        Cost_Per_Km=("Cost_Per_Km", "mean"),
        Carbon_Per_Shipment=("Carbon_Emissions_kgCO2", "mean")
    ).reset_index()
    
    fig, ax1 = plt.subplots(figsize=(10, 5), dpi=300)
    
    x = np.arange(len(mode_metrics["Transport_Mode"]))
    width = 0.35
    
    rects1 = ax1.bar(x - width/2, mode_metrics["Cost_Per_Km"], width, label="Avg Cost per km ($)", color=BLUE)
    ax1.set_ylabel("Freight Cost per Kilometer ($/km)", color=BLUE, fontsize=12, fontweight='bold')
    ax1.tick_params(axis='y', labelcolor=BLUE)
    ax1.set_xticks(x)
    ax1.set_xticklabels(mode_metrics["Transport_Mode"], fontsize=11)
    
    for rect in rects1:
        h = rect.get_height()
        ax1.text(rect.get_x() + rect.get_width()/2., h + 0.05, f"${h:.2f}", ha='center', va='bottom', color=BLUE, fontweight='bold')

    ax2 = ax1.twinx()
    rects2 = ax2.bar(x + width/2, mode_metrics["Carbon_Per_Shipment"], width, label="Avg Carbon (kg CO2)", color=ORANGE)
    ax2.set_ylabel("Avg Carbon Footprint per Shipment (kg CO2)", color=ORANGE, fontsize=12, fontweight='bold')
    ax2.tick_params(axis='y', labelcolor=ORANGE)
    ax2.grid(False)
    
    for rect in rects2:
        h = rect.get_height()
        ax2.text(rect.get_x() + rect.get_width()/2., h + 5, f"{h:.1f}", ha='center', va='bottom', color=ORANGE, fontweight='bold')

    plt.title("Transportation Cost Efficiency ($/km) vs. Environmental Carbon Footprint", fontsize=14, fontweight='bold', pad=15)
    fig.tight_layout()
    plt.savefig("images/chart7_cost_efficiency_carbon.png", bbox_inches='tight')
    plt.close()
    print("Saved chart7_cost_efficiency_carbon.png")

if __name__ == "__main__":
    run_eda_and_visualizations()
