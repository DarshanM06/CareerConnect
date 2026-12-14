import os

BASE_DIR = r"c:\Users\Darshan\OneDrive\Desktop\CareerConnect\force-app\main\default\layouts"
os.makedirs(BASE_DIR, exist_ok=True)

def write_layout(filename, content):
    path = os.path.join(BASE_DIR, filename)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    print(f"Created layout: {filename}")

# ========================================================
# 1. STUDENT LAYOUT
# ========================================================
student_layout = """<?xml version="1.0" encoding="UTF-8"?>
<Layout xmlns="http://soap.sforce.com/2006/04/metadata">
    <excludeButtons>Submit</excludeButtons>
    <layoutSections>
        <customLabel>false</customLabel>
        <detailHeading>false</detailHeading>
        <editHeading>true</editHeading>
        <label>Information</label>
        <layoutColumns>
            <layoutItems><behavior>Required</behavior><field>Name</field></layoutItems>
            <layoutItems><behavior>Readonly</behavior><field>Student_ID__c</field></layoutItems>
            <layoutItems><behavior>Required</behavior><field>Email__c</field></layoutItems>
            <layoutItems><behavior>Required</behavior><field>Department__c</field></layoutItems>
            <layoutItems><behavior>Required</behavior><field>Graduation_Year__c</field></layoutItems>
        </layoutColumns>
        <layoutColumns>
            <layoutItems><behavior>Required</behavior><field>CGPA__c</field></layoutItems>
            <layoutItems><behavior>Required</behavior><field>Placement_Status__c</field></layoutItems>
            <layoutItems><behavior>Readonly</behavior><field>Employability_Score__c</field></layoutItems>
        </layoutColumns>
        <style>TwoColumnsTopToBottom</style>
    </layoutSections>
    <layoutSections>
        <customLabel>true</customLabel>
        <detailHeading>true</detailHeading>
        <editHeading>true</editHeading>
        <label>Technical &amp; Career Portfolio</label>
        <layoutColumns>
            <layoutItems><behavior>Edit</behavior><field>Skills__c</field></layoutItems>
            <layoutItems><behavior>Edit</behavior><field>Certifications__c</field></layoutItems>
            <layoutItems><behavior>Edit</behavior><field>Certifications_Count__c</field></layoutItems>
        </layoutColumns>
        <layoutColumns>
            <layoutItems><behavior>Edit</behavior><field>Internship_Experience__c</field></layoutItems>
            <layoutItems><behavior>Edit</behavior><field>Internship_Experience_Months__c</field></layoutItems>
            <layoutItems><behavior>Edit</behavior><field>Projects_Completed__c</field></layoutItems>
        </layoutColumns>
        <style>TwoColumnsTopToBottom</style>
    </layoutSections>
    <layoutSections>
        <customLabel>false</customLabel>
        <detailHeading>true</detailHeading>
        <editHeading>true</editHeading>
        <label>System Information</label>
        <layoutColumns>
            <layoutItems><behavior>Readonly</behavior><field>CreatedById</field></layoutItems>
        </layoutColumns>
        <layoutColumns>
            <layoutItems><behavior>Readonly</behavior><field>LastModifiedById</field></layoutItems>
        </layoutColumns>
        <style>TwoColumnsTopToBottom</style>
    </layoutSections>
    <layoutSections>
        <customLabel>true</customLabel>
        <detailHeading>false</detailHeading>
        <editHeading>true</editHeading>
        <label>Custom Links</label>
        <layoutColumns/>
        <layoutColumns/>
        <layoutColumns/>
        <style>CustomLinks</style>
    </layoutSections>
    <relatedLists>
        <fields>NAME</fields>
        <fields>Job__c</fields>
        <fields>Application_Date__c</fields>
        <fields>Application_Status__c</fields>
        <fields>Eligibility_Status__c</fields>
        <relatedList>Application__c.Student__c</relatedList>
    </relatedLists>
    <showEmailCheckbox>false</showEmailCheckbox>
    <showHighlightsPanel>false</showHighlightsPanel>
    <showInteractionLogPanel>false</showInteractionLogPanel>
    <showRunAssignmentRulesCheckbox>false</showRunAssignmentRulesCheckbox>
    <showSubmitAndAttachButton>false</showSubmitAndAttachButton>
    <summaryLayout>
        <masterLabel>Student Record Summary</masterLabel>
        <sizeX>4</sizeX>
        <sizeY>0</sizeY>
        <summaryLayoutStyle>Default</summaryLayoutStyle>
    </summaryLayout>
</Layout>"""
write_layout("Student__c-Student Layout.layout-meta.xml", student_layout)

# ========================================================
# 2. COMPANY LAYOUT
# ========================================================
company_layout = """<?xml version="1.0" encoding="UTF-8"?>
<Layout xmlns="http://soap.sforce.com/2006/04/metadata">
    <excludeButtons>Submit</excludeButtons>
    <layoutSections>
        <customLabel>false</customLabel>
        <detailHeading>false</detailHeading>
        <editHeading>true</editHeading>
        <label>Information</label>
        <layoutColumns>
            <layoutItems><behavior>Required</behavior><field>Name</field></layoutItems>
            <layoutItems><behavior>Readonly</behavior><field>Company_ID__c</field></layoutItems>
            <layoutItems><behavior>Required</behavior><field>Industry__c</field></layoutItems>
            <layoutItems><behavior>Required</behavior><field>Location__c</field></layoutItems>
        </layoutColumns>
        <layoutColumns>
            <layoutItems><behavior>Edit</behavior><field>Company_Size__c</field></layoutItems>
            <layoutItems><behavior>Edit</behavior><field>Website__c</field></layoutItems>
            <layoutItems><behavior>Edit</behavior><field>Contact_Email__c</field></layoutItems>
            <layoutItems><behavior>Edit</behavior><field>HR_Contact_Name__c</field></layoutItems>
        </layoutColumns>
        <style>TwoColumnsTopToBottom</style>
    </layoutSections>
    <layoutSections>
        <customLabel>false</customLabel>
        <detailHeading>true</detailHeading>
        <editHeading>true</editHeading>
        <label>System Information</label>
        <layoutColumns>
            <layoutItems><behavior>Readonly</behavior><field>CreatedById</field></layoutItems>
        </layoutColumns>
        <layoutColumns>
            <layoutItems><behavior>Readonly</behavior><field>LastModifiedById</field></layoutItems>
        </layoutColumns>
        <style>TwoColumnsTopToBottom</style>
    </layoutSections>
    <layoutSections>
        <customLabel>true</customLabel>
        <detailHeading>false</detailHeading>
        <editHeading>true</editHeading>
        <label>Custom Links</label>
        <layoutColumns/>
        <layoutColumns/>
        <layoutColumns/>
        <style>CustomLinks</style>
    </layoutSections>
    <relatedLists>
        <fields>NAME</fields>
        <fields>Job_Code__c</fields>
        <fields>Minimum_CGPA__c</fields>
        <fields>Package_LPA__c</fields>
        <fields>Job_Location__c</fields>
        <fields>Job_Status__c</fields>
        <relatedList>Job__c.Company__c</relatedList>
    </relatedLists>
    <showEmailCheckbox>false</showEmailCheckbox>
    <showHighlightsPanel>false</showHighlightsPanel>
    <showInteractionLogPanel>false</showInteractionLogPanel>
    <showRunAssignmentRulesCheckbox>false</showRunAssignmentRulesCheckbox>
    <showSubmitAndAttachButton>false</showSubmitAndAttachButton>
</Layout>"""
write_layout("Company__c-Company Layout.layout-meta.xml", company_layout)

# ========================================================
# 3. JOB LAYOUT
# ========================================================
job_layout = """<?xml version="1.0" encoding="UTF-8"?>
<Layout xmlns="http://soap.sforce.com/2006/04/metadata">
    <excludeButtons>Submit</excludeButtons>
    <layoutSections>
        <customLabel>false</customLabel>
        <detailHeading>false</detailHeading>
        <editHeading>true</editHeading>
        <label>Information</label>
        <layoutColumns>
            <layoutItems><behavior>Required</behavior><field>Name</field></layoutItems>
            <layoutItems><behavior>Readonly</behavior><field>Job_Code__c</field></layoutItems>
            <layoutItems><behavior>Required</behavior><field>Company__c</field></layoutItems>
            <layoutItems><behavior>Required</behavior><field>Minimum_CGPA__c</field></layoutItems>
            <layoutItems><behavior>Required</behavior><field>Job_Status__c</field></layoutItems>
        </layoutColumns>
        <layoutColumns>
            <layoutItems><behavior>Required</behavior><field>Package__c</field></layoutItems>
            <layoutItems><behavior>Edit</behavior><field>Package_LPA__c</field></layoutItems>
            <layoutItems><behavior>Edit</behavior><field>Job_Location__c</field></layoutItems>
            <layoutItems><behavior>Edit</behavior><field>Openings_Count__c</field></layoutItems>
        </layoutColumns>
        <style>TwoColumnsTopToBottom</style>
    </layoutSections>
    <layoutSections>
        <customLabel>true</customLabel>
        <detailHeading>true</detailHeading>
        <editHeading>true</editHeading>
        <label>Requirements</label>
        <layoutColumns>
            <layoutItems><behavior>Edit</behavior><field>Required_Skills__c</field></layoutItems>
        </layoutColumns>
        <style>OneColumn</style>
    </layoutSections>
    <layoutSections>
        <customLabel>false</customLabel>
        <detailHeading>true</detailHeading>
        <editHeading>true</editHeading>
        <label>System Information</label>
        <layoutColumns>
            <layoutItems><behavior>Readonly</behavior><field>CreatedById</field></layoutItems>
        </layoutColumns>
        <layoutColumns>
            <layoutItems><behavior>Readonly</behavior><field>LastModifiedById</field></layoutItems>
        </layoutColumns>
        <style>TwoColumnsTopToBottom</style>
    </layoutSections>
    <layoutSections>
        <customLabel>true</customLabel>
        <detailHeading>false</detailHeading>
        <editHeading>true</editHeading>
        <label>Custom Links</label>
        <layoutColumns/>
        <layoutColumns/>
        <layoutColumns/>
        <style>CustomLinks</style>
    </layoutSections>
    <relatedLists>
        <fields>NAME</fields>
        <fields>Student__c</fields>
        <fields>Application_Date__c</fields>
        <fields>Application_Status__c</fields>
        <fields>Eligibility_Status__c</fields>
        <relatedList>Application__c.Job__c</relatedList>
    </relatedLists>
    <showEmailCheckbox>false</showEmailCheckbox>
    <showHighlightsPanel>false</showHighlightsPanel>
    <showInteractionLogPanel>false</showInteractionLogPanel>
    <showRunAssignmentRulesCheckbox>false</showRunAssignmentRulesCheckbox>
    <showSubmitAndAttachButton>false</showSubmitAndAttachButton>
</Layout>"""
write_layout("Job__c-Job Layout.layout-meta.xml", job_layout)

# ========================================================
# 4. APPLICATION LAYOUT
# ========================================================
app_layout = """<?xml version="1.0" encoding="UTF-8"?>
<Layout xmlns="http://soap.sforce.com/2006/04/metadata">
    <excludeButtons>Submit</excludeButtons>
    <layoutSections>
        <customLabel>false</customLabel>
        <detailHeading>false</detailHeading>
        <editHeading>true</editHeading>
        <label>Information</label>
        <layoutColumns>
            <layoutItems><behavior>Readonly</behavior><field>Name</field></layoutItems>
            <layoutItems><behavior>Required</behavior><field>Student__c</field></layoutItems>
            <layoutItems><behavior>Required</behavior><field>Job__c</field></layoutItems>
        </layoutColumns>
        <layoutColumns>
            <layoutItems><behavior>Required</behavior><field>Application_Date__c</field></layoutItems>
            <layoutItems><behavior>Required</behavior><field>Application_Status__c</field></layoutItems>
            <layoutItems><behavior>Readonly</behavior><field>Eligibility_Status__c</field></layoutItems>
        </layoutColumns>
        <style>TwoColumnsTopToBottom</style>
    </layoutSections>
    <layoutSections>
        <customLabel>false</customLabel>
        <detailHeading>true</detailHeading>
        <editHeading>true</editHeading>
        <label>System Information</label>
        <layoutColumns>
            <layoutItems><behavior>Readonly</behavior><field>CreatedById</field></layoutItems>
        </layoutColumns>
        <layoutColumns>
            <layoutItems><behavior>Readonly</behavior><field>LastModifiedById</field></layoutItems>
        </layoutColumns>
        <style>TwoColumnsTopToBottom</style>
    </layoutSections>
    <layoutSections>
        <customLabel>true</customLabel>
        <detailHeading>false</detailHeading>
        <editHeading>true</editHeading>
        <label>Custom Links</label>
        <layoutColumns/>
        <layoutColumns/>
        <layoutColumns/>
        <style>CustomLinks</style>
    </layoutSections>
    <relatedLists>
        <fields>NAME</fields>
        <fields>Interview_Date__c</fields>
        <fields>Interview_Round__c</fields>
        <fields>Result__c</fields>
        <fields>Interviewer_Name__c</fields>
        <relatedList>Interview__c.Application__c</relatedList>
    </relatedLists>
    <showEmailCheckbox>false</showEmailCheckbox>
    <showHighlightsPanel>false</showHighlightsPanel>
    <showInteractionLogPanel>false</showInteractionLogPanel>
    <showRunAssignmentRulesCheckbox>false</showRunAssignmentRulesCheckbox>
    <showSubmitAndAttachButton>false</showSubmitAndAttachButton>
</Layout>"""
write_layout("Application__c-Application Layout.layout-meta.xml", app_layout)

# ========================================================
# 5. INTERVIEW LAYOUT
# ========================================================
int_layout = """<?xml version="1.0" encoding="UTF-8"?>
<Layout xmlns="http://soap.sforce.com/2006/04/metadata">
    <excludeButtons>Submit</excludeButtons>
    <layoutSections>
        <customLabel>false</customLabel>
        <detailHeading>false</detailHeading>
        <editHeading>true</editHeading>
        <label>Information</label>
        <layoutColumns>
            <layoutItems><behavior>Readonly</behavior><field>Name</field></layoutItems>
            <layoutItems><behavior>Required</behavior><field>Application__c</field></layoutItems>
            <layoutItems><behavior>Required</behavior><field>Interview_Round__c</field></layoutItems>
        </layoutColumns>
        <layoutColumns>
            <layoutItems><behavior>Required</behavior><field>Interview_Date__c</field></layoutItems>
            <layoutItems><behavior>Required</behavior><field>Result__c</field></layoutItems>
            <layoutItems><behavior>Edit</behavior><field>Interviewer_Name__c</field></layoutItems>
        </layoutColumns>
        <style>TwoColumnsTopToBottom</style>
    </layoutSections>
    <layoutSections>
        <customLabel>true</customLabel>
        <detailHeading>true</detailHeading>
        <editHeading>true</editHeading>
        <label>Evaluation Notes &amp; Feedback</label>
        <layoutColumns>
            <layoutItems><behavior>Edit</behavior><field>Feedback__c</field></layoutItems>
        </layoutColumns>
        <style>OneColumn</style>
    </layoutSections>
    <layoutSections>
        <customLabel>false</customLabel>
        <detailHeading>true</detailHeading>
        <editHeading>true</editHeading>
        <label>System Information</label>
        <layoutColumns>
            <layoutItems><behavior>Readonly</behavior><field>CreatedById</field></layoutItems>
        </layoutColumns>
        <layoutColumns>
            <layoutItems><behavior>Readonly</behavior><field>LastModifiedById</field></layoutItems>
        </layoutColumns>
        <style>TwoColumnsTopToBottom</style>
    </layoutSections>
    <layoutSections>
        <customLabel>true</customLabel>
        <detailHeading>false</detailHeading>
        <editHeading>true</editHeading>
        <label>Custom Links</label>
        <layoutColumns/>
        <layoutColumns/>
        <layoutColumns/>
        <style>CustomLinks</style>
    </layoutSections>
    <showEmailCheckbox>false</showEmailCheckbox>
    <showHighlightsPanel>false</showHighlightsPanel>
    <showInteractionLogPanel>false</showInteractionLogPanel>
    <showRunAssignmentRulesCheckbox>false</showRunAssignmentRulesCheckbox>
    <showSubmitAndAttachButton>false</showSubmitAndAttachButton>
</Layout>"""
write_layout("Interview__c-Interview Layout.layout-meta.xml", int_layout)

print("All 5 page layouts generated successfully.")
