import csv
import random
from datetime import datetime, timedelta

def generate_blc_data(filename="blc_engagement_logs.csv"):
    print(f"Generating BLC Engagement dataset: {filename}...")
    
    courses = ["Introduction to Programming", "Business Analytics 101", "Digital Marketing Strategy", "Database Systems"]
    
    data = []
    
    for i in range(1, 201):
        student_id = f"DIU-{1000 + i}"
        course = random.choice(courses)
        
        # Simulate last login days ago
        if random.random() < 0.15:
            days_ago = random.randint(21, 60) # At-risk: haven't logged in for 3+ weeks
        else:
            days_ago = random.randint(0, 14) # Active students
            
        last_login = (datetime.now() - timedelta(days=days_ago)).strftime("%Y-%m-%d")
        
        # Progress percentage
        if days_ago > 20:
            progress = random.randint(0, 40) # At-risk students have low progress
        else:
            progress = random.randint(30, 100)
            
        # Forum posts
        forum_posts = random.randint(0, 5) if days_ago > 20 else random.randint(2, 25)
        
        data.append([student_id, course, last_login, progress, forum_posts])
        
    with open(filename, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["Student_ID", "Course_Name", "Last_Login_Date", "Course_Progress_Percent", "Forum_Posts_Count"])
        writer.writerows(data)
        
    print("Dataset generated.\n")

if __name__ == "__main__":
    generate_blc_data()
