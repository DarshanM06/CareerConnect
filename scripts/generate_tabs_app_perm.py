import os

BASE_DIR = r"c:\Users\Darshan\OneDrive\Desktop\CareerConnect\force-app\main\default"

def make_file(rel_path, content):
    full_path = os.path.join(BASE_DIR, rel_path)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    print(f"Created: {rel_path}")

# ==========================================
# 1. CUSTOM TABS
# ==========================================
tabs = {
    "Student__c.tab-meta.xml": """<?xml version="1.0" encoding="UTF-8"?>
<CustomTab xmlns="http://soap.sforce.com/2006/04/metadata">
    <customObject>true</customObject>
    <description>Access and manage student profiles, academic records, and employability scores</description>
    <motif>Custom15: People</motif>
</CustomTab>""",

    "Company__c.tab-meta.xml": """<?xml version="1.0" encoding="UTF-8"?>
<CustomTab xmlns="http://soap.sforce.com/2006/04/metadata">
    <customObject>true</customObject>
    <description>Access recruiting companies, recruiter contacts, and partner organizations</description>
    <motif>Custom32: Factory</motif>
</CustomTab>""",

    "Job__c.tab-meta.xml": """<?xml version="1.0" encoding="UTF-8"?>
<CustomTab xmlns="http://soap.sforce.com/2006/04/metadata">
    <customObject>true</customObject>
    <description>Explore job openings, recruitment drives, and qualification requirements</description>
    <motif>Custom83: Lightning</motif>
</CustomTab>""",

    "Application__c.tab-meta.xml": """<?xml version="1.0" encoding="UTF-8"?>
<CustomTab xmlns="http://soap.sforce.com/2006/04/metadata">
    <customObject>true</customObject>
    <description>Review student job applications, automated eligibility, and hiring status</description>
    <motif>Custom18: Form</motif>
</CustomTab>""",

    "Interview__c.tab-meta.xml": """<?xml version="1.0" encoding="UTF-8"?>
<CustomTab xmlns="http://soap.sforce.com/2006/04/metadata">
    <customObject>true</customObject>
    <description>Schedule and manage interview rounds, results, and evaluator feedback</description>
    <motif>Custom25: Alarm clock</motif>
</CustomTab>"""
}

for tab_name, content in tabs.items():
    make_file(f"tabs/{tab_name}", content)

# ==========================================
# 2. LIGHTNING APP
# ==========================================
app_meta = """<?xml version="1.0" encoding="UTF-8"?>
<CustomApplication xmlns="http://soap.sforce.com/2006/04/metadata">
    <brand>
        <headerColor>#004B87</headerColor>
        <shouldOverrideOrgTheme>true</shouldOverrideOrgTheme>
    </brand>
    <description>CareerConnect - Enterprise Student Placement and Recruitment Intelligence System powered by Salesforce Cloud. Unifies student talent tracking, company management, job requisition, automated candidate eligibility evaluation, and placement analytics.</description>
    <formFactors>
        <supportedFormFactor>Small</supportedFormFactor>
        <supportedFormFactor>Large</supportedFormFactor>
    </formFactors>
    <label>CareerConnect</label>
    <navType>Standard</navType>
    <tabs>
        <tab>standard-home</tab>
        <tab>Student__c</tab>
        <tab>Company__c</tab>
        <tab>Job__c</tab>
        <tab>Application__c</tab>
        <tab>Interview__c</tab>
        <tab>standard-report</tab>
        <tab>standard-Dashboard</tab>
    </tabs>
    <uiType>Lightning</uiType>
</CustomApplication>"""
make_file("applications/CareerConnect.app-meta.xml", app_meta)

# ==========================================
# 3. PERMISSION SET (ADMINISTRATOR FULL ACCESS)
# ==========================================
perm_set = """<?xml version="1.0" encoding="UTF-8"?>
<PermissionSet xmlns="http://soap.sforce.com/2006/04/metadata">
    <description>Provides full administrative and recruitment coordinator access to CareerConnect objects, tabs, flows, and fields.</description>
    <hasActivationRequired>false</hasActivationRequired>
    <label>CareerConnect Administrator</label>
    
    <!-- Object Permissions -->
    <objectPermissions>
        <allowCreate>true</allowCreate><allowDelete>true</allowDelete><allowEdit>true</allowEdit>
        <allowRead>true</allowRead><modifyAllRecords>true</modifyAllRecords><object>Student__c</object><viewAllRecords>true</viewAllRecords>
    </objectPermissions>
    <objectPermissions>
        <allowCreate>true</allowCreate><allowDelete>true</allowDelete><allowEdit>true</allowEdit>
        <allowRead>true</allowRead><modifyAllRecords>true</modifyAllRecords><object>Company__c</object><viewAllRecords>true</viewAllRecords>
    </objectPermissions>
    <objectPermissions>
        <allowCreate>true</allowCreate><allowDelete>true</allowDelete><allowEdit>true</allowEdit>
        <allowRead>true</allowRead><modifyAllRecords>true</modifyAllRecords><object>Job__c</object><viewAllRecords>true</viewAllRecords>
    </objectPermissions>
    <objectPermissions>
        <allowCreate>true</allowCreate><allowDelete>true</allowDelete><allowEdit>true</allowEdit>
        <allowRead>true</allowRead><modifyAllRecords>true</modifyAllRecords><object>Application__c</object><viewAllRecords>true</viewAllRecords>
    </objectPermissions>
    <objectPermissions>
        <allowCreate>true</allowCreate><allowDelete>true</allowDelete><allowEdit>true</allowEdit>
        <allowRead>true</allowRead><modifyAllRecords>true</modifyAllRecords><object>Interview__c</object><viewAllRecords>true</viewAllRecords>
    </objectPermissions>

    <!-- Student Fields -->
    <fieldPermissions><editable>true</editable><field>Student__c.Email__c</field><readable>true</readable></fieldPermissions>
    <fieldPermissions><editable>true</editable><field>Student__c.Department__c</field><readable>true</readable></fieldPermissions>
    <fieldPermissions><editable>true</editable><field>Student__c.CGPA__c</field><readable>true</readable></fieldPermissions>
    <fieldPermissions><editable>true</editable><field>Student__c.Skills__c</field><readable>true</readable></fieldPermissions>
    <fieldPermissions><editable>true</editable><field>Student__c.Graduation_Year__c</field><readable>true</readable></fieldPermissions>
    <fieldPermissions><editable>true</editable><field>Student__c.Certifications__c</field><readable>true</readable></fieldPermissions>
    <fieldPermissions><editable>true</editable><field>Student__c.Certifications_Count__c</field><readable>true</readable></fieldPermissions>
    <fieldPermissions><editable>true</editable><field>Student__c.Internship_Experience__c</field><readable>true</readable></fieldPermissions>
    <fieldPermissions><editable>true</editable><field>Student__c.Internship_Experience_Months__c</field><readable>true</readable></fieldPermissions>
    <fieldPermissions><editable>true</editable><field>Student__c.Projects_Completed__c</field><readable>true</readable></fieldPermissions>
    <fieldPermissions><editable>false</editable><field>Student__c.Employability_Score__c</field><readable>true</readable></fieldPermissions>
    <fieldPermissions><editable>true</editable><field>Student__c.Placement_Status__c</field><readable>true</readable></fieldPermissions>

    <!-- Company Fields -->
    <fieldPermissions><editable>true</editable><field>Company__c.Industry__c</field><readable>true</readable></fieldPermissions>
    <fieldPermissions><editable>true</editable><field>Company__c.Location__c</field><readable>true</readable></fieldPermissions>
    <fieldPermissions><editable>true</editable><field>Company__c.Website__c</field><readable>true</readable></fieldPermissions>
    <fieldPermissions><editable>true</editable><field>Company__c.Company_Size__c</field><readable>true</readable></fieldPermissions>
    <fieldPermissions><editable>true</editable><field>Company__c.Contact_Email__c</field><readable>true</readable></fieldPermissions>
    <fieldPermissions><editable>true</editable><field>Company__c.HR_Contact_Name__c</field><readable>true</readable></fieldPermissions>

    <!-- Job Fields -->
    <fieldPermissions><editable>true</editable><field>Job__c.Company__c</field><readable>true</readable></fieldPermissions>
    <fieldPermissions><editable>true</editable><field>Job__c.Minimum_CGPA__c</field><readable>true</readable></fieldPermissions>
    <fieldPermissions><editable>true</editable><field>Job__c.Required_Skills__c</field><readable>true</readable></fieldPermissions>
    <fieldPermissions><editable>true</editable><field>Job__c.Package__c</field><readable>true</readable></fieldPermissions>
    <fieldPermissions><editable>true</editable><field>Job__c.Package_LPA__c</field><readable>true</readable></fieldPermissions>
    <fieldPermissions><editable>true</editable><field>Job__c.Job_Location__c</field><readable>true</readable></fieldPermissions>
    <fieldPermissions><editable>true</editable><field>Job__c.Job_Status__c</field><readable>true</readable></fieldPermissions>
    <fieldPermissions><editable>true</editable><field>Job__c.Openings_Count__c</field><readable>true</readable></fieldPermissions>

    <!-- Application Fields -->
    <fieldPermissions><editable>true</editable><field>Application__c.Student__c</field><readable>true</readable></fieldPermissions>
    <fieldPermissions><editable>true</editable><field>Application__c.Job__c</field><readable>true</readable></fieldPermissions>
    <fieldPermissions><editable>true</editable><field>Application__c.Application_Date__c</field><readable>true</readable></fieldPermissions>
    <fieldPermissions><editable>true</editable><field>Application__c.Application_Status__c</field><readable>true</readable></fieldPermissions>
    <fieldPermissions><editable>false</editable><field>Application__c.Eligibility_Status__c</field><readable>true</readable></fieldPermissions>

    <!-- Interview Fields -->
    <fieldPermissions><editable>true</editable><field>Interview__c.Application__c</field><readable>true</readable></fieldPermissions>
    <fieldPermissions><editable>true</editable><field>Interview__c.Interview_Date__c</field><readable>true</readable></fieldPermissions>
    <fieldPermissions><editable>true</editable><field>Interview__c.Interview_Round__c</field><readable>true</readable></fieldPermissions>
    <fieldPermissions><editable>true</editable><field>Interview__c.Result__c</field><readable>true</readable></fieldPermissions>
    <fieldPermissions><editable>true</editable><field>Interview__c.Feedback__c</field><readable>true</readable></fieldPermissions>
    <fieldPermissions><editable>true</editable><field>Interview__c.Interviewer_Name__c</field><readable>true</readable></fieldPermissions>

    <!-- Tab Visibilities -->
    <tabSettings><tab>Student__c</tab><visibility>Visible</visibility></tabSettings>
    <tabSettings><tab>Company__c</tab><visibility>Visible</visibility></tabSettings>
    <tabSettings><tab>Job__c</tab><visibility>Visible</visibility></tabSettings>
    <tabSettings><tab>Application__c</tab><visibility>Visible</visibility></tabSettings>
    <tabSettings><tab>Interview__c</tab><visibility>Visible</visibility></tabSettings>
</PermissionSet>"""
make_file("permissionsets/CareerConnect_Administrator.permissionset-meta.xml", perm_set)

print("Tabs, App, and PermissionSet generated successfully.")
