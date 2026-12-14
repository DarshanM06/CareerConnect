import os

BASE_DIR = r"c:\Users\Darshan\OneDrive\Desktop\CareerConnect\force-app\main\default\objects"

def make_listview(obj_name, content):
    path = os.path.join(BASE_DIR, obj_name, "listViews", "All.listView-meta.xml")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    print(f"Created ListView for {obj_name}")

student_lv = """<?xml version="1.0" encoding="UTF-8"?>
<ListView xmlns="http://soap.sforce.com/2006/04/metadata">
    <fullName>All</fullName>
    <columns>NAME</columns>
    <columns>Student_ID__c</columns>
    <columns>Email__c</columns>
    <columns>Department__c</columns>
    <columns>CGPA__c</columns>
    <columns>Employability_Score__c</columns>
    <columns>Placement_Status__c</columns>
    <filterScope>Everything</filterScope>
    <label>All Students</label>
</ListView>"""
make_listview("Student__c", student_lv)

company_lv = """<?xml version="1.0" encoding="UTF-8"?>
<ListView xmlns="http://soap.sforce.com/2006/04/metadata">
    <fullName>All</fullName>
    <columns>NAME</columns>
    <columns>Company_ID__c</columns>
    <columns>Industry__c</columns>
    <columns>Location__c</columns>
    <columns>Company_Size__c</columns>
    <columns>Contact_Email__c</columns>
    <filterScope>Everything</filterScope>
    <label>All Companies</label>
</ListView>"""
make_listview("Company__c", company_lv)

job_lv = """<?xml version="1.0" encoding="UTF-8"?>
<ListView xmlns="http://soap.sforce.com/2006/04/metadata">
    <fullName>All</fullName>
    <columns>NAME</columns>
    <columns>Job_Code__c</columns>
    <columns>Company__c</columns>
    <columns>Minimum_CGPA__c</columns>
    <columns>Package_LPA__c</columns>
    <columns>Job_Location__c</columns>
    <columns>Job_Status__c</columns>
    <filterScope>Everything</filterScope>
    <label>All Jobs</label>
</ListView>"""
make_listview("Job__c", job_lv)

app_lv = """<?xml version="1.0" encoding="UTF-8"?>
<ListView xmlns="http://soap.sforce.com/2006/04/metadata">
    <fullName>All</fullName>
    <columns>NAME</columns>
    <columns>Student__c</columns>
    <columns>Job__c</columns>
    <columns>Application_Date__c</columns>
    <columns>Application_Status__c</columns>
    <columns>Eligibility_Status__c</columns>
    <filterScope>Everything</filterScope>
    <label>All Applications</label>
</ListView>"""
make_listview("Application__c", app_lv)

interview_lv = """<?xml version="1.0" encoding="UTF-8"?>
<ListView xmlns="http://soap.sforce.com/2006/04/metadata">
    <fullName>All</fullName>
    <columns>NAME</columns>
    <columns>Application__c</columns>
    <columns>Interview_Date__c</columns>
    <columns>Interview_Round__c</columns>
    <columns>Result__c</columns>
    <columns>Interviewer_Name__c</columns>
    <filterScope>Everything</filterScope>
    <label>All Interviews</label>
</ListView>"""
make_listview("Interview__c", interview_lv)

print("All ListViews generated.")
