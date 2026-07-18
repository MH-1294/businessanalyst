# Odoo CRM Data Migration Mapping

**Role:** Business Solutions Analyst
**Domain:** CRM Implementation & Data Management

## Project Overview
A critical phase of any CRM implementation is data migration. Legacy systems often contain "dirty" data—inconsistent formatting, combined fields, and missing required attributes. 

This project demonstrates my ability to handle raw, messy data extracts and transform them into a clean, mapped schema specifically required by **Odoo CRM** (Smart Edu module).

## The Business Problem
When migrating student records from a legacy spreadsheet to Odoo CRM, direct imports often fail due to:
* **Combined Names:** Legacy systems often have one "Full Name" field, while Odoo requires separate processing or strict formatting.
* **Inconsistent Contact Info:** Phone numbers lack country codes, contain text (e.g., "N/A"), or have inconsistent lengths.
* **Missing Data:** Odoo requires an email address for contact creation, but legacy data often has blanks.
* **Schema Mismatch:** Legacy headers (e.g., `Course_Program`) do not match Odoo's internal database fields (e.g., `x_department_id`).

## The Solution (ETL Script)
I developed a Python script (`migration_script.py`) to automate the cleansing and mapping process. 

### Key Transformations Performed:
1.  **Name Parsing:** Splits `Full_Name_Legacy` and standardizes capitalization (Title Case).
2.  **Regex Phone Formatting:** Uses Regular Expressions to strip non-numeric characters and prepend the correct international dial code (`+880` for Bangladesh) to ensure SMS integration compatibility in Odoo.
3.  **Data Imputation:** Injects placeholder emails for missing records to prevent Odoo import errors.
4.  **Field Mapping:** Maps generic legacy headers to exact Odoo external IDs and custom fields (e.g., `x_department_id`).

## Files in this Project
*   `legacy_student_data.csv`: The raw, simulated "messy" data extract.
*   `migration_script.py`: The Python ETL script that cleans and maps the data.
*   `odoo_import_template.csv`: The final, clean CSV file formatted perfectly for Odoo's bulk import tool.
