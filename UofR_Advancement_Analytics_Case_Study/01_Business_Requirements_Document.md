# Business Requirements Document (BRD)

**Project Name:** Alumni Engagement & Donor Retention Analytics Initiative
**Prepared By:** [Your Name], Business Solutions Analyst
**Date:** July 18, 2026
**Target Audience:** University Advancement Leadership Team

---

## 1. Executive Summary
The University Advancement office relies heavily on alumni engagement to fund critical initiatives, including scholarships, research, and campus infrastructure. However, recent preliminary reporting indicates a decline in donor retention rates, specifically a rise in "SYBUNT" (Some Year But Unfortunately Not This) donors. 

The purpose of this project is to develop a robust, automated analytics pipeline that extracts raw data from our CRM environment (simulated here via CSV extracts), cleanses it, and provides actionable insights via an interactive executive dashboard. This will enable data-driven decision-making for targeted communication strategies.

---

## 2. Business Problem & Objectives

### 2.1 Problem Statement
Currently, Advancement Services staff are manually compiling donor reports from disparte systems. This manual process is prone to data quality issues (e.g., inconsistent date formats, duplicate entries) and delays the execution of targeted marketing campaigns. Furthermore, leadership lacks real-time visibility into key performance indicators (KPIs) such as average gift size by faculty and campaign efficacy.

### 2.2 Project Objectives
1.  **Data Quality:** Establish an ETL (Extract, Transform, Load) pipeline using Python to validate and cleanse raw CRM data before analysis.
2.  **Analytical Insight:** Develop a suite of advanced SQL queries to segment alumni based on engagement scores, giving history, and faculty affiliation.
3.  **Visualization:** Deploy an interactive, mobile-responsive frontend dashboard to display KPIs and trend visualizations to stakeholders without requiring them to run SQL queries.
4.  **Actionable Strategy:** Translate the data findings into a concrete Business Recommendations Report to guide the next quarter's fundraising strategies.

---

## 3. Stakeholders

| Stakeholder Role | Responsibilities / Needs |
| :--- | :--- |
| **VP, University Advancement** | Project Sponsor. Needs high-level KPI dashboard to report to the University President. |
| **Director of Annual Giving** | Needs segmented lists (e.g., lapsed donors, major gift prospects) to execute targeted mass email campaigns. |
| **Business Solutions Analyst** | (Author) Responsible for requirements gathering, ETL pipeline development, SQL reporting, and dashboard deployment. |
| **IT/Systems Administration** | Provides access to raw data extracts (simulating Odoo CRM / Raiser's Edge NXT environment). |

---

## 4. Requirements

### 4.1 Functional Requirements
*   **FR-1:** The ETL pipeline must ingest raw `.csv` extracts of Alumni and Donation records.
*   **FR-2:** The pipeline must handle missing data (e.g., missing engagement scores should default to 0).
*   **FR-3:** The database must support relational querying (joining Alumni data with Donation data on a unique identifier).
*   **FR-4:** The reporting layer must identify SYBUNT donors (donated previously, but not in the current calendar year).
*   **FR-5:** The dashboard must allow filtering of all metrics by Academic Faculty.

### 4.2 Non-Functional Requirements
*   **NFR-1 (Performance):** The dashboard must load and render charts within 3 seconds.
*   **NFR-2 (Usability):** The dashboard must be accessible and responsive on both desktop and mobile devices.
*   **NFR-3 (Privacy):** All data used in this public portfolio demonstration must be synthetic (generated programmatically) to comply with data privacy regulations (e.g., GDPR, PIPEDA).

---

## 5. Success Criteria
The project will be considered successful when:
1.  The ETL pipeline runs without errors and produces a validated SQL database.
2.  The SQL reporting script executes successfully and outputs the required 20+ analytical views/segments.
3.  The Executive Dashboard is deployed and accurately reflects the underlying synthetic dataset.
4.  Leadership is provided with a concise Business Recommendations report based directly on the SQL analysis.
