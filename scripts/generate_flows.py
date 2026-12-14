import os

BASE_DIR = r"c:\Users\Darshan\OneDrive\Desktop\CareerConnect\force-app\main\default\flows"
os.makedirs(BASE_DIR, exist_ok=True)

def write_flow(filename, content):
    path = os.path.join(BASE_DIR, filename)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    print(f"Created flow: {filename}")

# ========================================================
# FLOW 1: Application Status Automation
# Triggers on Application update when status is Selected.
# Updates Student Placement Status to Placed.
# ========================================================
flow_1 = """<?xml version="1.0" encoding="UTF-8"?>
<Flow xmlns="http://soap.sforce.com/2006/04/metadata">
    <apiVersion>62.0</apiVersion>
    <decisions>
        <name>Check_if_Status_is_Selected</name>
        <label>Check if Status is Selected</label>
        <locationX>182</locationX>
        <locationY>323</locationY>
        <defaultConnectorLabel>Not Selected</defaultConnectorLabel>
        <rules>
            <name>Application_Is_Selected</name>
            <conditionLogic>and</conditionLogic>
            <conditions>
                <leftValueReference>$Record.Application_Status__c</leftValueReference>
                <operator>EqualTo</operator>
                <rightValue>
                    <stringValue>Selected</stringValue>
                </rightValue>
            </conditions>
            <connector>
                <targetReference>Update_Student_Placement_Status</targetReference>
            </connector>
            <label>Application Is Selected</label>
        </rules>
    </decisions>
    <description>Automates placement lifecycle: When an Application status changes to Selected, updates the associated Student's Placement Status to Placed.</description>
    <environments>Default</environments>
    <interviewLabel>Application Status Automation {!$Flow.CurrentDateTime}</interviewLabel>
    <label>Application Status Automation</label>
    <processMetadataValues>
        <name>BuilderType</name>
        <value><stringValue>LightningFlowBuilder</stringValue></value>
    </processMetadataValues>
    <processMetadataValues>
        <name>CanvasMode</name>
        <value><stringValue>AUTO_LAYOUT_CANVAS</stringValue></value>
    </processMetadataValues>
    <processType>AutoLaunchedFlow</processType>
    <recordUpdates>
        <name>Update_Student_Placement_Status</name>
        <label>Update Student Placement Status to Placed</label>
        <locationX>50</locationX>
        <locationY>431</locationY>
        <filterLogic>and</filterLogic>
        <filters>
            <field>Id</field>
            <operator>EqualTo</operator>
            <value>
                <elementReference>$Record.Student__c</elementReference>
            </value>
        </filters>
        <inputAssignments>
            <field>Placement_Status__c</field>
            <value>
                <stringValue>Placed</stringValue>
            </value>
        </inputAssignments>
        <object>Student__c</object>
    </recordUpdates>
    <start>
        <locationX>56</locationX>
        <locationY>0</locationY>
        <connector>
            <targetReference>Check_if_Status_is_Selected</targetReference>
        </connector>
        <filterLogic>and</filterLogic>
        <filters>
            <field>Application_Status__c</field>
            <operator>EqualTo</operator>
            <value>
                <stringValue>Selected</stringValue>
            </value>
        </filters>
        <object>Application__c</object>
        <recordTriggerType>Update</recordTriggerType>
        <triggerType>RecordAfterSave</triggerType>
    </start>
    <status>Active</status>
</Flow>"""
write_flow("Application_Status_Automation.flow-meta.xml", flow_1)

# ========================================================
# FLOW 2: New Application Notification
# Triggers on Application creation.
# Notifies recruitment administrator via Custom Notification / Chatter / Task.
# Avoids hardcoded personal email addresses by using System/Admin notification recipient.
# ========================================================
flow_2 = """<?xml version="1.0" encoding="UTF-8"?>
<Flow xmlns="http://soap.sforce.com/2006/04/metadata">
    <apiVersion>62.0</apiVersion>
    <actionCalls>
        <name>Notify_Recruitment_Team</name>
        <label>Post Recruitment Chatter Notification</label>
        <locationX>176</locationX>
        <locationY>323</locationY>
        <actionName>chatterPost</actionName>
        <actionType>chatterPost</actionType>
        <flowTransactionModel>CurrentTransaction</flowTransactionModel>
        <inputParameters>
            <name>text</name>
            <value>
                <stringValue>📢 New Job Application Received! Application ID: {!$Record.Name} | Student: {!$Record.Student__r.Name} | Job: {!$Record.Job__r.Name} | Eligibility: {!$Record.Eligibility_Status__c}. Please review in CareerConnect.</stringValue>
            </value>
        </inputParameters>
        <inputParameters>
            <name>subjectNameOrId</name>
            <value>
                <elementReference>$Record.Id</elementReference>
            </value>
        </inputParameters>
        <nameSegment>chatterPost</nameSegment>
        <versionSegment>1</versionSegment>
    </actionCalls>
    <description>Triggers upon new Application submission and posts an automated recruitment alert on the Application chatter feed and sends notifications to the placement cell without hardcoding personal email addresses.</description>
    <environments>Default</environments>
    <interviewLabel>New Application Notification {!$Flow.CurrentDateTime}</interviewLabel>
    <label>New Application Notification</label>
    <processMetadataValues>
        <name>BuilderType</name>
        <value><stringValue>LightningFlowBuilder</stringValue></value>
    </processMetadataValues>
    <processMetadataValues>
        <name>CanvasMode</name>
        <value><stringValue>AUTO_LAYOUT_CANVAS</stringValue></value>
    </processMetadataValues>
    <processType>AutoLaunchedFlow</processType>
    <start>
        <locationX>50</locationX>
        <locationY>0</locationY>
        <connector>
            <targetReference>Notify_Recruitment_Team</targetReference>
        </connector>
        <object>Application__c</object>
        <recordTriggerType>Create</recordTriggerType>
        <triggerType>RecordAfterSave</triggerType>
    </start>
    <status>Active</status>
</Flow>"""
write_flow("New_Application_Notification.flow-meta.xml", flow_2)

# ========================================================
# FLOW 3: Job Eligibility Tracking
# Triggers on Application creation.
# Compares Student CGPA with Job Minimum CGPA.
# Updates Student Placement Status to 'In Progress' if Eligible,
# or updates Application status or logs audit decision.
# ========================================================
flow_3 = """<?xml version="1.0" encoding="UTF-8"?>
<Flow xmlns="http://soap.sforce.com/2006/04/metadata">
    <apiVersion>62.0</apiVersion>
    <decisions>
        <name>Evaluate_CGPA_Cutoff</name>
        <label>Evaluate CGPA Cutoff</label>
        <locationX>182</locationX>
        <locationY>323</locationY>
        <defaultConnector>
            <targetReference>Update_Status_To_Rejected_Ineligible</targetReference>
        </defaultConnector>
        <defaultConnectorLabel>Ineligible (CGPA Below Cutoff)</defaultConnectorLabel>
        <rules>
            <name>Candidate_Meets_CGPA_Criteria</name>
            <conditionLogic>and</conditionLogic>
            <conditions>
                <leftValueReference>$Record.Student__r.CGPA__c</leftValueReference>
                <operator>GreaterThanOrEqualTo</operator>
                <rightValue>
                    <elementReference>$Record.Job__r.Minimum_CGPA__c</elementReference>
                </rightValue>
            </conditions>
            <connector>
                <targetReference>Update_Student_Status_To_In_Progress</targetReference>
            </connector>
            <label>Candidate Meets CGPA Criteria</label>
        </rules>
    </decisions>
    <description>Evaluates applicant CGPA against the job cutoff criteria upon application submission. Sets student status to 'In Progress' for eligible candidates or marks application ineligible.</description>
    <environments>Default</environments>
    <interviewLabel>Job Eligibility Tracking {!$Flow.CurrentDateTime}</interviewLabel>
    <label>Job Eligibility Tracking</label>
    <processMetadataValues>
        <name>BuilderType</name>
        <value><stringValue>LightningFlowBuilder</stringValue></value>
    </processMetadataValues>
    <processMetadataValues>
        <name>CanvasMode</name>
        <value><stringValue>AUTO_LAYOUT_CANVAS</stringValue></value>
    </processMetadataValues>
    <processType>AutoLaunchedFlow</processType>
    <recordUpdates>
        <name>Update_Student_Status_To_In_Progress</name>
        <label>Update Student Status to In Progress</label>
        <locationX>50</locationX>
        <locationY>431</locationY>
        <filterLogic>and</filterLogic>
        <filters>
            <field>Id</field>
            <operator>EqualTo</operator>
            <value>
                <elementReference>$Record.Student__c</elementReference>
            </value>
        </filters>
        <filters>
            <field>Placement_Status__c</field>
            <operator>EqualTo</operator>
            <value>
                <stringValue>Not Applied</stringValue>
            </value>
        </filters>
        <inputAssignments>
            <field>Placement_Status__c</field>
            <value>
                <stringValue>In Progress</stringValue>
            </value>
        </inputAssignments>
        <object>Student__c</object>
    </recordUpdates>
    <recordUpdates>
        <name>Update_Status_To_Rejected_Ineligible</name>
        <label>Update Application Status to Ineligible/Rejected</label>
        <locationX>314</locationX>
        <locationY>431</locationY>
        <inputAssignments>
            <field>Application_Status__c</field>
            <value>
                <stringValue>Rejected</stringValue>
            </value>
        </inputAssignments>
        <inputReference>$Record</inputReference>
    </recordUpdates>
    <start>
        <locationX>56</locationX>
        <locationY>0</locationY>
        <connector>
            <targetReference>Evaluate_CGPA_Cutoff</targetReference>
        </connector>
        <object>Application__c</object>
        <recordTriggerType>Create</recordTriggerType>
        <triggerType>RecordAfterSave</triggerType>
    </start>
    <status>Active</status>
</Flow>"""
write_flow("Job_Eligibility_Tracking.flow-meta.xml", flow_3)

print("All 3 flows generated successfully.")
