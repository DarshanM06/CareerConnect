"""
CareerConnect - Python Salesforce REST API Data Loader
------------------------------------------------------
This script allows you to load CareerConnect sample data directly into your
Salesforce Org using Python and the `simple-salesforce` REST API client.

Usage:
    1. pip install -r requirements.txt
    2. Configure your Salesforce credentials in environment variables or a .env file:
       SF_USERNAME=your_username@example.com
       SF_PASSWORD=your_password
       SF_SECURITY_TOKEN=your_security_token
       SF_DOMAIN=login  (or 'test' for sandboxes)
    3. Run: python scripts/salesforce_data_loader.py
"""

import os
import sys
import pandas as pd
from dotenv import load_dotenv

# Load credentials from .env if present
load_dotenv()

def get_salesforce_connection():
    try:
        from simple_salesforce import Salesforce
    except ImportError:
        print("[!] simple-salesforce is not installed. Run: pip install -r requirements.txt")
        sys.exit(1)

    username = os.getenv("SF_USERNAME")
    password = os.getenv("SF_PASSWORD")
    security_token = os.getenv("SF_SECURITY_TOKEN")
    domain = os.getenv("SF_DOMAIN", "login")

    if not username or not password or not security_token:
        print("[!] Salesforce credentials not found in environment.")
        print("    Please set SF_USERNAME, SF_PASSWORD, and SF_SECURITY_TOKEN.")
        print("    Alternatively, use data/insert_sample_data.apex via Salesforce Developer Console.")
        sys.exit(1)

    print(f"[*] Authenticating with Salesforce as {username}...")
    sf = Salesforce(username=username, password=password, security_token=security_token, domain=domain)
    print("[+] Successfully authenticated with Salesforce Cloud API.")
    return sf

def load_data(sf):
    base_data_path = os.path.join(os.path.dirname(__file__), "..", "data")

    # 1. Load Companies
    comp_csv = os.path.join(base_data_path, "companies.csv")
    print(f"[*] Reading {comp_csv}...")
    df_companies = pd.read_csv(comp_csv)
    company_id_map = {}
    for _, row in df_companies.iterrows():
        res = sf.Company__c.create({
            "Name": row["Name"],
            "Industry__c": row["Industry__c"],
            "Location__c": row["Location__c"],
            "Website__c": row["Website__c"],
            "Company_Size__c": row["Company_Size__c"],
            "Contact_Email__c": row["Contact_Email__c"],
            "HR_Contact_Name__c": row["HR_Contact_Name__c"]
        })
        company_id_map[row["Name"]] = res["id"]
        print(f"    [+] Created Company: {row['Name']} (ID: {res['id']})")

    # 2. Load Jobs
    jobs_csv = os.path.join(base_data_path, "jobs.csv")
    print(f"[*] Reading {jobs_csv}...")
    df_jobs = pd.read_csv(jobs_csv)
    job_id_map = {}
    for _, row in df_jobs.iterrows():
        company_id = company_id_map.get(row["Company_Name"])
        res = sf.Job__c.create({
            "Name": row["Name"],
            "Company__c": company_id,
            "Minimum_CGPA__c": float(row["Minimum_CGPA__c"]),
            "Required_Skills__c": row["Required_Skills__c"],
            "Package__c": float(row["Package__c"]),
            "Package_LPA__c": float(row["Package_LPA__c"]),
            "Job_Location__c": row["Job_Location__c"],
            "Job_Status__c": row["Job_Status__c"],
            "Openings_Count__c": int(row["Openings_Count__c"])
        })
        job_id_map[row["Name"]] = res["id"]
        print(f"    [+] Created Job: {row['Name']} (ID: {res['id']})")

    # 3. Load Students
    students_csv = os.path.join(base_data_path, "students.csv")
    print(f"[*] Reading {students_csv}...")
    df_students = pd.read_csv(students_csv)
    student_id_map = {}
    for _, row in df_students.iterrows():
        res = sf.Student__c.create({
            "Name": row["Name"],
            "Email__c": row["Email__c"],
            "Department__c": row["Department__c"],
            "CGPA__c": float(row["CGPA__c"]),
            "Skills__c": row["Skills__c"],
            "Graduation_Year__c": int(row["Graduation_Year__c"]),
            "Certifications__c": row["Certifications__c"],
            "Certifications_Count__c": int(row["Certifications_Count__c"]),
            "Internship_Experience__c": row["Internship_Experience__c"],
            "Internship_Experience_Months__c": int(row["Internship_Experience_Months__c"]),
            "Projects_Completed__c": int(row["Projects_Completed__c"]),
            "Placement_Status__c": row["Placement_Status__c"]
        })
        student_id_map[row["Email__c"]] = res["id"]
        print(f"    [+] Created Student: {row['Name']} (ID: {res['id']})")

    print("[+] Data insertion completed successfully via Salesforce REST API.")

if __name__ == "__main__":
    sf_conn = get_salesforce_connection()
    load_data(sf_conn)
