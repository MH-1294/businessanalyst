"""
Business Solutions Analyst Capstone Project
Step 2: Data Quality & ETL Pipeline
=========================================================
Author: [Your Name]
Date: July 2026

Description:
This script simulates an ETL (Extract, Transform, Load) pipeline.
It generates raw, "messy" data to simulate exports from disparate systems,
cleanses and validates the data using Python, and loads it into a 
normalized SQLite relational database for advanced SQL reporting.

Requirements:
- Python 3.x (Uses standard libraries only, no external dependencies required)
"""

import csv
import sqlite3
import random
import re
from datetime import datetime, timedelta
import os

# --- 1. EXTRACT: Generate Raw "Messy" Data ---
# In a real environment, this data would come from Odoo CRM, Banner, or Raiser's Edge.
def generate_messy_extracts():
    print("Extracting raw data from simulated systems...")
    num_alumni = 500
    
    alumni_data = []
    donations_data = []
    
    first_names = ["James", "Mary", "John", "Patricia", "Robert", "Jennifer", "Michael", "Linda", "William", "Elizabeth"]
    last_names = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis", "Rodriguez", "Martinez"]
    faculties = ["Business", "Engineering", "Arts", "Science", "Education", "Kinesiology", "Nursing", "  art S ", "sci"] # Intentionally messy categories
    
    for i in range(1, num_alumni + 1):
        # Generate messy alumni records
        alumni_id = f" ALUM-{i} " # Messy ID
        grad_year = str(random.randint(1980, 2026)) if random.random() > 0.05 else "" # 5% missing grad years
        first = random.choice(first_names)
        last = random.choice(last_names)
        email = f"{first}.{last}@EXAMPLE.com " # Messy email
        faculty = random.choice(faculties)
        score = random.randint(-10, 150) # Invalid scores (should be 0-100)
        
        alumni_data.append([alumni_id, first, last, grad_year, faculty, email, score])
        
        # Generate messy donation records
        if random.random() < 0.40:
            for d in range(random.randint(1, 10)):
                don_id = f"D{len(donations_data) + 1000}"
                date_str = (datetime(2020, 1, 1) + timedelta(days=random.randint(0, 2000))).strftime("%m/%d/%Y") # US format date
                amt = f"${random.uniform(10, 5000):.2f}" # String amount with $ sign
                camp = random.choice(["Annual Fund", "capital_campaign_2024", " ATHLETICS "])
                
                donations_data.append([don_id, alumni_id, date_str, amt, camp])

    # Save raw extracts
    with open('raw_alumni_extract.csv', 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["ID", "FName", "LName", "GradYear", "Department", "EmailAddr", "EngageScore"])
        writer.writerows(alumni_data)
        
    with open('raw_donations_extract.csv', 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["TxID", "DonorID", "Date", "GiftAmount", "CampaignCode"])
        writer.writerows(donations_data)
    
    print("Raw data extracts created.\n")


# --- 2. TRANSFORM: Cleanse and Validate Data ---
def transform_data():
    print("Transforming and cleansing data...")
    clean_alumni = []
    clean_donations = []
    
    # 2.1 Transform Alumni Data
    with open('raw_alumni_extract.csv', 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            # Clean ID (strip whitespace)
            a_id = row["ID"].strip()
            
            # Clean Email (lowercase, strip whitespace)
            email = row["EmailAddr"].strip().lower()
            
            # Standardize Faculty mapping
            faculty_raw = row["Department"].strip().lower()
            faculty_map = {
                "business": "Business", "engineering": "Engineering", "arts": "Arts", 
                "art s": "Arts", "science": "Science", "sci": "Science", 
                "education": "Education", "kinesiology": "Kinesiology", "nursing": "Nursing"
            }
            faculty = faculty_map.get(faculty_raw, "Unknown")
            
            # Validate Graduation Year (Handle missing)
            grad_year = row["GradYear"].strip()
            if not grad_year.isdigit():
                grad_year = None # Will insert as NULL
            else:
                grad_year = int(grad_year)
                
            # Validate Engagement Score (Clamp between 0 and 100)
            score = int(row["EngageScore"])
            score = max(0, min(100, score))
            
            clean_alumni.append((a_id, row["FName"], row["LName"], grad_year, faculty, email, score))
            
    # 2.2 Transform Donations Data
    with open('raw_donations_extract.csv', 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            d_id = row["TxID"].strip()
            a_id = row["DonorID"].strip() # Ensure foreign key matches cleaned alumni ID
            
            # Convert date from MM/DD/YYYY to standard YYYY-MM-DD for SQL
            date_raw = row["Date"].strip()
            try:
                date_obj = datetime.strptime(date_raw, "%m/%d/%Y")
                date_clean = date_obj.strftime("%Y-%m-%d")
            except ValueError:
                continue # Skip invalid dates
                
            # Clean amount (remove $ and commas, convert to float)
            amt_raw = row["GiftAmount"].replace('$', '').replace(',', '').strip()
            amount = float(amt_raw)
            
            # Standardize campaign codes
            camp_raw = row["CampaignCode"].strip().lower()
            if "capital" in camp_raw: campaign = "Capital Campaign"
            elif "athletic" in camp_raw: campaign = "Athletics"
            else: campaign = "Annual Fund"
            
            clean_donations.append((d_id, a_id, date_clean, amount, campaign))
            
    print(f"Cleansed {len(clean_alumni)} alumni records and {len(clean_donations)} donation records.\n")
    return clean_alumni, clean_donations


# --- 3. LOAD: Insert into SQLite Relational Database ---
def load_data(alumni, donations):
    print("Loading data into SQLite Database...")
    db_path = 'advancement_analytics.db'
    
    # Remove old DB if exists
    if os.path.exists(db_path):
        os.remove(db_path)
        
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Create Schema
    cursor.execute('''
    CREATE TABLE Dim_Alumni (
        Alumni_ID TEXT PRIMARY KEY,
        First_Name TEXT NOT NULL,
        Last_Name TEXT NOT NULL,
        Graduation_Year INTEGER,
        Faculty TEXT,
        Email TEXT,
        Engagement_Score INTEGER
    )
    ''')
    
    cursor.execute('''
    CREATE TABLE Fact_Donations (
        Donation_ID TEXT PRIMARY KEY,
        Alumni_ID TEXT,
        Donation_Date DATE,
        Amount DECIMAL(10,2),
        Campaign TEXT,
        FOREIGN KEY (Alumni_ID) REFERENCES Dim_Alumni (Alumni_ID)
    )
    ''')
    
    # Insert Data
    cursor.executemany('''
    INSERT INTO Dim_Alumni (Alumni_ID, First_Name, Last_Name, Graduation_Year, Faculty, Email, Engagement_Score)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', alumni)
    
    cursor.executemany('''
    INSERT INTO Fact_Donations (Donation_ID, Alumni_ID, Donation_Date, Amount, Campaign)
    VALUES (?, ?, ?, ?, ?)
    ''', donations)
    
    conn.commit()
    conn.close()
    print("ETL Pipeline completed successfully! Database ready for SQL reporting.")


if __name__ == "__main__":
    generate_messy_extracts()
    clean_alumni, clean_donations = transform_data()
    load_data(clean_alumni, clean_donations)
