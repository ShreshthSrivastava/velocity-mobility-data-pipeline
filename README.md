# Velocity Micro-Mobility: End-to-End Data Engineering & Analytics Pipeline

## 📌 Project Overview
Velocity is a fictional micro-mobility company operating a fleet of electric scooters. This project is an end-to-end data engineering and business intelligence pipeline designed to solve real-world operational challenges. The goal was to extract raw database logs, clean and engineer the data, and build an executive dashboard to identify revenue hotspots and isolate hardware maintenance costs.

## 🛠️ Tech Stack & Environment
* **Database Management:** MySQL (Queried via JetBrains DataGrip)
* **ETL & Data Processing:** Python, Pandas, Numpy (Developed in JetBrains PyCharm / Jupyter)
* **Business Intelligence (BI):** SAS Viya Visual Analytics

## 🏢 Business Problems Solved
The executive team (COO) required data-driven answers to two critical questions:
1. **Geospatial Revenue:** Where are the most profitable ride hotspots occurring geographically?
2. **Fleet Health:** Between our two primary scooter models (Cruiser Pro vs. Velocita V1), which is bleeding more money in repair costs?

## 📊 Executive Dashboards

### 1. Revenue & Ride Dynamics
This dashboard maps the exact coordinates of ride origins. By utilizing a Bubble Plot sized by `ride_cost`, it instantly highlights the highest-revenue geographic clusters (Downtown vs. University Campus).
> `![Revenue & Ride Dynamics Dashboard](dashboard_visuals/revenue_dashboard.png)`

### 2. Fleet Health & Maintenance
This dashboard isolates maintenance expenditures. A comparative bar chart directly answers the COO's hardware question by visualizing the total repair cost split by vehicle model.
> `![Fleet Health & Maintenance Dashboard](dashboard_visuals/maintenance_dashboard.png)`

## 📁 Repository Structure
* `/sql_queries` - Contains the raw SQL scripts used in DataGrip to extract fleet data from the MySQL database.
* `/python_etl` - Contains the Python scripts and Jupyter Notebooks used to clean the raw data, handle nulls, and calculate geographic distances (Haversine formula).
* `/dashboard_visuals` - High-resolution exports of the final SAS Viya dashboards.

## 🚀 Key Skills Demonstrated
* **Data Engineering:** Extracting raw data, handling missing values, and engineering new features (e.g., `distance_km`, `revenue_per_km`).
* **Geospatial Analysis:** Mapping longitude and latitude coordinates into actionable business insights.
* **Dashboard Design:** Applying BI best practices (KPI rows, removing chart clutter, purposeful color gradients) to build executive-ready reports in SAS Viya.

---
*Created by Shreshth Srivastava - www.linkedin.com/in/shreshth-srivastava-620328381*