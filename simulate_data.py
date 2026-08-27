import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_logistics_data(num_records=1500, seed=42):
    np.random.seed(seed)
    
    shipment_ids = [f"SHP-{10000 + i}" for i in range(num_records)]
    
    # Date generation across 2025
    start_date = datetime(2025, 1, 1)
    dates = [start_date + timedelta(days=int(np.random.uniform(0, 360)), 
                                   hours=int(np.random.uniform(0, 23))) 
             for _ in range(num_records)]
    dates.sort()
    
    warehouses = ["North Hub (Chicago)", "East Hub (NJ)", "South Hub (Atlanta)", "West Hub (LA)", "Central Hub (Dallas)"]
    destination_regions = ["Urban Northeast", "Suburban Midwest", "Rural Northwest", "Metro Southeast", "Southwest Region"]
    transport_modes = ["Road Freight", "Air Freight", "Rail Logistics", "Maritime Shipping"]
    carriers = ["SwiftLogistics", "Apex Express", "TransGlobal Cargo", "EcoCarrier Line", "RapidTransport"]
    
    data = []
    
    for i in range(num_records):
        shp_id = shipment_ids[i]
        order_dt = dates[i]
        wh = np.random.choice(warehouses, p=[0.25, 0.20, 0.20, 0.20, 0.15])
        region = np.random.choice(destination_regions)
        mode = np.random.choice(transport_modes, p=[0.50, 0.15, 0.25, 0.10])
        carrier = np.random.choice(carriers)
        
        # Distance (km) depends on mode
        if mode == "Air Freight":
            dist = np.random.uniform(800, 3500)
            promised_days = np.random.choice([1, 2], p=[0.7, 0.3])
            emissions_factor = 0.60 # kg CO2 per ton-km
            cost_per_km_base = 2.20
        elif mode == "Road Freight":
            dist = np.random.uniform(100, 1800)
            promised_days = max(1, int(dist / 400) + 1)
            emissions_factor = 0.15
            cost_per_km_base = 1.10
        elif mode == "Rail Logistics":
            dist = np.random.uniform(400, 2800)
            promised_days = max(2, int(dist / 350) + 2)
            emissions_factor = 0.04
            cost_per_km_base = 0.65
        else: # Maritime Shipping
            dist = np.random.uniform(1000, 4500)
            promised_days = max(5, int(dist / 300) + 4)
            emissions_factor = 0.02
            cost_per_km_base = 0.40
            
        weight_kg = np.random.uniform(20, 4800)
        volume_m3 = weight_kg / np.random.uniform(180, 350) # density variance
        
        # Fuel and total transportation cost calculation
        fuel_price_idx = 1.0 + (order_dt.month - 1) * 0.015 + np.random.normal(0, 0.05) # seasonal fluctuation
        fuel_cost = dist * (weight_kg / 1000.0) * emissions_factor * 0.85 * fuel_price_idx
        fuel_cost = max(25.0, fuel_cost)
        
        base_cost = dist * cost_per_km_base + (weight_kg * 0.12) + np.random.normal(50, 15)
        total_cost = base_cost + fuel_cost
        
        # Delay simulation based on carrier and mode performance
        carrier_reliability = {
            "SwiftLogistics": 0.88,
            "Apex Express": 0.92,
            "TransGlobal Cargo": 0.80,
            "EcoCarrier Line": 0.85,
            "RapidTransport": 0.78
        }
        
        rel_score = carrier_reliability[carrier]
        
        # Chance of delay
        if np.random.rand() > rel_score:
            # Delayed shipment
            delay_days = int(np.random.exponential(scale=2.2)) + 1
            delay_reasons = [
                "Traffic Congestion", 
                "Warehouse Processing Delay", 
                "Weather Interruption", 
                "Mechanical Breakdown", 
                "Customs/Doc Clearance"
            ]
            
            # Mode specific probabilities for delay reason
            if mode == "Air Freight":
                reason_prob = [0.05, 0.35, 0.40, 0.05, 0.15]
            elif mode == "Road Freight":
                reason_prob = [0.45, 0.25, 0.15, 0.10, 0.05]
            elif mode == "Rail Logistics":
                reason_prob = [0.05, 0.45, 0.20, 0.20, 0.10]
            else:
                reason_prob = [0.10, 0.30, 0.35, 0.05, 0.20]
                
            reason = np.random.choice(delay_reasons, p=reason_prob)
        else:
            delay_days = 0
            reason = "None"
            
        actual_days = int(promised_days + delay_days)
        delivery_dt = order_dt + timedelta(days=actual_days)
        
        if delay_days == 0:
            status = "On-Time"
        elif delay_days <= 2:
            status = "Minor Delay"
        else:
            status = "Critical Delay"
            
        # Carbon emissions (kg CO2)
        carbon_emissions = (weight_kg / 1000.0) * dist * emissions_factor
        
        # Customer satisfaction rating (1.0 to 5.0)
        base_rating = 4.8 - (delay_days * 0.75) + np.random.normal(0, 0.25)
        customer_rating = round(float(np.clip(base_rating, 1.0, 5.0)), 1)
        
        data.append({
            "Shipment_ID": shp_id,
            "Order_Date": order_dt.strftime("%Y-%m-%d"),
            "Delivery_Date": delivery_dt.strftime("%Y-%m-%d"),
            "Origin_Warehouse": wh,
            "Destination_Region": region,
            "Transport_Mode": mode,
            "Carrier_Name": carrier,
            "Distance_km": round(dist, 1),
            "Shipment_Weight_kg": round(weight_kg, 1),
            "Shipment_Volume_m3": round(volume_m3, 2),
            "Promised_Delivery_Days": promised_days,
            "Actual_Delivery_Days": actual_days,
            "Delay_Days": delay_days,
            "Delivery_Status": status,
            "Delay_Reason": reason,
            "Transportation_Cost_USD": round(total_cost, 2),
            "Fuel_Cost_USD": round(fuel_cost, 2),
            "Cost_Per_Km": round(total_cost / dist, 3),
            "Carbon_Emissions_kgCO2": round(carbon_emissions, 1),
            "Customer_Rating": customer_rating
        })
        
    df = pd.DataFrame(data)
    return df

if __name__ == "__main__":
    print("Generating simulated logistics dataset...")
    df = generate_logistics_data(num_records=1500)
    output_path = "logistics_dataset.csv"
    df.to_csv(output_path, index=False)
    print(f"Dataset successfully generated and saved to {output_path}. Shape: {df.shape}")
