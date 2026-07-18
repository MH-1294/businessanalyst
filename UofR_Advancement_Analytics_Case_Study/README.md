# UofR Advancement Analytics Case Study

**Role:** Business Solutions Analyst
**Domain:** Higher Education Advancement & Fundraising

## Project Overview
This project is an end-to-end analytics case study demonstrating the full software development lifecycle for a data initiative. It was built to showcase the ability to gather business requirements, manage data pipelines, execute advanced SQL segmentation, and deliver actionable insights via an interactive dashboard.

To comply with data privacy regulations (e.g., GDPR, PIPEDA, FERPA), all data used in this project is **synthetic**. It was programmatically generated to simulate a real-world University CRM environment (like Odoo CRM or Raiser's Edge).

## Project Components

This repository contains the following components, mapped to a typical Business Solutions Analyst workflow:

1. **[01_Business_Requirements_Document.md](01_Business_Requirements_Document.md)**
   * Outlines the business problem (declining donor retention), stakeholders, and technical requirements.
2. **[02_Data_Quality_ETL_Pipeline.py](02_Data_Quality_ETL_Pipeline.py)**
   * A Python script using standard libraries to simulate raw data extraction, perform data cleansing/validation, and load the data into a normalized SQLite relational database.
3. **[03_SQL_Database_and_Reporting.sql](03_SQL_Database_and_Reporting.sql)**
   * A comprehensive suite of 20+ analytical queries demonstrating advanced SQL competency (CTEs, Window Functions, cohort analysis, and RFM segmentation).
4. **[04_Business_Recommendations.md](04_Business_Recommendations.md)**
   * An executive summary translating the SQL insights into actionable marketing and operational strategies (e.g., LYBUNT reactivation campaigns).
5. **[05_Executive_Dashboard/](05_Executive_Dashboard/)**
   * A static, interactive frontend dashboard built with HTML5, CSS3, JavaScript (PapaParse), and Chart.js to visualize KPIs for leadership.

## Live Dashboard
You can view and interact with the live Executive Dashboard here:
👉 **[View Live Dashboard](https://mh-1294.github.io/businessanalyst/UofR_Advancement_Analytics_Case_Study/05_Executive_Dashboard/index.html)**

*(Note: The datasets `alumni.csv` and `donations.csv` are accessible and downloadable directly from the "Reports & Data" tab within the live dashboard).*
