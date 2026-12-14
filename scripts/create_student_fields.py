import os

BASE_DIR = r"c:\Users\Darshan\OneDrive\Desktop\CareerConnect\force-app\main\default"

def make_file(rel_path, content):
    full_path = os.path.join(BASE_DIR, rel_path)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    print(f"Created: {rel_path}")

# ==========================================
# 1. STUDENT__C FIELDS
# ==========================================
student_fields = {
    "Email__c": """<?xml version="1.0" encoding="UTF-8"?>
<CustomField xmlns="http://soap.sforce.com/2006/04/metadata">
    <fullName>Email__c</fullName>
    <externalId>false</externalId>
    <label>Email</label>
    <required>true</required>
    <trackHistory>true</trackHistory>
    <type>Email</type>
    <unique>true</unique>
</CustomField>""",

    "Department__c": """<?xml version="1.0" encoding="UTF-8"?>
<CustomField xmlns="http://soap.sforce.com/2006/04/metadata">
    <fullName>Department__c</fullName>
    <description>Academic Department of the Student</description>
    <externalId>false</externalId>
    <label>Department</label>
    <required>true</required>
    <trackHistory>false</trackHistory>
    <type>Picklist</type>
    <valueSet>
        <restricted>true</restricted>
        <valueSetDefinition>
            <sorted>false</sorted>
            <value><fullName>Computer Science &amp; Engineering</fullName><default>false</default><label>Computer Science &amp; Engineering</label></value>
            <value><fullName>Information Technology</fullName><default>false</default><label>Information Technology</label></value>
            <value><fullName>Electronics &amp; Communication</fullName><default>false</default><label>Electronics &amp; Communication</label></value>
            <value><fullName>Mechanical Engineering</fullName><default>false</default><label>Mechanical Engineering</label></value>
            <value><fullName>Electrical &amp; Electronics</fullName><default>false</default><label>Electrical &amp; Electronics</label></value>
            <value><fullName>Civil Engineering</fullName><default>false</default><label>Civil Engineering</label></value>
        </valueSetDefinition>
    </valueSet>
</CustomField>""",

    "CGPA__c": """<?xml version="1.0" encoding="UTF-8"?>
<CustomField xmlns="http://soap.sforce.com/2006/04/metadata">
    <fullName>CGPA__c</fullName>
    <description>Cumulative Grade Point Average out of 10.0</description>
    <externalId>false</externalId>
    <inlineHelpText>Enter CGPA on a scale of 0.00 to 10.00</inlineHelpText>
    <label>CGPA</label>
    <precision>4</precision>
    <required>true</required>
    <scale>2</scale>
    <trackHistory>true</trackHistory>
    <type>Number</type>
    <unique>false</unique>
</CustomField>""",

    "Skills__c": """<?xml version="1.0" encoding="UTF-8"?>
<CustomField xmlns="http://soap.sforce.com/2006/04/metadata">
    <fullName>Skills__c</fullName>
    <description>Core technical skills and proficiencies</description>
    <externalId>false</externalId>
    <inlineHelpText>List primary skills e.g., Java, Python, Salesforce, Apex, SQL, React</inlineHelpText>
    <label>Skills</label>
    <length>1000</length>
    <type>LongTextArea</type>
    <visibleLines>4</visibleLines>
</CustomField>""",

    "Graduation_Year__c": """<?xml version="1.0" encoding="UTF-8"?>
<CustomField xmlns="http://soap.sforce.com/2006/04/metadata">
    <fullName>Graduation_Year__c</fullName>
    <externalId>false</externalId>
    <label>Graduation Year</label>
    <precision>4</precision>
    <required>true</required>
    <scale>0</scale>
    <trackHistory>false</trackHistory>
    <type>Number</type>
    <unique>false</unique>
</CustomField>""",

    "Certifications__c": """<?xml version="1.0" encoding="UTF-8"?>
<CustomField xmlns="http://soap.sforce.com/2006/04/metadata">
    <fullName>Certifications__c</fullName>
    <description>Details of industry certifications achieved</description>
    <externalId>false</externalId>
    <inlineHelpText>e.g., Salesforce Certified Associate, AWS Cloud Practitioner, Java SE Programmer</inlineHelpText>
    <label>Certifications</label>
    <length>1000</length>
    <type>LongTextArea</type>
    <visibleLines>3</visibleLines>
</CustomField>""",

    "Certifications_Count__c": """<?xml version="1.0" encoding="UTF-8"?>
<CustomField xmlns="http://soap.sforce.com/2006/04/metadata">
    <fullName>Certifications_Count__c</fullName>
    <defaultValue>0</defaultValue>
    <description>Total number of verified industry certifications completed</description>
    <externalId>false</externalId>
    <label>Certifications Count</label>
    <precision>2</precision>
    <required>false</required>
    <scale>0</scale>
    <trackHistory>false</trackHistory>
    <type>Number</type>
    <unique>false</unique>
</CustomField>""",

    "Internship_Experience__c": """<?xml version="1.0" encoding="UTF-8"?>
<CustomField xmlns="http://soap.sforce.com/2006/04/metadata">
    <fullName>Internship_Experience__c</fullName>
    <description>Indicates whether student has completed industry internships</description>
    <externalId>false</externalId>
    <label>Internship Experience</label>
    <required>false</required>
    <trackHistory>false</trackHistory>
    <type>Picklist</type>
    <valueSet>
        <restricted>true</restricted>
        <valueSetDefinition>
            <sorted>false</sorted>
            <value><fullName>No</fullName><default>true</default><label>No</label></value>
            <value><fullName>Yes</fullName><default>false</default><label>Yes</label></value>
        </valueSetDefinition>
    </valueSet>
</CustomField>""",

    "Internship_Experience_Months__c": """<?xml version="1.0" encoding="UTF-8"?>
<CustomField xmlns="http://soap.sforce.com/2006/04/metadata">
    <fullName>Internship_Experience_Months__c</fullName>
    <defaultValue>0</defaultValue>
    <description>Total duration of internships completed in months</description>
    <externalId>false</externalId>
    <label>Internship Experience (Months)</label>
    <precision>3</precision>
    <required>false</required>
    <scale>0</scale>
    <trackHistory>false</trackHistory>
    <type>Number</type>
    <unique>false</unique>
</CustomField>""",

    "Projects_Completed__c": """<?xml version="1.0" encoding="UTF-8"?>
<CustomField xmlns="http://soap.sforce.com/2006/04/metadata">
    <fullName>Projects_Completed__c</fullName>
    <defaultValue>0</defaultValue>
    <description>Number of capstone, academic, or industry projects completed</description>
    <externalId>false</externalId>
    <label>Projects Completed</label>
    <precision>3</precision>
    <required>false</required>
    <scale>0</scale>
    <trackHistory>false</trackHistory>
    <type>Number</type>
    <unique>false</unique>
</CustomField>""",

    "Employability_Score__c": """<?xml version="1.0" encoding="UTF-8"?>
<CustomField xmlns="http://soap.sforce.com/2006/04/metadata">
    <fullName>Employability_Score__c</fullName>
    <description>Illustrative 100-point composite employability index: Academic (40 pts) + Internships (20 pts) + Certifications (20 pts) + Projects (20 pts). Designed with BLANKVALUE guards against null fields.</description>
    <externalId>false</externalId>
    <formula>(
  /* 1. Academic Performance (Max 40 points) */
  (MIN(10, MAX(0, BLANKVALUE(CGPA__c, 0))) / 10.0) * 40
)
+
(
  /* 2. Internship Experience (Max 20 points) */
  IF(BLANKVALUE(Internship_Experience_Months__c, 0) >= 6, 20,
    IF(BLANKVALUE(Internship_Experience_Months__c, 0) >= 3, 15,
      IF(BLANKVALUE(Internship_Experience_Months__c, 0) >= 1, 10,
        IF(ISPICKVAL(Internship_Experience__c, "Yes"), 10, 0)
      )
    )
  )
)
+
(
  /* 3. Certifications (Max 20 points - 10 pts per certification up to 2) */
  MIN(20, BLANKVALUE(Certifications_Count__c, 0) * 10)
)
+
(
  /* 4. Projects Completed (Max 20 points - 5 pts per project up to 4) */
  MIN(20, BLANKVALUE(Projects_Completed__c, 0) * 5)
)</formula>
    <formulaTreatBlanksAs>BlankAsZero</formulaTreatBlanksAs>
    <inlineHelpText>Composite benchmark score out of 100 calculated from Academics, Internships, Certifications, and Projects.</inlineHelpText>
    <label>Employability Score</label>
    <precision>18</precision>
    <required>false</required>
    <scale>2</scale>
    <trackHistory>false</trackHistory>
    <type>Number</type>
    <unique>false</unique>
</CustomField>""",

    "Placement_Status__c": """<?xml version="1.0" encoding="UTF-8"?>
<CustomField xmlns="http://soap.sforce.com/2006/04/metadata">
    <fullName>Placement_Status__c</fullName>
    <description>Current placement tracking lifecycle status</description>
    <externalId>false</externalId>
    <label>Placement Status</label>
    <required>true</required>
    <trackHistory>true</trackHistory>
    <type>Picklist</type>
    <valueSet>
        <restricted>true</restricted>
        <valueSetDefinition>
            <sorted>false</sorted>
            <value><fullName>Not Applied</fullName><default>true</default><label>Not Applied</label></value>
            <value><fullName>In Progress</fullName><default>false</default><label>In Progress</label></value>
            <value><fullName>Placed</fullName><default>false</default><label>Placed</label></value>
            <value><fullName>Opted Out</fullName><default>false</default><label>Opted Out</label></value>
        </valueSetDefinition>
    </valueSet>
</CustomField>"""
}

for fname, content in student_fields.items():
    make_file(f"objects/Student__c/fields/{fname}.field-meta.xml", content)

print("Student fields completed.")
