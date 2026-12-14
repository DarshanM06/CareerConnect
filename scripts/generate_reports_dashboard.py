import os

BASE_DIR = r"c:\Users\Darshan\OneDrive\Desktop\CareerConnect\force-app\main\default"

def make_file(rel_path, content):
    full_path = os.path.join(BASE_DIR, rel_path)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    print(f"Created: {rel_path}")

# ==========================================
# 1. REPORT FOLDER & REPORTS
# ==========================================
report_folder = """<?xml version="1.0" encoding="UTF-8"?>
<ReportFolder xmlns="http://soap.sforce.com/2006/04/metadata">
    <folderShares>
        <accessLevel>Manage</accessLevel>
        <sharedTo>AllInternalUsers</sharedTo>
        <sharedToType>Organization</sharedToType>
    </folderShares>
    <name>CareerConnect Reports</name>
</ReportFolder>"""
make_file("reports/CareerConnect_Reports.reportFolder-meta.xml", report_folder)

# Report 1: Student Placement Status by Department
rep_students = """<?xml version="1.0" encoding="UTF-8"?>
<Report xmlns="http://soap.sforce.com/2006/04/metadata">
    <columns>
        <field>CUST_NAME</field>
    </columns>
    <columns>
        <field>Student__c.Student_ID__c</field>
    </columns>
    <columns>
        <field>Student__c.Email__c</field>
    </columns>
    <columns>
        <field>Student__c.CGPA__c</field>
    </columns>
    <columns>
        <aggregateTypes>Average</aggregateTypes>
        <field>Student__c.Employability_Score__c</field>
    </columns>
    <description>Summary of all registered students grouped by academic department and placement status, including average employability index.</description>
    <format>Summary</format>
    <groupingsDown>
        <dateGranularity>Day</dateGranularity>
        <field>Student__c.Department__c</field>
        <sortOrder>Asc</sortOrder>
    </groupingsDown>
    <groupingsDown>
        <dateGranularity>Day</dateGranularity>
        <field>Student__c.Placement_Status__c</field>
        <sortOrder>Asc</sortOrder>
    </groupingsDown>
    <name>Student Placement Status Report</name>
    <params>
        <name>co</name>
        <value>1</value>
    </params>
    <reportType>CustomEntity$Student__c</reportType>
    <scope>organization</scope>
    <showDetails>true</showDetails>
    <showGrandTotal>true</showGrandTotal>
    <showSubTotals>true</showSubTotals>
</Report>"""
make_file("reports/CareerConnect_Reports/Student_Placement_Status_Report.report-meta.xml", rep_students)

# Report 2: Applications by Company and Status
rep_apps = """<?xml version="1.0" encoding="UTF-8"?>
<Report xmlns="http://soap.sforce.com/2006/04/metadata">
    <columns>
        <field>CUST_NAME</field>
    </columns>
    <columns>
        <field>Application__c.Student__c</field>
    </columns>
    <columns>
        <field>Application__c.Job__c</field>
    </columns>
    <columns>
        <field>Application__c.Eligibility_Status__c</field>
    </columns>
    <columns>
        <field>Application__c.Application_Date__c</field>
    </columns>
    <description>Tracks total student candidate applications categorized by recruiting organization and application progress stage.</description>
    <format>Summary</format>
    <groupingsDown>
        <dateGranularity>Day</dateGranularity>
        <field>Application__c.Application_Status__c</field>
        <sortOrder>Asc</sortOrder>
    </groupingsDown>
    <name>Applications by Company and Status</name>
    <params>
        <name>co</name>
        <value>1</value>
    </params>
    <reportType>CustomEntity$Application__c</reportType>
    <scope>organization</scope>
    <showDetails>true</showDetails>
    <showGrandTotal>true</showGrandTotal>
    <showSubTotals>true</showSubTotals>
</Report>"""
make_file("reports/CareerConnect_Reports/Applications_by_Company_and_Status.report-meta.xml", rep_apps)

# Report 3: Employability Score Analysis
rep_employability = """<?xml version="1.0" encoding="UTF-8"?>
<Report xmlns="http://soap.sforce.com/2006/04/metadata">
    <columns>
        <field>CUST_NAME</field>
    </columns>
    <columns>
        <field>Student__c.CGPA__c</field>
    </columns>
    <columns>
        <field>Student__c.Projects_Completed__c</field>
    </columns>
    <columns>
        <field>Student__c.Certifications_Count__c</field>
    </columns>
    <columns>
        <field>Student__c.Internship_Experience_Months__c</field>
    </columns>
    <columns>
        <aggregateTypes>Average</aggregateTypes>
        <aggregateTypes>Maximum</aggregateTypes>
        <aggregateTypes>Minimum</aggregateTypes>
        <field>Student__c.Employability_Score__c</field>
    </columns>
    <description>Evaluates student employability score distributions across departments.</description>
    <format>Summary</format>
    <groupingsDown>
        <dateGranularity>Day</dateGranularity>
        <field>Student__c.Department__c</field>
        <sortOrder>Asc</sortOrder>
    </groupingsDown>
    <name>Employability Score Analysis</name>
    <params>
        <name>co</name>
        <value>1</value>
    </params>
    <reportType>CustomEntity$Student__c</reportType>
    <scope>organization</scope>
    <showDetails>true</showDetails>
    <showGrandTotal>true</showGrandTotal>
    <showSubTotals>true</showSubTotals>
</Report>"""
make_file("reports/CareerConnect_Reports/Employability_Score_Analysis.report-meta.xml", rep_employability)

# ==========================================
# 2. DASHBOARD FOLDER & DASHBOARD
# ==========================================
dash_folder = """<?xml version="1.0" encoding="UTF-8"?>
<DashboardFolder xmlns="http://soap.sforce.com/2006/04/metadata">
    <folderShares>
        <accessLevel>Manage</accessLevel>
        <sharedTo>AllInternalUsers</sharedTo>
        <sharedToType>Organization</sharedToType>
    </folderShares>
    <name>CareerConnect Dashboards</name>
</DashboardFolder>"""
make_file("dashboards/CareerConnect_Dashboards.dashboardFolder-meta.xml", dash_folder)

dash_meta = """<?xml version="1.0" encoding="UTF-8"?>
<Dashboard xmlns="http://soap.sforce.com/2006/04/metadata">
    <backgroundEndColor>#FFFFFF</backgroundEndColor>
    <backgroundFadeDirection>Diagonal</backgroundFadeDirection>
    <backgroundStartColor>#F4F6F9</backgroundStartColor>
    <chartTheme>Light</chartTheme>
    <colorPalette>Watermelon</colorPalette>
    <dashboardGridLayout>
        <dashboardGridComponents>
            <colSpan>3</colSpan>
            <columnIndex>0</columnIndex>
            <dashboardComponent>
                <autoselectColumnsFromReport>false</autoselectColumnsFromReport>
                <chartSummary><column>RowCount</column></chartSummary>
                <componentType>Metric</componentType>
                <header>Total Registered Students</header>
                <indicatorHighColor>#004B87</indicatorHighColor>
                <indicatorLowColor>#C23934</indicatorLowColor>
                <indicatorMiddleColor>#FFB75D</indicatorMiddleColor>
                <report>CareerConnect_Reports/Student_Placement_Status_Report</report>
            </dashboardComponent>
            <rowIndex>0</rowIndex>
            <rowSpan>4</rowSpan>
        </dashboardGridComponents>
        <dashboardGridComponents>
            <colSpan>3</colSpan>
            <columnIndex>3</columnIndex>
            <dashboardComponent>
                <autoselectColumnsFromReport>false</autoselectColumnsFromReport>
                <chartSummary><column>RowCount</column></chartSummary>
                <componentType>Metric</componentType>
                <header>Total Applications Submitted</header>
                <indicatorHighColor>#004B87</indicatorHighColor>
                <indicatorLowColor>#C23934</indicatorLowColor>
                <indicatorMiddleColor>#FFB75D</indicatorMiddleColor>
                <report>CareerConnect_Reports/Applications_by_Company_and_Status</report>
            </dashboardComponent>
            <rowIndex>0</rowIndex>
            <rowSpan>4</rowSpan>
        </dashboardGridComponents>
        <dashboardGridComponents>
            <colSpan>3</colSpan>
            <columnIndex>6</columnIndex>
            <dashboardComponent>
                <autoselectColumnsFromReport>false</autoselectColumnsFromReport>
                <chartSummary><aggregate>Average</aggregate><axisBinding>y</axisBinding><column>Student__c.Employability_Score__c</column></chartSummary>
                <componentType>Metric</componentType>
                <header>Average Employability Score</header>
                <indicatorHighColor>#0070D2</indicatorHighColor>
                <indicatorLowColor>#C23934</indicatorLowColor>
                <indicatorMiddleColor>#FFB75D</indicatorMiddleColor>
                <report>CareerConnect_Reports/Employability_Score_Analysis</report>
            </dashboardComponent>
            <rowIndex>0</rowIndex>
            <rowSpan>4</rowSpan>
        </dashboardGridComponents>
        <dashboardGridComponents>
            <colSpan>3</colSpan>
            <columnIndex>9</columnIndex>
            <dashboardComponent>
                <autoselectColumnsFromReport>false</autoselectColumnsFromReport>
                <chartSummary><column>RowCount</column></chartSummary>
                <componentType>Metric</componentType>
                <header>Applications in Pipeline</header>
                <report>CareerConnect_Reports/Applications_by_Company_and_Status</report>
            </dashboardComponent>
            <rowIndex>0</rowIndex>
            <rowSpan>4</rowSpan>
        </dashboardGridComponents>
        <dashboardGridComponents>
            <colSpan>6</colSpan>
            <columnIndex>0</columnIndex>
            <dashboardComponent>
                <autoselectColumnsFromReport>false</autoselectColumnsFromReport>
                <chartAxisRange>Auto</chartAxisRange>
                <chartSummary><column>RowCount</column></chartSummary>
                <componentType>Donut</componentType>
                <header>Applications by Status Stage</header>
                <legendPosition>Right</legendPosition>
                <report>CareerConnect_Reports/Applications_by_Company_and_Status</report>
                <showPercentage>true</showPercentage>
                <showTotal>true</showTotal>
                <showValues>true</showValues>
            </dashboardComponent>
            <rowIndex>4</rowIndex>
            <rowSpan>6</rowSpan>
        </dashboardGridComponents>
        <dashboardGridComponents>
            <colSpan>6</colSpan>
            <columnIndex>6</columnIndex>
            <dashboardComponent>
                <autoselectColumnsFromReport>false</autoselectColumnsFromReport>
                <chartAxisRange>Auto</chartAxisRange>
                <chartSummary><column>RowCount</column></chartSummary>
                <componentType>BarGrouped</componentType>
                <groupingColumn>Student__c.Department__c</groupingColumn>
                <groupingColumn>Student__c.Placement_Status__c</groupingColumn>
                <header>Department-Wise Placement Breakdown</header>
                <legendPosition>Right</legendPosition>
                <report>CareerConnect_Reports/Student_Placement_Status_Report</report>
                <showPercentage>false</showPercentage>
                <showValues>true</showValues>
            </dashboardComponent>
            <rowIndex>4</rowIndex>
            <rowSpan>6</rowSpan>
        </dashboardGridComponents>
        <dashboardGridComponents>
            <colSpan>12</colSpan>
            <columnIndex>0</columnIndex>
            <dashboardComponent>
                <autoselectColumnsFromReport>false</autoselectColumnsFromReport>
                <chartAxisRange>Auto</chartAxisRange>
                <chartSummary><aggregate>Average</aggregate><axisBinding>y</axisBinding><column>Student__c.Employability_Score__c</column></chartSummary>
                <componentType>Column</componentType>
                <groupingColumn>Student__c.Department__c</groupingColumn>
                <header>Average Employability Score by Academic Department</header>
                <legendPosition>Bottom</legendPosition>
                <report>CareerConnect_Reports/Employability_Score_Analysis</report>
                <showPercentage>false</showPercentage>
                <showValues>true</showValues>
            </dashboardComponent>
            <rowIndex>10</rowIndex>
            <rowSpan>6</rowSpan>
        </dashboardGridComponents>
        <numberOfColumns>12</numberOfColumns>
        <rowHeight>36</rowHeight>
    </dashboardGridLayout>
    <description>Executive placement intelligence dashboard for college administration, placement officers, and department heads.</description>
    <isGridLayout>true</isGridLayout>
    <textColor>#000000</textColor>
    <title>CareerConnect – Placement Intelligence Dashboard</title>
    <titleColor>#004B87</titleColor>
    <titleSize>14</titleSize>
</Dashboard>"""
make_file("dashboards/CareerConnect_Dashboards/CareerConnect_Placement_Intelligence_Dashboard.dashboard-meta.xml", dash_meta)

print("Reports and Dashboard metadata created successfully.")
