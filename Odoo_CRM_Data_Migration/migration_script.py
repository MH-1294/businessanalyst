"""
Odoo CRM Data Migration Script
=========================================================
Author: [Your Name]
Date: July 2026

Description:
This script simulates the process of migrating legacy student data 
into Odoo CRM (Smart Edu module). 

Part 1 generates a "messy" legacy CSV file with common data entry errors
(combined names, inconsistent capitalization, malformed phone numbers, missing emails).

Part 2 reads the messy data, cleanses it, splits the names, formats the 
contact information, and maps the columns to the exact headers required 
for a smooth bulk import into Odoo CRM.
"""

import csv
import random
import re

# --- Part 1: Generate "Messy" Legacy Data ---
def generate_messy_legacy_data(filename="legacy_student_data.csv"):
    print(f"Generating legacy dataset: {filename}...")
    
    first_names = ["James", "mary", " JOHN ", "Patricia", "robert", "Jennifer", "Michael", "linda", "William", "Elizabeth"]
    last_names = ["Smith", "johnson", " Williams", "Brown", "Jones", "garcia", "Miller", "Davis", "Rodriguez", "Martinez"]
    departments = ["BBA", "BSc CSE", "English", "LLB", "Pharmacy"]
    
    messy_data = []
    
    for i in range(1, 101):
        # Messy Name (First and Last combined, bad capitalization, extra spaces)
        full_name = f"{random.choice(first_names)} {random.choice(last_names)}"
        
        # Messy Phone (Mixed formats)
        phone_formats = [
            f"017{random.randint(10000000, 99999999)}", 
            f"+880 18{random.randint(10000000, 99999999)}",
            f"19{random.randint(10000000, 99999999)}",
            "N/A", 
            ""
        ]
        phone = random.choice(phone_formats)
        
        # Messy Email (Missing or invalid)
        email = f"student{i}@example.com" if random.random() > 0.1 else ""
        
        # Messy Department
        dept = random.choice(departments)
        if random.random() > 0.8:
            dept = dept.lower() # Inconsistent capitalization
            
        student_id = f"STU-{2026000 + i}"
        
        messy_data.append([student_id, full_name, phone, email, dept])
        
    with open(filename, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["Student_ID", "Full_Name_Legacy", "Contact_Number", "Email_Address", "Course_Program"])
        writer.writerows(messy_data)
        
    print("Legacy data generated.\n")

# --- Part 2: Cleanse and Map to Odoo CRM Format ---
def run_migration_mapping(input_file="legacy_student_data.csv", output_file="odoo_import_template.csv"):
    print("Starting ETL Migration Mapping for Odoo CRM...")
    
    odoo_mapped_data = []
    
    with open(input_file, 'r') as f:
        reader = csv.DictReader(f)
        
        for row in reader:
            # 1. Cleanse Name: Split into First and Last, fix capitalization
            raw_name = row["Full_Name_Legacy"].strip()
            name_parts = raw_name.split()
            first_name = name_parts[0].capitalize() if len(name_parts) > 0 else ""
            last_name = " ".join(name_parts[1:]).title() if len(name_parts) > 1 else ""
            
            # 2. Cleanse Phone: Strip non-numeric, format to standard international (+880 for BD)
            raw_phone = row["Contact_Number"]
            digits_only = re.sub(r'\D', '', raw_phone)
            clean_phone = ""
            if len(digits_only) == 11 and digits_only.startswith("01"): # e.g. 017...
                clean_phone = f"+88{digits_only}"
            elif len(digits_only) == 13 and digits_only.startswith("8801"): # e.g. 88017...
                clean_phone = f"+{digits_only}"
            elif len(digits_only) == 10 and digits_only.startswith("1"): # Missing leading 0
                clean_phone = f"+880{digits_only}"
                
            # 3. Cleanse Email: Lowercase, handle missing
            clean_email = row["Email_Address"].strip().lower()
            if not clean_email:
                clean_email = "missing_email@placeholder.com" # Required field in CRM
                
            # 4. Standardize Department
            clean_dept = row["Course_Program"].strip().upper()
            if clean_dept == "BSC CSE": clean_dept = "BSc CSE" # Fix specific casing
            
            # 5. Map to Odoo Headers
            odoo_row = {
                "id": row["Student_ID"], # External ID for Odoo mapping
                "name": f"{first_name} {last_name}".strip(),
                "phone": clean_phone,
                "email": clean_email,
                "x_department_id": clean_dept, # Custom Odoo field notation
                "is_student": "True" # Boolean flag for Odoo Contact Type
            }
            odoo_mapped_data.append(odoo_row)
            
    # Write to Odoo Import Template
    with open(output_file, 'w', newline='') as f:
        # Exact headers required by Odoo import tool
        fieldnames = ["id", "name", "phone", "email", "x_department_id", "is_student"]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        
        writer.writeheader()
        for row in odoo_mapped_data:
            writer.writerow(row)
            
    print(f"Migration mapping complete. {len(odoo_mapped_data)} records cleansed and saved to {output_file}.")

if __name__ == "__main__":
    generate_messy_legacy_data()
    run_migration_mapping()
