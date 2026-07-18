import csv
import random
from datetime import datetime, timedelta

def generate_mock_data():
    num_alumni = 500
    
    alumni_data = []
    donations_data = []
    
    first_names = ["James", "Mary", "John", "Patricia", "Robert", "Jennifer", "Michael", "Linda", "William", "Elizabeth", "David", "Barbara", "Richard", "Susan", "Joseph", "Jessica", "Thomas", "Sarah", "Charles", "Karen"]
    last_names = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis", "Rodriguez", "Martinez", "Hernandez", "Lopez", "Gonzalez", "Wilson", "Anderson", "Thomas", "Taylor", "Moore", "Jackson", "Martin"]
    faculties = ["Business", "Engineering", "Arts", "Science", "Education", "Kinesiology", "Nursing"]
    
    print("Generating mock alumni data...")
    for i in range(1, num_alumni + 1):
        # Alumni Record
        alumni_id = f"ALUM{i:05d}"
        grad_year = random.randint(1980, 2025)
        first_name = random.choice(first_names)
        last_name = random.choice(last_names)
        faculty = random.choice(faculties)
        email = f"{first_name.lower()}.{last_name.lower()}{i}@example.com"
        
        # Engagement score (1-100)
        engagement_score = random.randint(10, 100)
        
        alumni_data.append({
            "Alumni_ID": alumni_id,
            "First_Name": first_name,
            "Last_Name": last_name,
            "Graduation_Year": grad_year,
            "Faculty": faculty,
            "Email": email,
            "Engagement_Score": engagement_score
        })
        
        # Determine if they are a donor (approx 30% conversion)
        is_donor = random.random() < 0.30
        
        if is_donor:
            num_donations = random.randint(1, 15)
            for d in range(num_donations):
                # Ensure graduation year is before donation date for realism
                start_date = datetime(max(grad_year, 2010), 1, 1)
                end_date = datetime(2026, 7, 1)
                
                time_between = end_date - start_date
                days_between = time_between.days
                if days_between <= 0: continue
                
                random_days = random.randrange(days_between)
                donation_date = start_date + timedelta(days=random_days)
                
                # Major gift prospect vs regular donor
                if random.random() < 0.05:
                    amount = round(random.uniform(1000, 50000), 2) # Major gift
                    campaign = "Capital Campaign"
                else:
                    amount = round(random.uniform(25, 500), 2) # Regular gift
                    campaign = random.choice(["Annual Fund", "Student Scholarships", "Faculty Specific", "Athletics"])
                
                donations_data.append({
                    "Donation_ID": f"DON{len(donations_data)+1:06d}",
                    "Alumni_ID": alumni_id,
                    "Donation_Date": donation_date.strftime("%Y-%m-%d"),
                    "Amount": amount,
                    "Campaign": campaign
                })

    print("Writing alumni.csv...")
    with open('alumni.csv', 'w', newline='') as csvfile:
        fieldnames = ["Alumni_ID", "First_Name", "Last_Name", "Graduation_Year", "Faculty", "Email", "Engagement_Score"]
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        for row in alumni_data:
            writer.writerow(row)

    print("Writing donations.csv...")
    with open('donations.csv', 'w', newline='') as csvfile:
        fieldnames = ["Donation_ID", "Alumni_ID", "Donation_Date", "Amount", "Campaign"]
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        for row in donations_data:
            writer.writerow(row)
            
    print(f"Generated {len(alumni_data)} alumni records and {len(donations_data)} donation records.")
    print("Files saved to current directory.")

if __name__ == "__main__":
    generate_mock_data()
