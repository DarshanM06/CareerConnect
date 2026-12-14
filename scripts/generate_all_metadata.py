import os
import subprocess

BASE_DIR = r"c:\Users\Darshan\OneDrive\Desktop\CareerConnect\force-app\main\default"

def make_file(rel_path, content):
    full_path = os.path.join(BASE_DIR, rel_path)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")

# Run student fields generator first
subprocess.run(["python", r"c:\Users\Darshan\OneDrive\Desktop\CareerConnect\scripts\create_student_fields.py"], check=True)

# ==========================================
# 2. COMPANY__C OBJECT & FIELDS
# ==========================================
company_obj = """<?xml version="1.0" encoding="UTF-8"?>
<CustomObject xmlns="http://soap.sforce.com/2006/04/metadata">
    <actionOverrides><actionName>Accept</actionName><type>Default</type></actionOverrides>
    <actionOverrides><actionName>CancelEdit</actionName><type>Default</type></actionOverrides>
    <actionOverrides><actionName>Clone</actionName><type>Default</type></actionOverrides>
    <actionOverrides><actionName>Delete</actionName><type>Default</type></actionOverrides>
    <actionOverrides><actionName>Edit</actionName><type>Default</type></actionOverrides>
    <actionOverrides><actionName>List</actionName><type>Default</type></actionOverrides>
    <actionOverrides><actionName>New</actionName><type>Default</type></actionOverrides>
    <actionOverrides><actionName>SaveEdit</actionName><type>Default</type></actionOverrides>
    <actionOverrides><actionName>Tab</actionName><type>Default</type></actionOverrides>
    <actionOverrides><actionName>View</actionName><type>Default</type></actionOverrides>
    <allowInChatterGroups>true</allowInChatterGroups>
    <compactLayoutAssignment>SYSTEM</compactLayoutAssignment>
    <deploymentStatus>Deployed</deploymentStatus>
    <description>Stores recruiting company details, corporate profile, industry domain, and contact information for CareerConnect.</description>
    <enableActivities>true</enableActivities>
    <enableBulkApi>true</enableBulkApi>
    <enableFeeds>false</enableFeeds>
    <enableHistory>true</enableHistory>
    <enableReports>true</enableReports>
    <enableSearch>true</enableSearch>
    <enableSharing>true</enableSharing>
    <enableStreamingApi>true</enableStreamingApi>
    <externalSharingModel>Private</externalSharingModel>
    <label>Company</label>
    <nameField>
        <label>Company Name</label>
        <type>Text</type>
    </nameField>
    <pluralLabel>Companies</pluralLabel>
    <searchLayouts/>
    <sharingModel>ReadWrite</sharingModel>
    <visibility>Public</visibility>
</CustomObject>"""
make_file("objects/Company__c/Company__c.object-meta.xml", company_obj)

company_fields = {
    "Company_ID__c": """<?xml version="1.0" encoding="UTF-8"?>
<CustomField xmlns="http://soap.sforce.com/2006/04/metadata">
    <fullName>Company_ID__c</fullName>
    <displayFormat>CMP-{000}</displayFormat>
    <externalId>true</externalId>
    <label>Company ID</label>
    <startingNumber>101</startingNumber>
    <type>AutoNumber</type>
</CustomField>""",

    "Industry__c": """<?xml version="1.0" encoding="UTF-8"?>
<CustomField xmlns="http://soap.sforce.com/2006/04/metadata">
    <fullName>Industry__c</fullName>
    <description>Industry domain of the recruiting enterprise</description>
    <externalId>false</externalId>
    <label>Industry</label>
    <required>true</required>
    <trackHistory>false</trackHistory>
    <type>Picklist</type>
    <valueSet>
        <restricted>true</restricted>
        <valueSetDefinition>
            <sorted>false</sorted>
            <value><fullName>Information Technology</fullName><default>true</default><label>Information Technology</label></value>
            <value><fullName>Cloud Computing &amp; SaaS</fullName><default>false</default><label>Cloud Computing &amp; SaaS</label></value>
            <value><fullName>Financial Services &amp; FinTech</fullName><default>false</default><label>Financial Services &amp; FinTech</label></value>
            <value><fullName>Management Consulting</fullName><default>false</default><label>Management Consulting</label></value>
            <value><fullName>E-Commerce &amp; Internet</fullName><default>false</default><label>E-Commerce &amp; Internet</label></value>
            <value><fullName>Healthcare &amp; Life Sciences</fullName><default>false</default><label>Healthcare &amp; Life Sciences</label></value>
            <value><fullName>Cybersecurity</fullName><default>false</default><label>Cybersecurity</label></value>
        </valueSetDefinition>
    </valueSet>
</CustomField>""",

    "Location__c": """<?xml version="1.0" encoding="UTF-8"?>
<CustomField xmlns="http://soap.sforce.com/2006/04/metadata">
    <fullName>Location__c</fullName>
    <description>Corporate headquarters or recruitment location</description>
    <externalId>false</externalId>
    <label>Location</label>
    <length>100</length>
    <required>true</required>
    <trackHistory>false</trackHistory>
    <type>Text</type>
    <unique>false</unique>
</CustomField>""",

    "Website__c": """<?xml version="1.0" encoding="UTF-8"?>
<CustomField xmlns="http://soap.sforce.com/2006/04/metadata">
    <fullName>Website__c</fullName>
    <externalId>false</externalId>
    <label>Website</label>
    <required>false</required>
    <trackHistory>false</trackHistory>
    <type>Url</type>
</CustomField>""",

    "Company_Size__c": """<?xml version="1.0" encoding="UTF-8"?>
<CustomField xmlns="http://soap.sforce.com/2006/04/metadata">
    <fullName>Company_Size__c</fullName>
    <externalId>false</externalId>
    <label>Company Size</label>
    <required>false</required>
    <trackHistory>false</trackHistory>
    <type>Picklist</type>
    <valueSet>
        <restricted>true</restricted>
        <valueSetDefinition>
            <sorted>false</sorted>
            <value><fullName>Startup (1-50 employees)</fullName><default>false</default><label>Startup (1-50 employees)</label></value>
            <value><fullName>Mid-Size (51-500 employees)</fullName><default>false</default><label>Mid-Size (51-500 employees)</label></value>
            <value><fullName>Enterprise (501-5000 employees)</fullName><default>false</default><label>Enterprise (501-5000 employees)</label></value>
            <value><fullName>Global MNC (5000+ employees)</fullName><default>true</default><label>Global MNC (5000+ employees)</label></value>
        </valueSetDefinition>
    </valueSet>
</CustomField>""",

    "Contact_Email__c": """<?xml version="1.0" encoding="UTF-8"?>
<CustomField xmlns="http://soap.sforce.com/2006/04/metadata">
    <fullName>Contact_Email__c</fullName>
    <externalId>false</externalId>
    <label>Contact Email</label>
    <required>false</required>
    <trackHistory>false</trackHistory>
    <type>Email</type>
</CustomField>""",

    "HR_Contact_Name__c": """<?xml version="1.0" encoding="UTF-8"?>
<CustomField xmlns="http://soap.sforce.com/2006/04/metadata">
    <fullName>HR_Contact_Name__c</fullName>
    <externalId>false</externalId>
    <label>HR Contact Name</label>
    <length>80</length>
    <required>false</required>
    <trackHistory>false</trackHistory>
    <type>Text</type>
</CustomField>"""
}

for fname, content in company_fields.items():
    make_file(f"objects/Company__c/fields/{fname}.field-meta.xml", content)

print("Company metadata completed.")

# ==========================================
# 3. JOB__C OBJECT & FIELDS
# ==========================================
job_obj = """<?xml version="1.0" encoding="UTF-8"?>
<CustomObject xmlns="http://soap.sforce.com/2006/04/metadata">
    <actionOverrides><actionName>Accept</actionName><type>Default</type></actionOverrides>
    <actionOverrides><actionName>CancelEdit</actionName><type>Default</type></actionOverrides>
    <actionOverrides><actionName>Clone</actionName><type>Default</type></actionOverrides>
    <actionOverrides><actionName>Delete</actionName><type>Default</type></actionOverrides>
    <actionOverrides><actionName>Edit</actionName><type>Default</type></actionOverrides>
    <actionOverrides><actionName>List</actionName><type>Default</type></actionOverrides>
    <actionOverrides><actionName>New</actionName><type>Default</type></actionOverrides>
    <actionOverrides><actionName>SaveEdit</actionName><type>Default</type></actionOverrides>
    <actionOverrides><actionName>Tab</actionName><type>Default</type></actionOverrides>
    <actionOverrides><actionName>View</actionName><type>Default</type></actionOverrides>
    <allowInChatterGroups>true</allowInChatterGroups>
    <compactLayoutAssignment>SYSTEM</compactLayoutAssignment>
    <deploymentStatus>Deployed</deploymentStatus>
    <description>Stores job openings, hiring criteria, compensation packages, and eligibility thresholds for recruiting drives.</description>
    <enableActivities>true</enableActivities>
    <enableBulkApi>true</enableBulkApi>
    <enableFeeds>false</enableFeeds>
    <enableHistory>true</enableHistory>
    <enableReports>true</enableReports>
    <enableSearch>true</enableSearch>
    <enableSharing>true</enableSharing>
    <enableStreamingApi>true</enableStreamingApi>
    <externalSharingModel>Private</externalSharingModel>
    <label>Job</label>
    <nameField>
        <label>Job Title</label>
        <type>Text</type>
    </nameField>
    <pluralLabel>Jobs</pluralLabel>
    <searchLayouts/>
    <sharingModel>ReadWrite</sharingModel>
    <visibility>Public</visibility>
</CustomObject>"""
make_file("objects/Job__c/Job__c.object-meta.xml", job_obj)

job_fields = {
    "Job_Code__c": """<?xml version="1.0" encoding="UTF-8"?>
<CustomField xmlns="http://soap.sforce.com/2006/04/metadata">
    <fullName>Job_Code__c</fullName>
    <displayFormat>JOB-{000}</displayFormat>
    <externalId>true</externalId>
    <label>Job Code</label>
    <startingNumber>501</startingNumber>
    <type>AutoNumber</type>
</CustomField>""",

    "Company__c": """<?xml version="1.0" encoding="UTF-8"?>
<CustomField xmlns="http://soap.sforce.com/2006/04/metadata">
    <fullName>Company__c</fullName>
    <deleteConstraint>Restrict</deleteConstraint>
    <description>Recruiting company offering this opportunity</description>
    <externalId>false</externalId>
    <label>Company</label>
    <referenceTo>Company__c</referenceTo>
    <relationshipLabel>Jobs Offered</relationshipLabel>
    <relationshipName>Jobs</relationshipName>
    <required>true</required>
    <trackHistory>true</trackHistory>
    <type>Lookup</type>
</CustomField>""",

    "Minimum_CGPA__c": """<?xml version="1.0" encoding="UTF-8"?>
<CustomField xmlns="http://soap.sforce.com/2006/04/metadata">
    <fullName>Minimum_CGPA__c</fullName>
    <description>Cutoff academic CGPA required to be eligible for this job</description>
    <externalId>false</externalId>
    <label>Minimum CGPA</label>
    <precision>4</precision>
    <required>true</required>
    <scale>2</scale>
    <trackHistory>true</trackHistory>
    <type>Number</type>
    <unique>false</unique>
</CustomField>""",

    "Required_Skills__c": """<?xml version="1.0" encoding="UTF-8"?>
<CustomField xmlns="http://soap.sforce.com/2006/04/metadata">
    <fullName>Required_Skills__c</fullName>
    <externalId>false</externalId>
    <label>Required Skills</label>
    <length>1000</length>
    <type>LongTextArea</type>
    <visibleLines>3</visibleLines>
</CustomField>""",

    "Package__c": """<?xml version="1.0" encoding="UTF-8"?>
<CustomField xmlns="http://soap.sforce.com/2006/04/metadata">
    <fullName>Package__c</fullName>
    <description>Annual Cost to Company (CTC) compensation package in INR</description>
    <externalId>false</externalId>
    <label>Package (Annual INR)</label>
    <precision>12</precision>
    <required>true</required>
    <scale>2</scale>
    <trackHistory>false</trackHistory>
    <type>Currency</type>
</CustomField>""",

    "Package_LPA__c": """<?xml version="1.0" encoding="UTF-8"?>
<CustomField xmlns="http://soap.sforce.com/2006/04/metadata">
    <fullName>Package_LPA__c</fullName>
    <description>Compensation represented in Lakhs Per Annum (LPA)</description>
    <externalId>false</externalId>
    <label>Package (LPA)</label>
    <precision>4</precision>
    <required>false</required>
    <scale>2</scale>
    <trackHistory>false</trackHistory>
    <type>Number</type>
</CustomField>""",

    "Job_Location__c": """<?xml version="1.0" encoding="UTF-8"?>
<CustomField xmlns="http://soap.sforce.com/2006/04/metadata">
    <fullName>Job_Location__c</fullName>
    <externalId>false</externalId>
    <label>Job Location</label>
    <length>100</length>
    <required>false</required>
    <trackHistory>false</trackHistory>
    <type>Text</type>
</CustomField>""",

    "Job_Status__c": """<?xml version="1.0" encoding="UTF-8"?>
<CustomField xmlns="http://soap.sforce.com/2006/04/metadata">
    <fullName>Job_Status__c</fullName>
    <externalId>false</externalId>
    <label>Job Status</label>
    <required>true</required>
    <trackHistory>true</trackHistory>
    <type>Picklist</type>
    <valueSet>
        <restricted>true</restricted>
        <valueSetDefinition>
            <sorted>false</sorted>
            <value><fullName>Open</fullName><default>true</default><label>Open</label></value>
            <value><fullName>In Progress</fullName><default>false</default><label>In Progress</label></value>
            <value><fullName>Closed</fullName><default>false</default><label>Closed</label></value>
            <value><fullName>Draft</fullName><default>false</default><label>Draft</label></value>
        </valueSetDefinition>
    </valueSet>
</CustomField>""",

    "Openings_Count__c": """<?xml version="1.0" encoding="UTF-8"?>
<CustomField xmlns="http://soap.sforce.com/2006/04/metadata">
    <fullName>Openings_Count__c</fullName>
    <defaultValue>1</defaultValue>
    <externalId>false</externalId>
    <label>Number of Openings</label>
    <precision>4</precision>
    <required>false</required>
    <scale>0</scale>
    <type>Number</type>
</CustomField>"""
}

for fname, content in job_fields.items():
    make_file(f"objects/Job__c/fields/{fname}.field-meta.xml", content)

print("Job metadata completed.")

# ==========================================
# 4. APPLICATION__C OBJECT & FIELDS
# ==========================================
app_obj = """<?xml version="1.0" encoding="UTF-8"?>
<CustomObject xmlns="http://soap.sforce.com/2006/04/metadata">
    <actionOverrides><actionName>Accept</actionName><type>Default</type></actionOverrides>
    <actionOverrides><actionName>CancelEdit</actionName><type>Default</type></actionOverrides>
    <actionOverrides><actionName>Clone</actionName><type>Default</type></actionOverrides>
    <actionOverrides><actionName>Delete</actionName><type>Default</type></actionOverrides>
    <actionOverrides><actionName>Edit</actionName><type>Default</type></actionOverrides>
    <actionOverrides><actionName>List</actionName><type>Default</type></actionOverrides>
    <actionOverrides><actionName>New</actionName><type>Default</type></actionOverrides>
    <actionOverrides><actionName>SaveEdit</actionName><type>Default</type></actionOverrides>
    <actionOverrides><actionName>Tab</actionName><type>Default</type></actionOverrides>
    <actionOverrides><actionName>View</actionName><type>Default</type></actionOverrides>
    <allowInChatterGroups>true</allowInChatterGroups>
    <compactLayoutAssignment>SYSTEM</compactLayoutAssignment>
    <deploymentStatus>Deployed</deploymentStatus>
    <description>Junction record connecting Students with specific Job Openings; tracks application status, automated eligibility, and interview pipeline.</description>
    <enableActivities>true</enableActivities>
    <enableBulkApi>true</enableBulkApi>
    <enableFeeds>false</enableFeeds>
    <enableHistory>true</enableHistory>
    <enableReports>true</enableReports>
    <enableSearch>true</enableSearch>
    <enableSharing>true</enableSharing>
    <enableStreamingApi>true</enableStreamingApi>
    <externalSharingModel>Private</externalSharingModel>
    <label>Application</label>
    <nameField>
        <displayFormat>APP-{00000}</displayFormat>
        <label>Application Number</label>
        <type>AutoNumber</type>
    </nameField>
    <pluralLabel>Applications</pluralLabel>
    <searchLayouts/>
    <sharingModel>ReadWrite</sharingModel>
    <visibility>Public</visibility>
</CustomObject>"""
make_file("objects/Application__c/Application__c.object-meta.xml", app_obj)

app_fields = {
    "Student__c": """<?xml version="1.0" encoding="UTF-8"?>
<CustomField xmlns="http://soap.sforce.com/2006/04/metadata">
    <fullName>Student__c</fullName>
    <deleteConstraint>Restrict</deleteConstraint>
    <description>Applying Student record</description>
    <externalId>false</externalId>
    <label>Student</label>
    <referenceTo>Student__c</referenceTo>
    <relationshipLabel>Applications Submitted</relationshipLabel>
    <relationshipName>Applications</relationshipName>
    <required>true</required>
    <trackHistory>true</trackHistory>
    <type>Lookup</type>
</CustomField>""",

    "Job__c": """<?xml version="1.0" encoding="UTF-8"?>
<CustomField xmlns="http://soap.sforce.com/2006/04/metadata">
    <fullName>Job__c</fullName>
    <deleteConstraint>Restrict</deleteConstraint>
    <description>Target Job Opening applied for</description>
    <externalId>false</externalId>
    <label>Job</label>
    <referenceTo>Job__c</referenceTo>
    <relationshipLabel>Candidate Applications</relationshipLabel>
    <relationshipName>Applications</relationshipName>
    <required>true</required>
    <trackHistory>true</trackHistory>
    <type>Lookup</type>
</CustomField>""",

    "Application_Date__c": """<?xml version="1.0" encoding="UTF-8"?>
<CustomField xmlns="http://soap.sforce.com/2006/04/metadata">
    <fullName>Application_Date__c</fullName>
    <defaultValue>TODAY()</defaultValue>
    <description>Date when application was lodged</description>
    <externalId>false</externalId>
    <label>Application Date</label>
    <required>true</required>
    <trackHistory>false</trackHistory>
    <type>Date</type>
</CustomField>""",

    "Application_Status__c": """<?xml version="1.0" encoding="UTF-8"?>
<CustomField xmlns="http://soap.sforce.com/2006/04/metadata">
    <fullName>Application_Status__c</fullName>
    <description>Current stage of the student candidate in the recruitment workflow</description>
    <externalId>false</externalId>
    <label>Application Status</label>
    <required>true</required>
    <trackHistory>true</trackHistory>
    <type>Picklist</type>
    <valueSet>
        <restricted>true</restricted>
        <valueSetDefinition>
            <sorted>false</sorted>
            <value><fullName>Applied</fullName><default>true</default><label>Applied</label></value>
            <value><fullName>Shortlisted</fullName><default>false</default><label>Shortlisted</label></value>
            <value><fullName>Interviewing</fullName><default>false</default><label>Interviewing</label></value>
            <value><fullName>Selected</fullName><default>false</default><label>Selected</label></value>
            <value><fullName>Rejected</fullName><default>false</default><label>Rejected</label></value>
            <value><fullName>Withdrawn</fullName><default>false</default><label>Withdrawn</label></value>
        </valueSetDefinition>
    </valueSet>
</CustomField>""",

    "Eligibility_Status__c": """<?xml version="1.0" encoding="UTF-8"?>
<CustomField xmlns="http://soap.sforce.com/2006/04/metadata">
    <fullName>Eligibility_Status__c</fullName>
    <description>Automated calculation comparing student CGPA against job minimum CGPA requirement</description>
    <externalId>false</externalId>
    <formula>IF(
    ISBLANK(Student__r.CGPA__c) || ISBLANK(Job__r.Minimum_CGPA__c),
    "Pending Verification",
    IF(
        Student__r.CGPA__c &gt;= Job__r.Minimum_CGPA__c,
        "Eligible",
        "Not Eligible"
    )
)</formula>
    <formulaTreatBlanksAs>BlankAsZero</formulaTreatBlanksAs>
    <inlineHelpText>Calculated automatically based on whether the student's CGPA meets or exceeds the minimum CGPA required by the job.</inlineHelpText>
    <label>Eligibility Status</label>
    <required>false</required>
    <trackHistory>false</trackHistory>
    <type>Text</type>
    <unique>false</unique>
</CustomField>"""
}

for fname, content in app_fields.items():
    make_file(f"objects/Application__c/fields/{fname}.field-meta.xml", content)

print("Application metadata completed.")

# ==========================================
# 5. INTERVIEW__C OBJECT & FIELDS
# ==========================================
int_obj = """<?xml version="1.0" encoding="UTF-8"?>
<CustomObject xmlns="http://soap.sforce.com/2006/04/metadata">
    <actionOverrides><actionName>Accept</actionName><type>Default</type></actionOverrides>
    <actionOverrides><actionName>CancelEdit</actionName><type>Default</type></actionOverrides>
    <actionOverrides><actionName>Clone</actionName><type>Default</type></actionOverrides>
    <actionOverrides><actionName>Delete</actionName><type>Default</type></actionOverrides>
    <actionOverrides><actionName>Edit</actionName><type>Default</type></actionOverrides>
    <actionOverrides><actionName>List</actionName><type>Default</type></actionOverrides>
    <actionOverrides><actionName>New</actionName><type>Default</type></actionOverrides>
    <actionOverrides><actionName>SaveEdit</actionName><type>Default</type></actionOverrides>
    <actionOverrides><actionName>Tab</actionName><type>Default</type></actionOverrides>
    <actionOverrides><actionName>View</actionName><type>Default</type></actionOverrides>
    <allowInChatterGroups>true</allowInChatterGroups>
    <compactLayoutAssignment>SYSTEM</compactLayoutAssignment>
    <deploymentStatus>Deployed</deploymentStatus>
    <description>Records multi-round interview schedules, evaluations, outcomes, and interviewer feedback for job applications.</description>
    <enableActivities>true</enableActivities>
    <enableBulkApi>true</enableBulkApi>
    <enableFeeds>false</enableFeeds>
    <enableHistory>true</enableHistory>
    <enableReports>true</enableReports>
    <enableSearch>true</enableSearch>
    <enableSharing>true</enableSharing>
    <enableStreamingApi>true</enableStreamingApi>
    <externalSharingModel>Private</externalSharingModel>
    <label>Interview</label>
    <nameField>
        <displayFormat>INT-{00000}</displayFormat>
        <label>Interview ID</label>
        <type>AutoNumber</type>
    </nameField>
    <pluralLabel>Interviews</pluralLabel>
    <searchLayouts/>
    <sharingModel>ReadWrite</sharingModel>
    <visibility>Public</visibility>
</CustomObject>"""
make_file("objects/Interview__c/Interview__c.object-meta.xml", int_obj)

int_fields = {
    "Application__c": """<?xml version="1.0" encoding="UTF-8"?>
<CustomField xmlns="http://soap.sforce.com/2006/04/metadata">
    <fullName>Application__c</fullName>
    <deleteConstraint>Cascade</deleteConstraint>
    <description>The candidate application for which this interview round is scheduled</description>
    <externalId>false</externalId>
    <label>Application</label>
    <referenceTo>Application__c</referenceTo>
    <relationshipLabel>Interview Rounds</relationshipLabel>
    <relationshipName>Interviews</relationshipName>
    <required>true</required>
    <trackHistory>true</trackHistory>
    <type>Lookup</type>
</CustomField>""",

    "Interview_Date__c": """<?xml version="1.0" encoding="UTF-8"?>
<CustomField xmlns="http://soap.sforce.com/2006/04/metadata">
    <fullName>Interview_Date__c</fullName>
    <description>Date and time when the interview evaluation occurs</description>
    <externalId>false</externalId>
    <label>Interview Date &amp; Time</label>
    <required>true</required>
    <trackHistory>false</trackHistory>
    <type>DateTime</type>
</CustomField>""",

    "Interview_Round__c": """<?xml version="1.0" encoding="UTF-8"?>
<CustomField xmlns="http://soap.sforce.com/2006/04/metadata">
    <fullName>Interview_Round__c</fullName>
    <description>Evaluation round stage</description>
    <externalId>false</externalId>
    <label>Interview Round</label>
    <required>true</required>
    <trackHistory>true</trackHistory>
    <type>Picklist</type>
    <valueSet>
        <restricted>true</restricted>
        <valueSetDefinition>
            <sorted>false</sorted>
            <value><fullName>Round 1 - Online Assessment</fullName><default>true</default><label>Round 1 - Online Assessment</label></value>
            <value><fullName>Round 2 - Technical Interview</fullName><default>false</default><label>Round 2 - Technical Interview</label></value>
            <value><fullName>Round 3 - System Design &amp; Coding</fullName><default>false</default><label>Round 3 - System Design &amp; Coding</label></value>
            <value><fullName>Round 4 - HR &amp; Culture Fit</fullName><default>false</default><label>Round 4 - HR &amp; Culture Fit</label></value>
        </valueSetDefinition>
    </valueSet>
</CustomField>""",

    "Result__c": """<?xml version="1.0" encoding="UTF-8"?>
<CustomField xmlns="http://soap.sforce.com/2006/04/metadata">
    <fullName>Result__c</fullName>
    <description>Outcome of this interview evaluation round</description>
    <externalId>false</externalId>
    <label>Result</label>
    <required>true</required>
    <trackHistory>true</trackHistory>
    <type>Picklist</type>
    <valueSet>
        <restricted>true</restricted>
        <valueSetDefinition>
            <sorted>false</sorted>
            <value><fullName>Scheduled</fullName><default>true</default><label>Scheduled</label></value>
            <value><fullName>Passed</fullName><default>false</default><label>Passed</label></value>
            <value><fullName>Failed</fullName><default>false</default><label>Failed</label></value>
            <value><fullName>On Hold</fullName><default>false</default><label>On Hold</label></value>
        </valueSetDefinition>
    </valueSet>
</CustomField>""",

    "Feedback__c": """<?xml version="1.0" encoding="UTF-8"?>
<CustomField xmlns="http://soap.sforce.com/2006/04/metadata">
    <fullName>Feedback__c</fullName>
    <description>Detailed feedback and notes provided by the recruitment evaluator</description>
    <externalId>false</externalId>
    <label>Feedback</label>
    <length>2000</length>
    <type>LongTextArea</type>
    <visibleLines>4</visibleLines>
</CustomField>""",

    "Interviewer_Name__c": """<?xml version="1.0" encoding="UTF-8"?>
<CustomField xmlns="http://soap.sforce.com/2006/04/metadata">
    <fullName>Interviewer_Name__c</fullName>
    <externalId>false</externalId>
    <label>Interviewer Name</label>
    <length>80</length>
    <required>false</required>
    <trackHistory>false</trackHistory>
    <type>Text</type>
</CustomField>"""
}

for fname, content in int_fields.items():
    make_file(f"objects/Interview__c/fields/{fname}.field-meta.xml", content)

print("Interview metadata completed.")
