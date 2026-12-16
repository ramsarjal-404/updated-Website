# Lepide knowledgebase: product documentation

Source: the Lepide website. Each section below is one page.

---

PAGE: Active Directory Advanced Configuration Guide
FILE: kb-active-directory-advanced-configuration-guide.html

# Active Directory Advanced Configuration Guide
## On this page
- 1. Introduction
- 2. Add an Active Directory Component with Advanced Configuration
- 3. Advanced Domain Configuration Options
## 1. Introduction
The Lepide Data Security Platform provides a comprehensive way to provide visibility across Active Directory, Group Policy, Exchange on-premises, M365, SharePoint, SQL Server, Windows File Server, NetApp Filer, and every platform which can provide an integration with Syslogs and RestAPI.
This guide takes you through the process of advanced configuration of the Lepide Data Security Platform for Active Directory. For information on installation, please see Prerequisites - Lepide Data Security Platform . For information on standard configuration and prerequisites of Active Directory please refer to the Configuration Steps - Active Directory .
## 2. Add an Active Directory Component with Advanced Configuration
This guide will take you through the steps to add an Active Directory, Group Policy and Exchange Server component to the solution using advanced configuration.
NOTE: Before continuing, ensure that the Prerequisites - Lepide Data Security Platform to audit the domain are met
Component Management Window
From the Component Management window, click on the icon which says Active Directory, Group Policy & Exchange to add this component to the solution.
A wizard will start with two configuration options available for adding a component. These are:
- Express Configuration : Add component with minimal recommended settings.
- Advanced Configuration : Add component with customizable advanced settings.
Configuration Wizard
- Select Advanced Configuration and click Next .
This takes you to the Domain Credentials dialog box.
### 2.1 Domain Credentials
In this section, you will provide details of the component to be added.
Add the Domain Credentials
- Domain Name or IP: Enter the domain name or its IP Address. Click to let the solution discover the current domain in which it is installed. This will auto-fill the domain name in the text box.
- Username: Enter the username in the format Username@domain.com . Ensure that you provide the complete username with the domain name.
- Password: Enter the correct password for the selected user.
- Without Agent: In this approach. there is no need to install agents on the Domain Controllers. The auditing will be done completely agentless by making real time connections to the Domain Controllers. The least privilege configuration needs to use this approach as the agent can’t be installed with least privilege account.
NOTE: If you are configuring with least privileges, please select Without Agent .
- When the domain controllers are placed in different geographical locations which have slow network connections.
- When the event log retention size is smaller than 1 GB on the DCs.
Click Next once you have provided all the details for the Domain Credentials dialog box.
If native auditing is not enabled at the domain level by default, the following dialog box appears:
Configure Auditing
The user account will need at least Schema Admin permission to enable the auditing automatically. You can temporarily elevate the permissions of the user account to Schema Admins and then click Yes , to enable the auditing automatically.
Or you can click No , if you wish to do it later manually with the help of our Enable Auditing Manually Guide .
Click Yes, Software can make required changes (only if the permission of the user account is elevated to Schema Admins)
The following dialog box will be displayed:
Enable Auditing
Server Name or IP : Enter either the IP Address or Name of any domain controller (PDC preferred)
Then select any of the following options:
- Create New GPO (Recommended): Select this to create a new Group Policy Object . Once selected, you need to provide the name of new Group Policy to be created.
Click OK to create a new Group Policy at the domain to enable the auditing.
- Select GPO: This option lets you select a Group Policy Object to enable auditing. Select this option to enable the adjoining section.
Creating a New Group Policy
Select a Group Policy Object
Perform the following steps to select an existing Group Policy:
- If a Group Policy is not listed here, you can click to rescan the domain for an updated set of Group Policies.
- You cannot select Default Domain Controller Group Policy or Default Domain Group Policy to enable the auditing using Lepide Data Security Platform. If you try to do this, the following error message will appear on the screen:
Error message while Enabling Auditing at Default Domain Controller Policy
- Select a custom Group Policy created at the Domain Level or Domain Controller Level upon which the auditing setting must be applied.
- Make sure to check the Create a backup of selected Group Policy Object before enable auditing box if you are enabling the auditing on an existing Group Policy. This backup allows you to restore the previous default Domain Controller Policy if any issue persists after enabling the auditing.
- To avoid such an issue, create a new Domain Controller Policy to enable the auditing.
- Click OK . The software tries to enable the auditing and create the backup of the selected group policy on the server in the %systemdrive%\Windows\Lepide\GPOBKP_24-01-2022 18_13_35\ folder. Here, 24-01-2022 will be replaced with the date and 18_13_35 will be replaced with the time when you have clicked OK to enable auditing on the selected policy.
- If you face any issue in future, you can use this backup to restore the policy to an earlier state. Refer to Section 3.6 of this document to restore the group policy.
- You will need to wait a short time until the auditing is enabled.
If there is a problem enabling the audit, you may receive the following or another error message:
Error Message
In the case of the above error or a different problem, you will have to enable the auditing settings manually on the Windows Server.
In this case, please select No from the next dialog box and proceed further.
Please refer to the Enable Auditing Manually Guide for information on enabling the auditing settings manually.
Once auditing is enabled, the solution displays the next step to configure the auditing.
### 2.2 Advanced Domain Configuration
Advanced Domain Configuration
All domain controllers in the domain will be listed here. You can select which modules are required:
#### 2.2.1 Enable Auditing
Check or uncheck the following options to enable or disable auditing, backup snapshots and Health Monitoring.
Audit Active Directory: | Enable/disable the Auditing of Active Directory.
Audit Group Policy: | Enable/disable the Auditing of Group Policy Objects.
Audit Exchange Server: | Enable/disable the Auditing of Exchange On-Premises.
Non-owner Mailbox Auditing: | Enable/disable the mailbox access auditing of non-owners, delegated users, administrators, and owners themselves.
Health Monitoring: | Enable/disable the Health Monitoring of Active Directory and Exchange Servers.
Active Directory Backup: | Enable/disable the backup snapshot feature to create snapshots of Active Directory.
Group Policy Backup: | Enable/disable the backup snapshot feature to create snapshots of Group Policy Objects.
#### 2.2.2 Options for Domain Controllers:
Each domain controller will have the following options. Check or uncheck these options to enable or disable features and install or uninstall their corresponding agents for the target domain controller.
Change Auditing: | · Check this to enable Change Auditing for a domain controller and install its corresponding agent. Auditing agents will not be installed in the agentless auditing mode.
Health Monitoring: | · Check this to enable Health Monitoring for the Active Directory and Exchange component.
Non-Owner Mailbox Auditing: | · Check this to enable Non-Owner Mailbox Access Auditing and to install the agent on the selected Exchange Server.
The following options are unchecked by default:
- Active Directory Backup
- Group Policy Backup
- Health Monitoring
- Non-Owner Mailbox Auditing
- Active Directory Cleaner
- User Password Expiration Reminder
These options need to be checked to enable them. All these options have been selected in this example:
Configuring Advanced Domain Auditing Options
Further configuration options:
- Click of Non-Owner Mailbox Auditing to configure the auditing options of Exchange Mailbox Accesses for both owner and non-owner users. Please refer to the Configure Mailbox Access Auditing Guide for more information.
- Click for Active Directory Cleaner to configure its options. Click for more .
- Click for User Password Expiration Reminder to configure its options. Click for more .
- Click for Active Directory Backup to configure its options. Refer to Section 3.1of this document for further information.
- Click Next to continue.
### 2.3 IP Settings
IP Settings
Please verify the IP Addresses resolved by the solution in this wizard.
If the field is blank or IP Address is wrong, double click the cell containing IP Address to make this field editable. Enter the correct IP Address and press ENTER.
You can also select the preferred domain controller, to which the calls related to backup snapshots will be sent. The selected domain controller should be located nearby to the application server, so that the actions related to these calls can be performed first. You can also select a domain controller which is comparatively idle or has lesser load.
If there is a long list of domain controllers, then you can use the top filtration row to filter for the required domain controllers that have to be modified.
The following image shows an example:
List of Domain Controllers
When finished, click Next to continue.
### 2.4 Database Settings
In this step, you need to provide the details of SQL Server and database that will be used to store the audit data. The solution lets you connect both to a locally hosted or a networked SQL Server.
Database Settings
Provide the SQL Server username and password to allow the solution to access SQL using these credentials.
NOTE: Here, the selected user should have dbcreator role in SQL Server.
Provide the database name where the Lepide Data Security Platform will store the auditing logs.
NOTE : Lepide Data Security Platform connects to a database created by the solution itself. The solution alerts when you try to use an existing database.
If you are using the solution for the first time, you can provide a name for the new database that will be created by the solution. In the case of reinstallation, you can use a database created earlier by the solution.
You must test the connection between the solution and the selected SQL Server. This helps to authenticate the database connection.
Click Test Connection.
Test Connection is Successful
It displays either an error if failed to connect or the following message confirming the successful connection.
#### 2.4.1 Move Backup Snapshot Data
You can modify the path of both Reference Backup and Complete Backup. If you are modifying their paths, then you can use the Move Data utility to move the backup from the previous location to the new location.
Follow the steps below to modify the path of the Reference Backup or Complete Backup.
- From the Database Settings dialog box, click the icon (under Backup Settings) to access the following dialog box to select the new folder to save the Active Directory or Group Policy Backup:
Dialog Box to Select the Folder
- Select a folder and click OK . You will return to the Database Settings dialog box which now shows the newly selected folder in the Data Path box
Sample Path of New Backup Location
- Click Apply . This starts the Move Data Wizard which provides the steps to move the backup data from the old location to the newly selected location.
Utility to Move the Backup Data
- Click Next . It starts to move the data.
Once the backup data is moved successfully, the following message box appears on the screen:
Data has been Moved Successfully
- Click OK .
### 2.5 Organizational Unit Settings
In this step, you can select the Organizational Units that you wish to audit.
Organizational Unit Settings
Use the Audit drop-down menu to select any of the following options:
- All Organizational Units: Select this option to audit all Organizational Units. By default, the Audit All Organizational Units option is selected. If you wish to audit all Organizational Units click Next to proceed.
- Only selected Organizational Units: Select this option to point the solution to audit specific OUs instead of all OUs in the domain. Select the OUs from the list and then move them to the right section and then press Next.
Adding the required Organizational Units
The selected OUs will be listed in the table . Click Next to continue.
### 2.6 Object Classes and other Settings
In this step, you can select the Object Classes that you wish to audit:
Object Classes and Other Settings
By default, the Audit All Object Classes option is selected. If you want to audit specific object classes, then you can select those manually. This section is divided into two parts:
- All Object Classes : Select this option to audit all Object Classes of both Active Directory and Exchange Server.
- Only selected Classes : Select this option to audit only the specific Object Classes of Active Directory and Exchange Server.
- CRLDistributionPoint
- CrossRef
- CrossRefContainer
- DnsNode
- InfrastructureUpdate
- LinkTrackOMTEntry
- LinkTrackVolEntry
- MSMQConfiguration
- NTFRSMember
- PrintQueue
- RIDManager
- Secret
- ServiceConnectionPoint
- Audit Successful Logon/Logoff: Select this option to audit all logon/logoff attempts. These events will not be collected until this module is configured from the icon.
Refer to the Enable logon/logoff monitoring guide for more information.
## 3. Advanced Domain Configuration Options
### 3.1 Active Directory and Group Policy Object Backup
The Active Directory Backup option is available while adding a domain or modifying an already added domain. This can be found in Advanced Domain Configuration screen:
Active Directory Backup Option
Monthly Schedule to Capture Backup of State of Objects
- Select the Daily , Weekly , or Monthly option from the dialog box. You can customize the time in Daily settings. Upon selecting Weekly at , you can specify the days on which backup snapshots will be captured.
- If the Monthly at option is selected, you can specify the time and day options. Click OK to apply the settings.
### 3.2 Health Monitoring
Check the box to enable Health Monitoring. To view the health monitoring dashboard, click on the
### 3.3 Non-Owner Mailbox Auditing
Please refer to the Configure Mailbox Auditing Guide for further information on how to configure this.
### 3.4 Active Directory Cleaner
Please refer to the Active Directory Cleaner Guide for further information on how to configure this. Click here .
### 3.5 User Password Expiration Reminder
Please refer to the User Password Expiration Reminder Guide for further information on how to configure this. Click here .
### 3.6 Restore Backed up Group Policy
While enabling the auditing, Lepide Data Security Platform lets you select an existing Group Policy or create a new one. If you are selecting an existing Group Policy, the solution allows you to take its backup. For further information see Section 2.2 page 12 of this guide.
The backup is created on the server in the %systemdrive%\Windows\Lepide\GPOBKP_24-01-2017 18_13_35\ folder. Here, 24-01-2022 will be replaced with the date and 18_13_35 will be replaced with the time when you have clicked OK to enable auditing on the selected policy.
You can perform the following steps to restore the Group Policy using this backup to restore to its earlier state before enabling the auditing.
- Go to Start → Administrative Tools → Group Policy Management Console to access its console.
- In the left panel of Group Policy Management Console , browse to Forest → www.domain.com .
Option to Manage the Group Policy Backups
- Right click on Group Policy Objects node and click Manage Backups option.
- The Manage Backups dialog box appears on the screen:
Manage the Backups of Group Policies
- Click Browse and open the %systemdrive%\Windows\Lepide folder.
- Now select GPOBKP_* folder of that date and time when you have selected to create the backup while enabling the auditing.
- Click OK. . It takes you back to Manage Backups dialog box that shows the Group Policy from the selected backup.
- Click Restore to restore this backup.
### 37 Archive Database Settings
Please refer to our Data Retention Configuration Guide for information on how to set up the archiving process.
## More in Using the Platform
- Web Console User Guide
- Lepide AI User Guide
- e Discovery User Guide
- Using Lepide Reports
- Upgrading and Reinstalling the Lepide Data Security Platform
- How to Configure Threat Detection Workflows
- How to Report on Stale Data
- How to Secure Copilot using Lepide

---

PAGE: Active Directory Cleaner
FILE: kb-active-directory-cleaner.html

# Active Directory Cleaner
## On this page
- 1. Introduction
- 2. Permissions Requirement
- 3. Configuring the Active Directory Cleaner
## 1. Introduction
The Active Directory Cleaner enables you to configure alerts and remedial actions for inactive users. It can be configured while adding a domain or modifying an existing domain.
## 2. Permissions Requirement
- The minimum permission is Read to allow the user to see Active Directory Cleaner Reports and get notifications.
- By having Full Control permission, Active Directory Cleaner will be able to perform actions on inactive accounts for example, Set Password, Move to OU, Disable and Delete.
## 3. Configuring the Active Directory Cleaner
The Active Directory Cleaner option is found in Advanced Domain Configuration.
To display the Advanced Domain Configuration screen:
- Click the Settings icon
- Click on the Active Directory Component and the following screen will be displayed:
Active Directory Settings
- Click Properties (found on the right-hand side of the screen)
The Domain Credentials dialog box is displayed:
Domain Credentials
- Choose Advanced Domain Configuration (from the left-hand list of options) and the Advanced Domain Configuration dialog box is displayed:
Advanced Domain Configuration
- Check the Active Directory Cleaner option to enable it
- Once enabled, click the adjacent icon to open the Active Directory Cleaner settings dialog box.
### 3.1 Active Directory Cleaner Settings
Here you can configure settings to send notifications to inactive accounts and set up cleanup actions.
Active Directory Cleaner Settings
- Click the Advanced Server Settings link (top right of the dialog box) to select the domain controllers for which you want to enable the Active Directory Cleaner:
Select Domain Controllers
- Check the domain controllers where you want to enable the cleanup feature. Uncheck the domain controllers where this feature is not required.
- Click OK to apply the settings. It takes you back to the Active Directory Cleaner Settings dialog box.
- Organizational Unit : You need to select the Organizational Units (OU’s) for which the alerts will be generated. You can select All to select all Organizational Units.
Option to select Organizational Unit
Select the Organizational Units
- Check the boxes of Organizational Units to enable the cleanup for them. Uncheck the OUs where this feature is not required.
- Click OK to apply the settings.
It takes you back to the Active Directory Cleaner Settings dialog box:
- Set Time : Select the time at which either the action is to be performed, or the notification email sent.
- Sender's Email Account : Select the email account from which you want to send the alert emails. The added email accounts of Message Delivery Settings will be listed here in the drop-down menu. You can also click the icon to add another account.
- Recipient Email Address: Enter the email addresses of the recipients to which you want to send the notifications about the inactive accounts, their inactive period, and actions taken on inactive accounts.
- Select Action Template : An Action Template allows you to perform actions such as random password setting, disabling accounts, moving accounts to a particular OU, and deleting accounts, after a specified number of days. You can also set notifications to inform the Administrator when the application automatically performs these actions. See Section 2.2 below for more information on how to create, modify and delete Action Templates.
- Select Account Inactivity Period: Enter the number of days after which an account will be termed as an Inactive Account .
- Select Email Template : Specify the email template which will be used when sending the alert email to the recipients. You can use the default email template, modify it, or create a new custom one. See section 1.1 for further information about email templates.
- Select Account Status : This can be All, Enabled Only or Disabled Only
### 3.2 Action Templates
#### 3.2.1 To Create a new Action Template:
- Click the icon (within the Action Settings area of the Active Directory Cleaner Settings dialog box) to add a new action template.
The following dialog box is displayed:
Creating an Action Template
- Follow the steps below to create a new template:
- Select Action Template : Select New in the drop-down menu. Type a name for the Action Template in the Template Name text box.
- Select Account Status: Select from All, Enabled only or Disabled only
- User/Computer : Select this to apply the action on both user and computer accounts.
- User Only : Select this to apply the action only on user accounts.
- Computer Only : Select this to apply the action only on computer accounts.
- Exclude Accounts: Click the icon to add accounts to exclude.
- Follow the steps below to choose which accounts to exclude:
Excluding the Users from AD Cleanup
- All user and computer accounts are listed in the left column under Select Account(s) .
- Administrator is by default excluded from the cleanup.
- From the left column, select the accounts to be excluded.
- Click the button to add them to the Selected Accounts column.
- Click the button to remove the selected account from the exclusion list.
- Set Random Password After : Select this option to apply a random password to the inactive account.
- Disable Account After : Select this option to disable the inactive account.
- Move to OU After : Select this option to move the inactive account to an Organizational Unit. You can select the Organizational Unit where the account will be moved to.
- Delete Account After : Select this option to delete the inactive accounts.
NOTE: For each action, you can select the Notify Administrator option to send a notification to the Administrator about the action taken on an inactive account.
- Click OK to return to the Active Directory Cleaner dialog box:
Active Directory Cleaner
#### To Modify an Action Template:
Modify an Action Template
- Click the icon to icon (within the Action Settings area of the Active Directory Cleaner Settings dialog box) to modify the selected action template
You can change the actions to be taken on inactive accounts and set them for users, computers, or both. However, you cannot change the template name.
#### To Delete an Action Template:
- Click the icon (within the Action Settings area of the Active Directory Cleaner Settings dialog box) to remove the selected template.
### 3.3 Email Templates
#### 3.3.1 To Create an Email Template:
- Click the icon (next to the Select Email Template option) to add a new email template. The following dialog box will be displayed:
Creating a New Alert Email Template
- Provide a name for the template.
- The Column Name section lets you select which columns you want to be added to the email.
- Check the boxes of information to be included and uncheck the boxes to be excluded.
- Click OK to add the template.
#### 3.3.2 To Modify an Email Template:
- Select a template from the drop-down menu (from the Active Directory Cleaner Settings dialog box) and click the icon to modify it. You can change the columns to be included in the email template by checking or unchecking the boxes.
#### 3.3.3 To Delete an Email Template:
- Select a template from the drop-down menu (from the Active Directory Cleaner Settings dialog box) and click the icon to remove the email template.
The following is a screenshot of the sample details filled in Active Directory Cleaner Settings :
Sample Details
- Click Apply to apply the Active Directory Cleaner Settings.
The following message box appears to confirm the successful configuration:
Successful Configuration of the Alert
- Click OK .
## More in Using the Platform
- Web Console User Guide
- Lepide AI User Guide
- e Discovery User Guide
- Using Lepide Reports
- Upgrading and Reinstalling the Lepide Data Security Platform
- How to Configure Threat Detection Workflows
- How to Report on Stale Data
- How to Secure Copilot using Lepide

---

PAGE: Active Directory Module is showing Data Insertion Failed
FILE: kb-active-directory-module-is-showing-data-insertion-failed.html

# Active Directory Module is showing Data Insertion Failed
The Customer us informed that the Active directory module is showing Data insertion failed in the details section.
The steps taken to troubleshoot the issue are as follows:
- Customer informed that the data insertion is showing failed in the details section of the Active Directory module.
- Customer was on 24.4 version and we checked that the customer was using SQL express.
- Checked the size of the database from SQL server management Studio. The database size reached to 10 GB.
- Explained to the customer that SQL express has a limitation that if the database size reached to 10 GB limit then the auditing will stop and the data will not be inserted into the database.
- Created a new database from the Lepide console. Go to the AD properties – database settings- then create a new database in the Select Database option.
- Carried out some changes in Active directory and ensured that the reports are generating updated records.
- Suggested to the Customer that they upgrade the Solution to the latest version as well they can upgrade the SQL server from Express to Standard. In that case there will not be any database size limitations.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: AD Auditing When Domain Admin Rights Are Removed from the Lepide Service Account
FILE: kb-ad-auditing-when-domain-admin-rights-are-removed-from-the-lepide-service-account.html

# AD Auditing When Domain Admin Rights Are Removed from the Lepide Service Account
### Issue
The Domain Admin group has been removed from the Lepide service account due to security or least-privilege requirements. However, the customer still needs to perform Active Directory auditing using Lepide Data Security Platform (LDSP).
### Resolution
AD auditing can be configured using the Without Agent audit method, provided the required permissions are assigned to the Lepide service account.
Steps
- Open the Lepide Data Security Platform (LDSP) Main Console.
- Navigate to the Domain configuration.
- Select the required Domain Name .
- Change the Auditing Method to: Without Agent
- Ensure that the Lepide service account has been added to the Event Log Readers group on the required Domain Controllers.
- Verify that the service account has the required permissions to access and read the Security Event Logs on the Domain Controllers.
- Save/apply the configuration.
- Run or wait for the next AD audit cycle and verify that audit events are being collected successfully.
### Expected Result
The customer should be able to perform Active Directory auditing without the Lepide service account being a member of the Domain Admins group , using the Without Agent audit method and the required Event Log Readers permissions.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: AD Failed Logon Critical Notification for Data Insertion
FILE: kb-ad-failed-logon-critical-notification-for-data-insertion.html

# AD Failed Logon Critical Notification for Data Insertion
## On this page
- Overview
- Environment Details
- Observations
- Troubleshooting Steps Performed
- Results
- Recommendations Provided to Customer
- Conclusion
## Overview
The customer reported receiving critical notifications related to data insertion failures in the Active Directory (AD) module.
## Environment Details
- Lepide version installed: 24.4
## Observations
- AD auditing logs indicated “Data insertion failed” errors.
- Error details pointed to the Failed Logon folder (AD_GP_TYPE5_2) .
- The AD_GP_TYPE5_2 folder contained a large volume of unprocessed logs.
- These logs were outdated , indicating a backlog issue.
## Troubleshooting Steps Performed
- Stopped all Lepide services.
- Moved the Failed Logon (AD_GP_TYPE5_2) folder to a different location to clear backlog.
- Reinstalled agents on all Domain Controllers.
- Performed a test change in Active Directory (updated description of a test user).
## Results
- Data insertion started working successfully.
- Reports began generating without any issues.
- No further critical notifications were received by the customer.
## Recommendations Provided to Customer
- Investigate the root cause of excessive failed logon events in the environment.
- Temporarily disabled the “Audit Failed Logon” option under Object Classes and other AD settings to prevent log overflow.
- Re-enable Audit Failed Logon .
- Monitor the solution behavior to ensure stability.
## Conclusion
The issue was caused by a backlog of unprocessed failed logon logs, which disrupted data insertion. Clearing the backlog and reinstalling agents resolved the issue. Preventive steps were recommended to avoid recurrence.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
FILE: kb-added-users-unable-to-login-to-ldsp-web-console-invalid-login-issue.html

# Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
Issue: Users added in the LDSP Web Console are receiving an “Invalid Login” error while attempting to log in.
Cause: This issue typically occurs when the domain is not properly added or synced in the LDSP Web Console, due to which users are not correctly mapped under role management.
Resolution:
Please follow the steps below to resolve the issue:
- Log in to the LDSP Web Console using the Super Admin account.
- Navigate to Manage Domains .
- Click on Add Domain and enter the required domain details.
- Ensure all details are filled correctly and the domain is successfully added.
- Once the domain is added, go to Role Management .
- Click on Add Members .
- Select the newly added domain and click on Browse Users/Groups .
- Search and locate the required User/Group .
- Select the user/group and click on Add .
Result: The selected user will now have access to log in to the LDSP Web Console without encountering the “Invalid Login” error.
Additional Notes:
- Ensure proper synchronization of the domain before adding users.
- Verify that the user credentials are correct at the time of login.
If the issue still persists after performing the above steps, please reach out to the support team for further assistance.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module
- File Server Auditing – Data Flow to Lepide

---

PAGE: Adding a Component - AWS S3
FILE: kb-adding-a-component-aws-s3.html

# Adding a Component - AWS S3
## On this page
- 1. Adding an Amazon S3 Component
- 2. Viewing the Reports
## 1. Adding an Amazon S3 Component
An Amazon S3 Component is added from the Web Console Manage Component screen and the steps to do this are as follows:
- From the Web Console Home screen, click the Settings icon (top right of the screen) to display the Admin Console
Home Screen
From here select Manage Components from the options on the left-hand side of the screen and the Manage Components screen will be displayed:
Manage Components
- From the Components section, click on the AWS S3 component and the Add Credential for AWS S3 window is displayed with the Component Credential category selected:
Component Credential
- Add the Server Name
- The specified name will appear in the ‘Server Name’ column for the All Environment Changes Report
- Add the AWS Access Key (see section 3.1 of this guide for information on how to create an Access Key)
- Add the AWS Secret Key ( see section 3.1 of this guide for information on how to create a Secret Access Key)
- Click Next to continue
The Database Settings window is displayed.
Database Settings
Add the Database Settings as follows:
- Server Name – enter the name of the server
- Authentication Type – choose from either:
- Windows Authentication or
- SQL Authentication – add the User Name and Password
- Select to either Create database – enter the database name and click Test Connection to test the database connection
- Select database – use the drop-down arrow to select the name of an existing database
- Click Finish
The added component will be displayed in the Manage Component window:
## 2. Viewing the Reports
### 2.1 All Environment Changes Report
The All Environment Changes Report will show all changes made to the AWS S3 Component.
To run the report:
- From the Web Console Home screen, select Lepide Auditor and the Lepide Auditor dashboard screen will be displayed
- From the Lepide Auditor menu at the top, select Reports
The Lepide Auditor Reports screen will be displayed:
Lepide Auditor Reports
From here, select the All Environment Changes Report :
All Environment Changes Report
To apply a filter for AWS S3:
- The Modify Filters dialog box is displayed
- Click the arrow to display the drop down menu:
Modify Filters
- Select Component Name from the list
- Click the icon to display a list of components
- Click the arrow next to Filter Criteria and select Equals
Filter Criteria
From the list of components, select AWS S3:
Filter by Component Name
- Click Apply, Apply to close the Modify Filter box and go back to the report screen
- Change the time period if required
- Click Generate Report
The example below shows the All Environment Changes Report with the AWS S3 filter applied:
### 2.2 The Open AWS S3 Buckets Report
An open AWS S3 bucket is called “open” because anyone can access the data in the bucket without authentication. This can be a major security risk, as anyone can view, download, or even delete the data in the bucket. So, because an open S3 bucket is a potential source of a data breach, it is important to have visibility over all open S3 buckets. This can be achieved by running the Open AWS S3 Buckets Report , part of the Lepide Data Security Platform.
#### 2.2.1 Adding a Data Set and Running a Scan
Before the Open AWS S3 Buckets Report can be run, you will need to create a data set and run a Current Permissions Scan to have visibility over the current state of open buckets. This is done from the Lepide Main Console, and the steps are as follows:
To Add a Data Set:
- Select Current Permissions Scan Settings from the tree on the left-hand side of the screen
- Click the icon
The Data Set Information dialog box will be displayed:
Data Set Information
- Enter a Data Set Name and an optional Description
- Click Next
The Component and Server Information dialog box will be displayed
Enter the following information:
- Component Name
- Server Name
- AWS Access Key
- AWS Secret Key
The instructions to generate the AWS Access Key ID and AWS Secret Key are given in the section called Configuration Steps .
- Click Validate Information to validate the details which have been entered
- The Information validated successfully message box will be displayed:
Component and Server Information
- Click Ok
The Scan Options dialog box will be displayed:
Scan Options
- Scan Now to run a scan immediately
- Schedule Scan to specify when the scan should be run. Click Change Schedule to set the date and time for running the scan
This will return to the Current Permission Scan Settings screen and the newly added Data Set will be listed:
Data Set Added
- If Scan Now was selected, the scan will start immediately
Once the scan has run successfully, you can generate the Open AWS S3 Buckets Report
#### 2.2.2 Running the Open AWS S3 Buckets Report
- From the Lepide Web Console Home screen, select Lepide Trust
- From the Lepide Trust menu, select Reports
- Expand Risk Analysis from the list of reports on the left-hand side
- Select Open AWS S3 Buckets
The example below shows the Open AWS S3 Buckets Report:
Open AWS S3 Buckets Report
## More in AWS S3
- Pre-requisites and requirements - AWS S3
- Configuration Steps - AWS S3

---

PAGE: Adding a component - Dropbox
FILE: kb-adding-a-component-dropbox.html

# Adding a component - Dropbox
## 1. Adding a Dropbox Component
After you have installed the Solution and configured the Lepide service to run with administrative credentials, you can add a Dropbox component for auditing and the steps to do this are as follows:
Home Screen
- From the Web Console Home screen, click the Settings icon (top right of the screen) to display the Admin Console
- From here select Manage Components from the options on the left-hand side of the screen and the Manage Components screen will be displayed:
Manage Components
From the Components section, click on Dropbox and the Add Credential for Dropbox window is displayed with the Component Credential category selected:
Component Credential
- Add the Server Name
The specified name will appear in the ‘Server Name’ column for the All Environment Changes Report
- Add the Authentication Token
- Click Next to continue
The Database Settings window is displayed:
Database Settings
Add the Database Settings as follows:
- Server Name – enter the name of the server
- Windows Authentication or
- SQL Authentication – add the User Name and Password
- Select to either Create database – enter the database name and click Test Connection to test the database connection
- Select database – use the drop-down arrow to select the name of an existing database
- Click Finish
The added component will be displayed in the Added Components section of the Manage Component window:
Manage Component Window
## More in Dropbox
- Configuration Steps - Dropbox

---

PAGE: Adding a Component - Entra ID (Azure AD)
FILE: kb-adding-a-component-entra-id-azure-ad.html

# Adding a Component - Entra ID (Azure AD)
From the Web Console Manage Component window, click on the Microsoft 365 component and the Add Credential for Microsoft 365 window is displayed with the Select Component category selected:
Select Component
From the Select Component category:
- Select the Component(s) you want to add. Enabling Copilot will select all the other components automatically. Alternatively, select the individual MS365 components as required.
NOTE: We can audit Azure file storage if synced with an on-premise file server
All Microsoft 365 Components Selected
- Click Next to continue
The Component Credential window is selected:
Component Credentials
Add the component credentials as follows:
- Enter the Tenant Name
- Select the Subscription Type from the following options:
- Add the Client Id
- Add the Secret Key
NOTE: Within this guide, the instructions on how to generate the Client ID and Secret Key are given in the sections under Configuration Steps - Entra ID (Azure AD)
For Microsoft Copilot:
- Add the Email ID
- Add the Password
NOTE: We are running PowerShell commands to get the client chat, and some graph queries to get the Sensitive label, so we need the Email ID and password of the user who has the above permissions and privileges for Copilot.
The Database Settings window is selected:
Database Settings
Add the Database Settings as follows:
- Server Name – enter the name of the server
- Windows Authentication or
- SQL Authentication – add the User Name and Password
- Select to either Create database – enter the database name and click Test Connection to test the database connection
- Select database – use the drop-down arrow to select the name of an existing database
- Click Finish
The added component will be displayed in the Manage Component window:
Added Microsoft 365 Component
## More in Entra ID (Azure AD)
- Prerequisites and Requirements - Entra ID (Azure AD)
- Configuration Steps - Entra ID (Azure AD)
- Configuring with Least Privilege for Entra ID

---

PAGE: Adding a Component - Exchange Online
FILE: kb-adding-a-component-exchange-online.html

# Adding a Component - Exchange Online
From the Web Console Manage Component window, click on the Exchange Online component and the Add Credential for Exchange Online window is displayed with the Component Credential category selected:
Component Credential
Add the component credentials as follows:
- Enter the Tenant Name
- Select the Subscription Type from the following options:
Subscription Types
- Add the Client Id
- Add the Secret Key
- Add the ThumbPrint
NOTE: The instructions on how to generate the Client ID and Secret Key and how to generate the ThumbPrint are given in the Configuration Steps - Exchange Online section.
- Click Next to continue
Mailbox Configuration
The Mailbox Configuration window is selected:
- Select one or more of the Mailboxes to be audited
- To select all Mailboxes, check the box next to Mailbox(es)
To search by Mailbox or Email ID, click the relevant search box next to the search icon
The Object Configuration window is selected:
Object Configuration
- Select one or more objects to be audited
- To select all objects, check the box next to Objects List
To search by Object or Description, click the relevant search box next to the search icon
The Database Settings window is displayed:
Database Settings
Add the Database Settings as follows:
- Server Name – enter the name of the server
- Authentication Type – choose from either:
- Windows Authentication or
- SQL Authentication – add the User Name and Password
- Select to either Create database – enter the database name and click Test Connection to test the database connection
- Select database – use the drop-down arrow to select the name of an existing database
- Click Finish
The added component will be displayed in the Manage Component window:
Manage Components
## More in Exchange Online
- Prerequisites and Requirements - Exchange Online
- Configuration Steps - Exchange Online
- Configuring with Least Privilege - Exchange Online

---

PAGE: Adding a Component for Active Directory - Lepide Trust
FILE: kb-adding-a-component-for-active-directory-lepide-trust.html

# Adding a Component for Active Directory - Lepide Trust
Please refer to the following for How to Add a Component:
Configuration Steps - Active Directory
## More in Active Directory - Lepide Trust
- Prerequisites and Requirements - Active Directory - Lepide Trust
- Configuration Steps for Active Directory - Lepide Trust
- Configuring with Least Privilege for Active Directory - Lepide Trust

---

PAGE: Adding a Component for Entra ID (Azure AD) - Lepide Trust
FILE: kb-adding-a-component-for-entra-id-azure-ad-lepide-trust.html

# Adding a Component for Entra ID (Azure AD) - Lepide Trust
Please refer to the following for How to Add a Component:
Adding a Component - Entra ID (Azure AD)
## More in Entra ID - Lepide Trust
- Prerequisites and Requirements - Entra ID (Azure AD) - Lepide Trust
- Configuring with Least Privilege for Entra ID (Azure AD) - Lepide Trust
- Configuration Steps for Entra ID (Azure AD) - Lepide Trust

---

PAGE: Adding a Component for Exchange Online - Lepide Trust
FILE: kb-adding-a-component-for-exchange-online-lepide-trust.html

# Adding a Component for Exchange Online - Lepide Trust
Please refer to the following for How to Add a Component:
Adding a Component - Exchange Online
## More in Exchange Online - Lepide Trust
- Prerequisites and Requirements - Exchange Online - Lepide Trust
- Configuration Steps for Exchange Online - Lepide Trust
- Configuring with Least Privilege for Exchange Online - Lepide Trust

---

PAGE: Adding a Component for OneDrive - Lepide Trust
FILE: kb-adding-a-component-for-onedrive-lepide-trust.html

# Adding a Component for OneDrive - Lepide Trust
Please refer to the following for How to Add a Component:
Adding a Component - OneDrive
## More in OneDrive - Lepide Trust
- Prerequisites and Requirements - OneDrive - Lepide Trust
- Configuration Steps for OneDrive - Lepide Trust
- Configuring with Least Privilege for OneDrive - Lepide Trust

---

PAGE: Adding a Component for SharePoint Online - Lepide Trust
FILE: kb-adding-a-component-for-sharepoint-online-lepide-trust.html

# Adding a Component for SharePoint Online - Lepide Trust
Please refer to the following for How to Add a Component:
Adding a Component - SharePoint Online
## More in SharePoint Online - Lepide Trust
- Prerequisites and Requirements - SharePoint Online - Lepide Trust
- Configuration Steps for SharePoint Online - Lepide Trust
- Configuring with Least Privilege for SharePoint Online - Lepide Trust

---

PAGE: Adding a Component for Windows File Server - Lepide Trust
FILE: kb-adding-a-component-for-windows-file-server-lepide-trust.html

# Adding a Component for Windows File Server - Lepide Trust
Please refer to the following for How to Add a Component:
Configuration Steps - Windows File Server
## More in Windows File Servers - Lepide Trust
- Prerequisites and Requirements - Windows File Servers- Lepide Trust
- Configuration Steps for Windows File Server - Lepide Trust
- Configuring with Least Privilege for Windows File Servers - Lepide Trust

---

PAGE: Adding a Component - Google Workspace
FILE: kb-adding-a-component-google-workspace.html

# Adding a Component - Google Workspace
## On this page
- 1. Add a Google Workspace (GSuite) Component
- 2. Edit the GSuite Component
- 3. Run a Report to show GSuite Changes
## 1. Add a Google Workspace (GSuite) Component
After you have installed the Solution and configured the Lepide service to run with administrative credentials, you can add a G Suite component for auditing.
Home Screen
- From the Home Screen, click the Settings icon at the top right of the screen.
- The Admin Console is displayed. From here, select Manage Components and the Manage Components screen is displayed:
Manage Components
- From the Component Management window, click on the GSuite icon to add this component to the solution.
The Add Credential for GSuite dialog box is displayed:
Component Credential
- Add the Server Name The specified name will appear in the ‘Server Name’ column for the All Environment Changes Report
- Add the Domain Name
- Please enter a valid domain name. The domain name entered will be used for user enumeration and will not be validated here.
- Add the Client ID
- For steps on how to generate the Client ID and Secret Key, please refer to Section 2 of this guide.
- Add the Client Secret Key
- Click Next to continue
The Database Settings window is selected:
Database Settings
Add the Database Settings as follows:
Server Name – enter the name of the server
- Authentication Type – choose from either:
- Windows Authentication or
- SQL Authenticat ion – add the User Name and Password
- Select to either:
- Create database – enter the database name and click Test Connection to test the database connection
- Select database – use the drop-down arrow to select the name of an existing database
- Click Apply
The added component will be displayed in the Manage Components window:
Added GSuite Component
## 2. Edit the GSuite Component
To edit the component, click on the Component Name in the Added Components section of the Manage Components window:
The credential window will be displayed:
Credential Window
- Click on the edit icon
The Edit Credential window will be displayed with the first step of the wizard:
Edit Credential
- Make the changes as required, clicking the Next button to move to the next step of the wizard
- Click Finish when done
## 3. Run a Report to show GSuite Changes
Once the GSuite component has been installed, you can generate the All Environment Changes Report to see all changes which have taken place within GSuite:
- From the web console Home screen, choose Lepide Auditor
- From the Lepide Auditor menu at the top of the screen, choose Reports
- Select the All Environment Changes Report
- Click the Filter icon to filter by the GSuite component:
Filter on the GSuite Component
- Select a time frame if required or leave as the default of today’s date
- Click Generate Report
All Environment Changes Report
## More in Google Workspace
- Configuration Steps - Google Workspace

---

PAGE: Adding a Component - Microsoft Copilot
FILE: kb-adding-a-component-microsoft-copilot.html

# Adding a Component - Microsoft Copilot
From the Web Console Manage Component window, click on the Microsoft 365 component and the Add Credential for Microsoft 365 window is displayed with the Select Component category selected:
Select Component
From the Select Component category:
- Select the Component(s) you want to add. Enabling Copilot will select all the other components automatically. Alternatively, select the individual MS365 components as required.
NOTE: We can audit Azure file storage if synced with an on-premise file server
All Microsoft 365 Components Selected
- Click Next to continue
The Component Credential window is selected:
Component Credentials
Add the component credentials as follows:
- Enter the Tenant Name
- Select the Subscription Type from the following options:
- Add the Client Id
- Add the Secret Key
NOTE: Within this guide, the instructions on how to generate the Client ID and Secret Key are given in the sections under Configuration Steps - Microsoft Copilot
For Microsoft Copilot:
- Add the Email ID
- Add the Password
NOTE: We are running PowerShell commands to get the client chat, and some graph queries to get the Sensitive label, so we need the Email ID and password of the user who has the above permissions and privileges for Copilot.
The Database Settings window is selected:
Database Settings
Add the Database Settings as follows:
- Server Name – enter the name of the server
- Windows Authentication or
- SQL Authentication – add the User Name and Password
- Select to either Create database – enter the database name and click Test Connection to test the database connection
- Select database – use the drop-down arrow to select the name of an existing database
- Click Finish
The added component will be displayed in the Manage Component window:
Added Microsoft 365 Component
## More in Microsoft Copilot
- Prerequisites and Requirements - Microsoft Copilot
- Configuration Steps - Microsoft Copilot
- Configuring with Least Privilege for Microsoft Copilot

---

PAGE: Adding a Component - Microsoft Teams
FILE: kb-adding-a-component-microsoft-teams.html

# Adding a Component - Microsoft Teams
From the Web Console Manage Component window, click on the Microsoft 365 component and the Add Credential for Microsoft 365 window is displayed with the Select Component category selected:
Select Component
From the Select Component category:
Select the Component(s) you want to add. Enabling Copilot will select all the other components automatically. Alternatively, select the individual MS365 components as required.
NOTE: We can audit Azure file storage if synced with an on-premise file server
All Microsoft 365 Components Selected
- Click Next to continue
The Component Credential window is selected:
Component Credentials
Add the component credentials as follows:
- Enter the Tenant Name
- Select the Subscription Type from the following options:
- Add the Client Id
- Add the Secret Key
NOTE: Within this guide, the instructions on how to generate the Client ID and Secret Key are given in the sections under Configuration Steps - Microsoft Teams
For Microsoft Copilot:
- Add the Email ID
- Add the Password
NOTE: We are running PowerShell commands to get the client chat, and some graph queries to get the Sensitive label, so we need the Email ID and password of the user who has the above permissions and privileges for Copilot.
The Database Settings window is selected:
Database Settings
Add the Database Settings as follows:
- Server Name – enter the name of the server
- Windows Authentication or
- SQL Authentication – add the User Name and Password
- Select to either Create database – enter the database name and click Test Connection to test the database connection
- Select database – use the drop-down arrow to select the name of an existing database
- Click Finish
The added component will be displayed in the Manage Component window:
Added Microsoft 365 Component
## More in Microsoft Teams
- Prerequisites and Requirements - Microsoft Teams
- Configuration Steps - Microsoft Teams
- Configuring with Least Privilege for Microsoft Teams

---

PAGE: Adding a Component - OneDrive
FILE: kb-adding-a-component-onedrive.html

# Adding a Component - OneDrive
From the Web Console Manage Component window, click on the Microsoft 365 component and the Add Credential for Microsoft 365 window is displayed with the Select Component category selected:
Select Component
From the Select Component category:
- Select the Component(s) you want to add. Enabling Copilot will select all the other components automatically. Alternatively, select the individual MS365 components as required.
NOTE: We can audit Azure file storage if synced with an on-premise file server
All Microsoft 365 Components Selected
- Click Next to continue
The Component Credential window is selected:
Component Credentials
Add the component credentials as follows:
- Enter the Tenant Name
- Select the Subscription Type from the following options:
- Add the Client Id
- Add the Secret Key
NOTE: Within this guide, the instructions on how to generate the Client ID and Secret Key are given in the sections under Configuration Steps - OneDrive
For Microsoft Copilot:
- Add the Email ID
NOTE: We are running PowerShell commands to get the client chat, and some graph queries to get the Sensitive label, so we need the Email ID and password of the user who has the above permissions and privileges for Copilot.
The Database Settings window is selected:
Database Settings
Add the Database Settings as follows:
- Server Name – enter the name of the server
- Windows Authentication or
- SQL Authentication – add the User Name and Password
- Select to either Create database – enter the database name and click Test Connection to test the database connection
- Select database – use the drop-down arrow to select the name of an existing database
- Click Finish
The added component will be displayed in the Manage Component window:
Added Microsoft 365 Component
## More in OneDrive
- Prerequisites and Requirements - OneDrive
- Configuration Steps - OneDrive
- Configuring with Least Privilege for OneDrive

---

PAGE: Adding a Component - SharePoint Online
FILE: kb-adding-a-component-sharepoint-online.html

# Adding a Component - SharePoint Online
## 1. Adding a SharePoint Online Component
Component Credential
From the Web Console Manage Component window, click on the SharePoint Online component and the Add Credential for SharePoint Online window is displayed with the Component Credential category selected: Add the component credentials as follows:
- Enter the Central Admin URL
- Enter the Tenant Name
- Select the Subscription Type from the following options:
Subscription Types
- Add the Client Id
- Add the Secret Key
NOTE: Within this guide, the instructions on how to generate the Client ID and Secret Key for SharePoint Online are given in the Configuration Steps - SharePoint Online section.
- Click Next to continue
The Object Configuration window is selected:
Object Configuration
- Select one or more of the objects to be audited
- To select all objects, check the box next to Object List
The Operations window is selected:
Operations
- Select one or more operations to be audited
- To select all operations, check the box next to Operation List
The Database Settings window is displayed:
Database Settings
Add the Database Settings as follows:
- Server Name – enter the name of the server
- Authentication Type – choose from either:
- Windows Authentication or
- SQL Authentication – add the User Name and Password
- Select to either Create database – enter the database name and click Test Connection to test the database connection
- Select database – use the drop-down arrow to select the name of an existing database
- Click Finish
The added component will be displayed in the Manage Components window:
Manage Components
## More in SharePoint Online
- Prerequisites and Requirements - SharePoint Online
- Configuration Steps - SharePoint Online
- Configuring with Least Privilege - SharePoint Online

---

PAGE: Addition of a File server in the File Server Module
FILE: kb-addition-of-a-file-server-in-the-file-server-module.html

# Addition of a File server in the File Server Module
The Customer informed us that they had newly purchased the Lepide solution 24.4 and wanted to add a new file server in the file server module of Lepide.
The steps performed to add and configure the file server in Lepide are as follows:
- Go to the Settings – File server
- Click on the “ Click here ” button next to “ To configure File server ” as shown below:
File Server Settings
- In the LDSP for File Server - Settings Console, click on Add File Server - Single – Windows as shown below:
Add File Server
- Enter the File Server Name or IP that need to be added and audited.
- Verify the rest of the options on this page and click Next
Add File Servers
- In the SQL server information page, click Test Connection to test the SQL connection and create a new File server database:
SQL Server Information
Click on Next and the Agent is installed:
Installing Agent
- After the installation of the agent, click on Finish
- We will now create a rule and Policy for that newly installed file server:
Enter Audit Rule Name
Select Audit Policy
- Set up Archiving for the newly created file server from the Archive & Import module .
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- File Server Auditing – Data Flow to Lepide

---

PAGE: After role assignment in the web console, the user cannot generate the reports after login with their user id in the web console.
FILE: kb-after-role-assignment-in-the-web-console-the-user-cannot-generate-the-reports-after-login-with-their-user-id-in-the-web-console.html

# After role assignment in the web console, the user cannot generate the reports after login with their user id in the web console.
After adding the users in the web console and assigning the role of Data Viewer, when the users are login to the web console with their own credentials, they were not able to generate any report.
### Steps to troubleshoot and fix the issue.
- Login to the web console with Super User account as shown in the screenshot below :
- Once you login to the web console go to the Settings option, the gear icon as shown below:
- Go to Role management and add any user and assign the role of Data Viewer.
- Once this is done, go to the Auditor section and select the module that user wants to generate the report and then select the report as shown below:
- After that click on the three dots in the extreme right side of that report and click on Share as shown below:
- The select user or group window will be displayed.
- Select the User radio button and click on Browse . The List of users will be displayed, select the user which you want to give access to generate that report:
- Click on Done once the process has completed.
- Next, logout from Web console and login to the web console with the user’s credentials.
- Go to the Auditor section and you will be able to see the report assigned to that user as shown below:
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: Archiving and Data Retention
FILE: kb-archiving-and-data-retention.html

# Archiving and Data Retention
## On this page
- 1. Introduction
- 2. Setting Up an Archive Profile
- 3. Restoring the Archived Data
- 4. How to Report on the Restored Data
- 5. Other Archive Options
## 1. Introduction
The Archive process allows you to configure and schedule the automatic archiving of auditing logs stored in the main database.
## 2. Setting Up an Archive Profile
In this guide, we will look at adding an archive profile for an Active Directory component, but the steps to do this can also be applied to other components as the process is similar.
Follow the steps below to set up an Archive Profile:
- Click on the Archive & Import option from the Settings screen of the Lepide Data Security Platform
The Archive Settings screen will be displayed:
Archive Settings
- Click on the icon to create a new Profile. The Archive Database dialog box will be displayed:
Archive Database
The Component Name drop down menu will display a list of all the installed components.
- Enter the details as required into the Archive Database dialog box. The Active Directory options are as follows:
- Select the Component Name from the drop down list of installed components
- Select the Server Name from the drop down list of servers
- Specify the archive path where the archived data will be stored. Use the icon to Browse and select a path from here
- Select Delete archived file(s) older than x days for automatic deletion of archived files older than the number of days you specify
- Select Archive Now to start the archive process when you click OK
- Select Schedule Archive to specify a regular Weekly or Monthly time to start the archive process
- Specify the age of the data which is to be archived in the Archive data older than or equal to x days option
- Select the Delete records from current database after archiving option to remove the archived records from the database. This means that the records will no longer be available in the Lepide Data Security Platform. If you do need to analyze these records after they have been deleted, then you can restore the archive and run the Explore Backup Module. Please see Sections 3 and 4 of this guide for more information on how to do this.
- Select Shrink database after archive to reduce the database size once the archive process has run
- Click OK when finished
The new profile will be added to the Archive Settings screen showing the schedule details:
Archive Settings with an Archive Profile Set Up
## 3. Restoring the Archived Data
The restore option, from the Archive Settings screen, will restore the archived data into the database specified. It will not restore the data into the main Lepide Data Security Platform database so to analyze the restored data, use the Explore Backup module which is explained in Section 4.1 of this guide.
To restore the archived data:
- Click Restore Now from the Archive Settings screen:
Restore Data
The Restore Data dialog box is displayed:
- Specify the following options:
- Enter the SQL Server name or use the icon to select the Server name from a list
- Use SQL Authentication and enter the User Name and Password
- Click Test Connection
- Specify the Database Name
- Specify the archive path in the Set Archive Path box. This is the location of the archived database
- Select Delete Restore Database After xxx Days if you want the restored database to be deleted later
- Select the Date Range of the data to be restored
Restore Data Options
- Click OK
The data is restored to the specified database
## 4. How to Report on the Restored Data
If the option ‘Delete records from current database after archiving’ has been selected when creating the archive profile, the archived data will not be accessible from within the Lepide Data Security Platform once the archive has run. However, if this archived data is first restored using the restore process described above, then the data can be analyzed using the Explore Backup Module.
### 4.1 The Explore Backup Module
Once archived data has been restored, reports can be run to explore the restored data. To do this, follow the steps below:
From the States & Behavior screen:
- Choose Explore Backup from the tree structure on the left-hand side
The Component Selection dialog box will be displayed:
Component Selection
- Select the Component required
The Select database to explore dialog box will be displayed:
Select Database to Explore
- Select the Component from the drop down list
- Specify the SQL Server Name
- Choose SQL Authentication – Add the User Name and Password
Select Database to Explore with Information Added
Explore Backup Reports
A list of available reports is displayed:
- Select the report you want to use. In this example, Object Modifications has been chosen:
Object Modifications Report from Explore Backup
- The report is displayed:
- Select any filter options you require – for example specify a date/time period
- Click Generate Report
The report will run using the restored data:
Generated Object Modifications Report for Restored Data
- Run any of the other available reports you require from this window
- Close this report window when finished
## 5. Other Archive Options
Archived Settings Window
Other options available from the Archive Settings window are as follows:
- To archive the data now rather than at the scheduled time, click Archive Now
- To edit the archive profile, select the profile and click the Edit icon
- To delete the archive profile, select the profile and click the Remove icon
- To delete the restored database, select the profile and click the Delete the Restored DB icon
## More in Using the Platform
- Web Console User Guide
- Lepide AI User Guide
- e Discovery User Guide
- Using Lepide Reports
- Upgrading and Reinstalling the Lepide Data Security Platform
- How to Configure Threat Detection Workflows
- How to Report on Stale Data
- How to Secure Copilot using Lepide

---

PAGE: Archiving the Database and Restoration of the Data from the Archived Database
FILE: kb-archiving-the-database-and-restoration-of-the-data-from-the-archived-database.html

# Archiving the Database and Restoration of the Data from the Archived Database
The Customer informed us that they want to Archive the data of the Active Directory and File Server modules and they also want to know how to restore the Archive data.
Steps taken to demonstrate the customer regarding the Archive and restoration module are as follows:
- Go to Settings, Archive and Import .
- Select the “+” and Archive Database window will be opened as shown below:
- From the Component name choose the component for which the database needs to be Archived.
- Create an Archive folder in the File Explorer and then put the path name in the Archive path.
- After that enter the data accordingly and then save the settings.
- The Archive will start the process.
- Once the Archiving is completed, check the reports and verify the status of the Archived data.
Restore the data from the Archived database:
- Click on the Restore Now option to the Restore data from the Archived database.
- Enter the details in the Restore data page and then click OK .
- Once the restoring of data is completed, go to the reports and then generate the report to verify the data.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: Audit Database Error in Web Console
FILE: kb-audit-database-error-in-web-console.html

# Audit Database Error in Web Console
Audit Database Error in the Web console while generating reports in the Web Console.
The Customer informed us that they are receiving the message in Web console “ Audit database cannot be accessed” as shown in the screen shot below:
Follow the steps below to troubleshoot the issue:
- We suggested to the customer to use the same user account for Lepide DSP service and Lepide Apache Service.
- Navigate to services by using the command services.msc in Run .
- Locate the service of Lepide Data Security Platform and check which services are running.
- Then check the services of Lepide Apache as shown in the screenshot below.
- Both the users are different.
- Select the LDSPapache service. Open Properties , go to the LogOn tab and enter the same credentials that are used in LDSP services.
- Next, restart the services of Lepide Apache and also restart the Web Console.
- The reports then started generating successfully.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: Auditing Database Cannot Be Accessed in AD State Reports
FILE: kb-auditing-database-cannot-be-accessed-in-ad-state-reports.html

# Auditing Database Cannot Be Accessed in AD State Reports
### Issue
- Users encounter an error stating that the auditing database cannot be accessed while generating AD State Reports in Lepide Data Security Platform.
### Cause
This issue typically occurs due to:
- Missing or incorrectly configured Primary Database
- Insufficient SQL permissions for the database
- AD scan not completing successfully due to database access issues
### Resolution
Follow the steps below to resolve the issue:
Step 1: Verify Primary Database Configuration
- Open Lepide Data Security Platform .
- Navigate to: Settings → Current Permission Scan Settings
- Ensure that a Primary Database is properly configured.
Step 2: Re-run AD Scan
- After confirming the primary database, initiate a fresh AD scan .
- Check if the scan completes successfully.
Step 3: Troubleshoot Scan Issues
If the scan is:
- Stuck at “In Progress” , or
- Failing to complete
Then verify the database roles in SQL Server.
Step 4: Check SQL Database Roles
For the primary database (for example LepideCPA DB_march2026 ):
- Assign the DB Creator role to the Lepide service account.
- Assign the DB Owner (db_owner) role to the Lepide service account.
### Outcome
Once the appropriate permissions are assigned:
- The AD scan completes successfully
- AD State Reports start generating without errors
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: Auto Archiving not Working
FILE: kb-auto-archiving-not-working.html

# Auto Archiving not Working
Customer informed us that the Auto Archiving is not working in case of File server module.
The steps to troubleshoot the issue are as follows:
- Checked the version of Lepide is 25.1 the latest version.
- We checked that the Lepide server and SQL server are installed on the same machine, also the databases for Lepide are also on the same drive where the solution is installed.
- We observed that the space of the drive is very small.
- Tried to generate the reports for File server that was causing issue with Archive, it was also taking a lot of time to generate.
- Checked the size and creation date of the database by going to the SQL server management Studio as shown in the screenshot below as a reference:
- Checked the data creation date was from last year and the size of the database is also approx. 200 GB.
- Created a new database in the file server module and ensured the reports are generating updated records now.
- Also configured the Archiving for that file server as shown below in the screenshot. Schedule the archiving for the newly created database.
- We checked and found that there is very limited space available on the drive. We suggested that the customer free up space on the drive and then observe the Auto Archive process.
- We also suggested to the Customer that they can move unused databases to another drive to free up space on the current drive.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: Change the connection time out and query time out in the secondary database and schedule data discovery module reports
FILE: kb-change-the-connection-time-out-and-query-time-out-in-the-secondary-database-and-schedule-data-discovery-module-reports.html

# Change the connection time out and query time out in the secondary database and schedule data discovery module reports
TheCustomer wants to change the connection time out and query time out in the secondary database for CPA module and also want to schedule Data discovery module reports.
The Customer informed us that they want to change the Connection timeout and Query timeout for Secondary database but they are unable to do so. The Secondary database connection time out and query time is not changing.
The steps performed to change the connection and query time out for secondary database are as follows:
- Go to the C urrent Permission Scan settings module and edit the Primary database settings by clicking on the pencil icon as shown below:
- In the Database settings page, change the value of the connection timeout from 300 to 600 and apply the changes as shown below:
- Now go to the Secondary database column, select the file server and click on the pencil icon. We can observe that the same values are showing in the Connection time out and Query timeout.
- The Customer informed us that they are not able to schedule the Data Discovery module reports in the Main Console.
- We suggested customer that the DDC reports cannot be scheduled in the Main Console but it can be scheduled in the Web Console. The steps are as follows:
- Go to the Web Console, click on Settings and then select the Subscription option as shown in the screenshot below:
- Click on Subscribe in the Add subscription page, select Lepide Identify and then select Classified Files (File server) as shown in the screenshot below :
- Configure the Subscription and set the Scheduled Report to be saved in the local drive or send it by email.
- After saving the Scheduled Report on the local drive , generate the report for the DDC classified files.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: Compatibility Matrix - Audit Health Monitoring
FILE: kb-compatibility-matrix-audit-health-monitoring.html

# Compatibility Matrix - Audit Health Monitoring
Feature | Components | Server Version
Auditing | Active Directory | Windows Server 2016
Windows Server 2019
Windows Server 2022
Windows Server 2012 R2
Windows Server 2012
Windows Server 2008R2
Windows Server 2008
File Server | Windows Server 2016
Windows Server 2012R2
SQL Server | SQL Server 2016
SQL Server 1029
SQL Server 2022
Group Policy | Windows Server 2019
Windows Server 2008 R2
Exchange Server | Exchange Server 2016
Exchange Server 2019
Exchange Server 2022
NetApp | Clustered Mode | 8.2.1, 8.2.2, 8.2.3
8.3, 8.3.1, 8.3.2
9.0, 9.14
OnTAP | OnTAP 8
OnTAP 9
Health Monitoring | Active Directory | Windows Server 2016
Azure AD | Version provided with M365
SharePoint Online | Version provided with M365
Exchange Online | Version provided with M365
OneDrive for Buiseness | Version provided with M365
MS Teams | Version provided with M365
Copilot | Version provided with M365
Dell EMC | Isilon 8.3 and above
SharePoint OnPremise | SharePoint Server 2019
SharePoint Server 2016
SharePoint Server and Foudation Server 2013
DropBox
## More in Compatibility Matrix
- Compatibility Matrix - Protect
- Compatibility Matrix - eDiscovery
- Compatibility Matrix - Permissions Analysis
- Compatibility Matrix - DDC

---

PAGE: Compatibility Matrix - DDC
FILE: kb-compatibility-matrix-ddc.html

# Compatibility Matrix - DDC
Components | Server Version
File Server | Windows Server 2016
Windows Server 2019
Windows Server 2022
Windows Server 2012R2
Windows Server 2012
Windows Server 2008R2
Windows Server 2008
NetApp | Clustered Mode | 8.2.1, 8.2.2, 8.2.3
8.3, 8.3.1, 8.3.2
9.0, 9.14
OnTAP | OnTAP 8
OnTAP 9
SharePoint OnPremise | SharePoint Server 2019
SharePoint Server 2016
SharePoint Server and Foudation Server 2013
Exchange Server | Exchange Server 2016
Exchange Server 2019
Exchange Server 2022
OneDrive for Business | Version provided with M365
Exchange Online | Version provided with M365
SharePoint Online | Version provided with M365
Dell EMC | Isilon 8.3 and above
Linux | Ubantu
Redhat
Unix | Ubantu
DropBox
## More in Compatibility Matrix
- Compatibility Matrix - Protect
- Compatibility Matrix - eDiscovery
- Compatibility Matrix - Permissions Analysis
- Compatibility Matrix - Audit Health Monitoring

---

PAGE: Compatibility Matrix - eDiscovery
FILE: kb-compatibility-matrix-ediscovery.html

# Compatibility Matrix - eDiscovery
Feature | Components | Server Version
eDiscovery | File Server | Windows Server 2016
Windows Server 2019
Windows Server 2022
Windows Server 2012R2
Windows Server 2012
Windows Server 2008R2
Windows Server 2008
## More in Compatibility Matrix
- Compatibility Matrix - Protect
- Compatibility Matrix - Permissions Analysis
- Compatibility Matrix - Audit Health Monitoring
- Compatibility Matrix - DDC

---

PAGE: Compatibility Matrix - Permissions Analysis
FILE: kb-compatibility-matrix-permissions-analysis.html

# Compatibility Matrix - Permissions Analysis
Components | Server Version
File Server | Windows Server 2016
Windows Server 2019
Windows Server 2022
Windows Server 2012R2
Windows Server 2012
Windows Server 2008R2
Windows Server 2008
NetApp | Clustered Mode | 8.2.1, 8.2.2, 8.2.3
8.3, 8.3.1, 8.3.2
9.0, 9.14
OnTAP | OnTAP 8
OnTAP 9
SharePoint OnPremise | SharePoint Server 2019
SharePoint Server 2016
SharePoint Server and Foudation Server 2013
Exchange Server | Exchange Server 2016
Exchange Server 2019
Exchange Server 2022
OneDrive for Business | Version provided with M365
Exchange Online | Version provided with M365
SharePoint Online | Version provided with M365
Active Directory | Windows Server 2022
Windows Server 2016
AWS S3
## More in Compatibility Matrix
- Compatibility Matrix - Protect
- Compatibility Matrix - eDiscovery
- Compatibility Matrix - Audit Health Monitoring
- Compatibility Matrix - DDC

---

PAGE: Compatibility Matrix - Protect
FILE: kb-compatibility-matrix-protect.html

# Compatibility Matrix - Protect
Components | Server Version
File Server | Windows Server 2016
Windows Server 2019
Windows Server 2022
Windows Server 2012R2
Windows Server 2012
Windows Server 2008R2
Windows Server 2008
## More in Compatibility Matrix
- Compatibility Matrix - eDiscovery
- Compatibility Matrix - Permissions Analysis
- Compatibility Matrix - Audit Health Monitoring
- Compatibility Matrix - DDC

---

PAGE: Configuration for Preview
FILE: kb-configuration-for-preview.html

# Configuration for Preview
### Accessing the Data Discovery and Classification Module
The configuration process for enabling the Preview option is the same for SharePoint Online, Exchange Online, and OneDrive .
To access the Data Discovery and Classification module:
- Open the Lepide Data Security Platform console.
- From the left-hand navigation pane, select Data Discovery and Classification.
- The Data Discovery and Classification screen is displayed.
### Configuring the Preview Option in the Legacy Console
To configure the Preview option in the Legacy Console, follow the steps below:
#### Selecting File Types
Before running Data Classification, you will need to configure the file types that you want to scan. This is done as follows:
- Select the file types you want to scan for data classification. By default, All file types are selected.
- Select whether you want to Include or Exclude the specified file types.
- Enable the Option to Preview Data checkbox if you want to preview the classified data in the reports.
- Click Next to continue.
NOTE: If you enable the Preview option for an existing profile, the classification process must be restarted from the beginning.
Data Discovery and Classification
## More in Step 2 - Lepide Identify (Discovery & Classification)
- Pre-Requisites and Requirements - Lepide Identify
- Configuration Steps - Lepide Identify
- Creating a New Profile for Windows File Server - Lepide Identify
- Creating a New Profile for Other Platforms - Lepide Identify
- Data Discovery and Classification Reports
- How to Trial and Deploy our DDC
- Files Skipped Due to Size Report

---

PAGE: Configuration Guide - Lepide Active Directory Self Service (LADSS)
FILE: kb-configuration-guide-lepide-active-directory-self-service-ladss.html

# Configuration Guide - Lepide Active Directory Self Service (LADSS)
## On this page
- 1. Installing Lepide Active Directory Self Service
- 2. Launching the Solution
- 3. Admin Login
- 4. Add Domain
- 5. User Enrollment
- 6. Policy Configuration
- 7. Multifactor Authentication
- 8. E-mail Server Settings
- 9. SMS Server Settings
- 10. Connection Settings
- 11. Password Synchronization
- 12. Backup/Restore Database
- 13. GUI Rebranding
- 14. Captcha Settings
- 15. Uninstalling the Solution
- 16. License Activation
## 1. Installing Lepide Active Directory Self Service
To start the installation, download the setup file of Lepide Active Directory Self Service from https://www.lepide.com/active-directory-self-service/download.html and save it on the disk. Make sure that the host computer meets the entire system requirements as discussed in Section System Requirements of this guide and has sufficient memory available.
- After you have downloaded the installer file, execute the following steps to install the software:
Setup Wizard
- Double-click the Lepide Active Directory Self Service installer file. Click on Run & then Yes, to run the File & The following LADSS Setup wizard will start:
Setup Wizard License Agreement
- Click Next to continue. The following dialog box is displayed:
- Accept the license agreement and click Next
- The user needs to enter the Web Server Port Number that can vary from 1 to 65535. Here, 7777 is the default port number
Setup Wizard Port Information
- After specifying the Port Number, click Next to continue
- Here, the user can change the destination location for installing Lepide Active Directory Self Service software. Click Next to proceed
Setup Wizard Destination Location
Setup Wizard Start Menu Folder
- Click Browse if you want to change the location of the shortcuts folder in the Start Menu and then click Next
Setup Wizard Additional Tasks
Setup Wizard Ready to Install
- Select the additional task if required and click Next . Setup is now ready to start the installation process
Setup Wizard Installing
- Click Install to start the installation process
Setup Wizard Install Finished
- When the installation process is complete, the following message box will appear on the installation wizard:
- Click the Finish button to complete the installation process and to run the application
## 2. Launching the Solution
System Tray Menu
Once the Solution is installed, it will be added to the system tray. Right-click on the icon and it displays four options to choose from:
- Show Admin Login: This option lets you directly go to the Admin Login section in case you have closed the browser tab where LADSS was running previously
- Start Server: Choosing this option will start the application server
- Stop Server: Choosing this option will stop the application server
- Exit Tray: Choosing this option will remove the application from the system tray
## 3. Admin Login
Getting started with Lepide Active Directory Self Service is a straightforward process. As soon as you launch the Solution, you will be prompted to login. Use admin as the default username and password for first time use.
Admin Login
## 4. Add Domain
When you log into the Solution, you need to add the domain for which the self-service actions are to be configured.
Manage Domain
To add a domain, follow the steps below:
- Type the domain name in the Domain text field
- Type the name of the primary domain controller in the Domain Controller text field. You can also provide the IP Address instead of the system name
- Type the domain administrator name in the Username text field of the user who has the privilege to reset a password and unlock an account in the particular domain
- Provide the domain admin password in the Password field
- Click the Save button
- The new domain details will be verified and if correct, the domain will be successfully added. Now, Lepide Active Directory Self Service is ready to be configured as required for self-service activities
The User can also restore the environment and added domain (if added earlier), after choosing a valid backup file created earlier and then selecting Restore Database Option
### 4.1 User Account Privileges
The user account provided here should be a member of the following groups: Administrators, Domain Admins, Enterprise Admins, Schema Admins, Group Policy Creator and Owner.
Follow the steps below to provide the rights mentioned above:
- Go to Administrative Tools
- Open Active Directory Users and Computers
- Select User Properties
- Click Member Of
- Click Add Group
- Select the following Groups: Administrators, Domain Admins, Enterprise Admins, Schema Admins, Group Policy Creator and Owner
- Click Apply and then click OK
Administrator Properties
### 4.2 Manage Domain
Multiple domains can be added and managed with Lepide Active Directory Self Service. Go to the manage domain section and enter the details for the domain that is to be added. Existing domain details can also be edited, and a particular domain can be set as the default domain.
## 5. User Enrollment
This section allows you to enroll users with the software. You can send invites to users through email and ask them to enroll with the Solution or bulk enroll them using CSV files.
### 5.1 Invite Users to Enroll
You can notify domain users via email to enroll themselves to use features like Self Reset Password, Unlock Account, Update Active Directory Attributes, and Automatic Password Reset. You can schedule notifications to be sent at prescribed times to all unenrolled users, for existing policies.
Enrollment Notifications
#### 5.1.1 Enroll Users through Notifications
You can send enrollment Notifications directly to all the OU Members that come under the selected policy. To use this feature follow the steps below:
- Click the enrollment notification tab
- Select Policy from the drop-down list displayed
- Enter the Policy Title in the displayed Title text field
- Enter the policy text to be displayed in the text field
- Select Notification Interval at Logon if you want the notification to be delivered immediately after the user login
- Select schedule on daily, weekly and monthly basis from the schedule drop down list
- Select the time to display a notification
- Click Save to finish
#### 5.1.2 Schedule New Notification
You can create new notifications for sending notifications to users at scheduled times. Click the Add Notification tab to get started:
- Provide a name for the schedule.
- Provide a Description.
- Select the policy which is to be applied to the users who enroll themselves.
- Select the time interval when the notification is to be sent. Choose from daily, weekly or monthly options.
- In the mail setting section, provide the sender's email address.
- Provide a mail subject for the notification email.
- Provide mail content that is to be delivered to users. The current URL (http://localhost:7777/LADSS/UserLoginAction.do?method=populate) is for demonstration purposes only and so will need to be edited.
- Click Save to finish.
Enrollment Notification
### 5.2 Bulk Enrollment
This section allows you to enroll multiple users at once using a CSV file. You can also send notifications to users who have been newly enrolled. The notification mail generally contains Question and Answer details for the user to authenticate enrollment from their behalf.
To enroll users, follow the steps below:
- Select the policy for which the preselected users are to be enrolled.
- Click Browse and select the CSV file which contains user data.
- Select the checkbox 'If already enrolled then skip enrollment' to avoid enrollment of already enrolled users.
- Select the checkbox Automatically disenroll users deleted from AD to remove enrollment of those users who have been deleted from AD.
- Provide the admin mail address from whom the notification email will be sent
- Provide a suitable email subject
- Provide email content for the body section of the email
- Click Enroll to successfully enroll users in bulk
Enrollment through CSV
#### 5.2.1 Download CSV
Click Download CSV to download a blank CSV file with the correct format to enter data. Provide a username, a question and then an answer. For multiple questions, provide a question and then an answer and then the next question and next answer. Check the sample CSV image below:
Sample CSV File
## 6. Policy Configuration
Policies help to preconfigure self-service actions that can be performed by domain users. Once a domain is added, a default policy gets automatically created for that particular domain. By default, self-password reset, unlock account, and on behalf actions are included. More settings such as expiry notification schedule, self-update attributes and automatic account unlock actions can be configured. This default policy can be edited or new policies can be created as per requirements.
In order to manage a policy, follow the steps below:
- Provide a policy name
- Choose the domain for which policy is to be configures from the Select Domain drop-down menu
- Select required OU's
- Check self-password reset option if you want domain users to reset their AD account password on their own
- Check Self Unlock Account option if you want domain users to unlock their account on their own
- Check Self Update Attributes option if you want domain users to self-update their AD attributes. You can choose which attributes can be edited
- Check Reset Password on behalf of User option if you want domain users to reset password on behalf of their coworkers
- Check Unlock Account on behalf of User option if you want domain users to unlock account on behalf of their coworkers
- Check Set Password Expiry Notification option to preset password expiry reminder
- Check Automatic User Account Unlock option to allow software to automatically unlock expired AD accounts after a specified time interval
- Click Save to finish policy configuration.
Policy Configuration
## 7. Multifactor Authentication
Lepide Active Directory Self Service allows users to authenticate using multiple options and validate their account for unlock and reset activities. Users can validate through:
- Security Question and Answer
- One Time Password
Before performing any configuration, select the policy for which these authentication settings will be applicable. Select the appropriate policy from the list of configured policies provided in the Select Policy drop-down menu.
### 7.1 Security Question and Answer Configuration
You can manage the Predefined Questions from Manage Predefined Questions Drop down Tab displayed above Question and Answer Policies.
Select Policy
Question and Answer Settings
Enter the details as given in the table below to perform Q&A settings.
Number of Predefined Questions | Mention the number of predefined questions that you want the domain users to select while enrolling. (Less than 10 allowed)
Number of User Defined Questions | Mention the number of user-defined questions that you want the domain users to create. (Less than 10 allowed)
Number of Characters in User Defined Question | Mention the number of characters that a user defined question can contain. (Minimum 5 characters and maximum 225 characters allowed)
Number of Characters in an Answer | Mention the number of characters that an answer can contain. (Minimum 5 characters and maximum 225 characters allowed)
### 7.2 One Time Password Configuration
This section allows you to configure OTP settings for self-service actions.
You can either enable sending OTP through both SMS and email or either one of them. If needed, the OTP notification text can be edited.
You can also use the SMS and email settings link to perform required settings (if this has not been done previously).
Enable SMS Configuration
### 7.3 Authentication Mode
This option appears when both security questions and OTP have been enabled. You can choose whether users authenticate themselves with both Q&A and OTP or just with either one of them.
Select Authentication Mode
### 7.4 Disenrollment
Disenrollment
Check this to dis-enroll all currently enrolled users with previous policies. If you have made some changes in the authentication modes or created new policies and you wish users to register as per the new settings, you can select this option to automatically dis-enroll them.
Users will receive a notification email informing them that they need to re-enroll with LADSS. You can select the mail sender and edit the email subject and content.
## 8. E-mail Server Settings
You need to configure the Mail server for sending Scheduled Reports from the Solution. You can edit the settings later if you want to use another Server as per your mail server. Multiple exchange servers can also be configured for using specific mail servers for different domains.
Email Server Settings
- To perform mail server settings, click the E-mail Server Settings option under the Configuration tab.
To configure email server settings, follow the steps below:
- Exchange Mail Server: Type the Exchange Mail Server Name or IP Address.
- Port : Enter mail server port number.
- Use SSL: Enable secure socket layer connection if applicable.
- SMTP Authentication: Provide SMTP Username and SMTP Password in the given fields.
- From Address: Provide sender's Email address in the given field. This email address will be used for sending all the scheduled reports.
- Click Save to complete adding email server. It is recommended that you use the Send Test Email button to test the mail server configuration.
## 9. SMS Server Settings
To send OTP via SMS, you need a GSM modem and a SIM card for communication. Install the modem on the system where the software is installed. SMS data charges will apply as per your service provider.
Alternatively, you can configure SMS Server Settings through SMS Gateway via get & Post Method by providing the HTTP/(s) Url and Parameters along with a mobile Number as shown in the image below:
SMS Server Settings
To configure SMS server settings through GSM Gateway , follow the steps below:
- The SMS Provider is by default selected as GSM Modem
- Enter the COM Port number as 3
- Enter the Number of Attempts to be made for sending the OTP
- Enter the Time-out value until which the software will attempt sending the SMS
- Enter the Baud Rate value. It is the rate at which information is transferred into your communication channel
- Enter a valid Recipient Mobile Number from which the SMS will be sent
- Click Save to complete the SMS settings. It is recommended that you use the Send Test SMS button to test the SMS server configuration.
## 10. Connection Settings
Web Server settings can be updated to change the port number. By default, the preconfigured HTTP port number is 7777. The given port number is used to connect with the software from anywhere in the domain.
- Configure HTTP Port: You can change and enter another port number as per your priorities
- Set User Session Expiry duration: Select the time interval after which user session will automatically expire if no activity has been performed in the selected time
- SSL Port [HTTP]: Select the Use SSL Port [HTTPS] check box if Secure Socket Layer (SSL) is used in your network. LADSS automatically uses a default certificate to populate the HTTPS port field
- To import your own SSL trusted certificate, click on the SSL Certification Tool tab. Enter the required company details and generate a CSR file. Follow the onscreen process to successfully incorporate SSL security.
Connection Settings
## 11. Password Synchronization
Password Synchronization enables the synchronization of third party applications and allows you to reset those particular passwords from the solution itself. Currently, password sync is supported for Office 365, IBM AS400 and Google Apps.
Follow the steps below to enable password synchronization:
- Enter profile name of your choice
- Provide a description
- Select the policy on which the settings will be applicable
- Now select the Application type
Password Synchronization
Application type details for IBM:
- Enter IP Address of your IBM Server.
- Enter Username of the server account.
- Enter Password
Application Type Details
Application type details for Google Apps:
- Browse and select the P12 Key File. To generate a P12 key file, refer to this link:
- https://www.lepide.com/guide/ladss-generate-P12-key.pdf
- Enter the service account email address.
- Enter Domain name
- Enter Username
Application Type Details for Google Apps
Application type details for Office 365:
- Enter the domain name of your Office 365 account.
- Enter a valid username
- Enter password
Application Type Details for Office 365
You can test the connection in every case after entering the respective details.
Account Link methods
- Link AD users automatically: Use this method to link all users within the selected policy automatically.
- Link as per user's request: Use this method to link accounts when a particular user requests for synchronization.
- Click Save to finish the password sync settings.
Account Link Methods
## 12. Backup/Restore Database
The Backup/Restore Database settings section comprises of three sub-sections:
- Create New Backup
- Set Schedule Time
- Restore Backup
### 12.1 Create New Backup
In this section you can create a backup of the application's existing database. Running a database backup will create a database export file and store it in your system.
To create a backup you need to click on the Backup button.
Lepide Active Directory Self Service stores the backup in a zipped file format in its system files where the solution was installed. For example: C:\Program Files\Lepide Active Directory Self Service\tomcat\bin\backup
Create Backup
### 12.2 Set Backup Schedule
To schedule running a database backup you need to execute the following steps:
- Select the Daily, Weekly or Monthly option.
- Select the backup process start time from the dropdown.
- Click on the Set button to complete the process.
You can enable or disable the automatic backup schedule option by using the given checkbox.
Set Schedule Time
### 12.3 Restore Backup
This section explains how to use an existing backup to restore the application's database.
Restore Backup
Use the Browse button to select a backup file. Click the Restore button to restore the application's database using backup.
## 13. GUI Rebranding
You can customize the application's GUI by using your company’s logo and banner image. To rebrand the GUI of the application you need to execute the following steps:
- Click on the Browse button in the Select Banner Image field and browse a Banner Image file as per your choice. Click on the Set button to upload the image.
- Click on the Browse button in the Select Login Image field to browse a Login Image file as per your choice. Click on the Set button to upload the image.
GUI Rebranding
## 14. Captcha Settings
You can enable captcha on the login pages and other self-service activity pages to ensure more authenticity and an added layer of security.
Select the first checkbox to enable captcha on the Admin Login page.
For enabling captcha on rest of the options, first select the respective domain.
- Select the second checkbox to enable captcha on the User Login page.
- Select the third checkbox to enable captcha on the Unlock Account operation page.
- Select the fourth checkbox to enable captcha on the Reset Password operation page.
Captcha Settings
## 15. Uninstalling the Solution
To remove Lepide Active Directory Self Service, follow the instructions below:
- Click Start , go to Control Panel/Settings . The Control Panel window appears.
- Double click the Add or Remove Programs icon or the Program and Features option (Windows 8 and above). A list of the programs installed on your computer appears.
- Select Lepide Active Directory Self Service and click the Uninstall button. A backup instruction message appears onscreen before un-installing the software.
Uninstall
- Click the Yes button to take a backup at your preferred location and click Ok .
Browse for Folder
Confirm Uninstallation
- Click Yes to start the un-installation process.
- The uninstallation process is in progress.
Uninstall Status
- The solution confirms whether you wish to keep the current settings or delete them. Click Yes/No as required.
Choose Whether to Keep the Current Settings
- Lepide Active Directory Self Service will be successfully uninstalled from your computer system.
Uninstall Confirmation
- To remove the remaining elements, delete its program installation folder manually and then empty the Recycle Bin as well.
- After following the steps above, Lepide Active Directory Self Service will be uninstalled successfully from your computer system.
## 16. License Activation
The free version of Lepide Active Directory Self Service offers a license for 50 Users only. When enrolling more than 50 Users, you will need to purchase additional licenses.
To purchase licenses, contact our sales team at sales@lepide.com .
If you are using the free version of the product, follow these steps to purchase a license and activate it following these steps:
- Open the web interface of software and login with administrator credentials
Login
- The Dashboard is the default screen that opens up.
Dashboard
- Go to the Support tab and click on License in the left pane.
License Details
- Click on the Request License link on the right-top corner. License request file is saved by default on this location: C:\Documents and Settings\User\My Documents\Downloads by the name of adss(alphanumeric code).request .
- Send this file to the Lepide Software sales team at sales@lepide.com .
- Lepide will send you a license activation file as per the license purchased.
- Save that file to the local disk.
Select License File
- Open software web-interface and Go to the Support, License page. And click on Browse button against the Select License File field.
- Locate and add the license activation file to the path provided.
: License Successfully Applied
- Click on the Apply button to activate the license. The following message appears.
- Click on OK and the license details will be displayed on the screen:
## More in Lepide Active Directory Self Service
- Prerequisites and Requirements - Lepide Active Directory Self Service (LADSS)

---

PAGE: Configuration Steps - Active Directory
FILE: kb-configuration-steps-active-directory.html

# Configuration Steps - Active Directory
## 1. Adding an Active Directory Component
The following steps will take you through the steps to add an Active Directory, Group Policy and Exchange Server component to the solution.
NOTE : Before continuing, ensure that the Pre-requisites and requirements to audit the domain are met.
Component Management Window
To add a component, from the Component Management window in the Lepide Main Console, click on the Active Directory icon:
A wizard will start with two configuration options available for adding a component. These are:
- Express Configuration : Add with minimal recommended settings.
- Advanced Configuration : Add with customizable advanced settings
### 1.1 Add a Component with Express Configuration
Configuration Type
- From the Configuration Type dialog box, select Express Configuration and click Next
- This takes you to the Domain Credentials dialog box
#### 1.1.1 Domain Credentials
In this section, you will provide details of the component to be added.
Add the Domain Credentials
- Domain Name or IP: Enter the domain name or its IP Address. Click to let the solution discover the current domain in which it is installed. This will auto-fill the domain name in the text box.
- Username: Enter the username in the format Username@domain.com . Ensure that you provide the complete username with the domain name.
- Password: Enter the correct password for the selected user.
- Auditing Method
- Without Agent: With this approach, there is no need to install agents on the Domain Controllers. The auditing will be done completely agentless by making real-time connections to the DCs. The least privilege configuration needs to use this approach as the agent can’t be installed with least privilege account.
NOTE : If you are configuring with least privileges. please select Without Agent .
- When the domain controllers are placed in different geographical locations which have slow network connections.
- When the event log retention size is smaller than 1 GB on the DCs.
Click Next once you have provided all the details for the Domain Credentials dialog box.
If native auditing is not enabled at the domain level by default, the following dialog box appears:
Configure Auditing
The user account will need at least Schema Admin permission to enable the auditing automatically. You can temporarily elevate the permissions of the user account to Schema Admins and then click Yes , to enable the auditing automatically.
Or you can click No , if you wish to do it later manually with the help of our Advanced Configuration guide.
Click Yes, Software can make required changes (only if the permission of the user account is elevated to Schema Admins)
The following dialog box will be displayed:
Enable Auditing
Server Name or IP : Enter either the IP Address of the primary domain controller or the name of the domain.
Then select any of the following options:
- Create New GPO (Recommended): Select this to create a new Group Policy Object . Once selected, you need to provide the name of new Group Policy to be created.
Click OK to create a new Group Policy at the domain to enable the auditing.
- Select GPO: This option lets you select a Group Policy Object to enable auditing. Select this option to enable the adjoining section.
Creating a New Group Policy
Select a Group Policy Object
Perform the following steps to select an existing Group Policy.
- If a Group Policy is not listed here, you can click to rescan the domain for an updated set of Group Policies.
- You cannot select Default Domain Controller Group Policy or Default Domain Group Policy to enable the auditing using Lepide Data Security Platform. If you try to do this, the following error message appears on the screen:
Error Message while Enabling Auditing at Default Domain Controller Policy
- Select a custom Group Policy created at the Domain Level or Domain Controller Level upon which the auditing setting must be applied.
- Make sure to check the Create a backup of selected Group Policy Object before enable auditing box if you are enabling the auditing on an existing Group Policy. This backup allows you to restore the previous default Domain Controller Policy if any issue persists after enabling the auditing.
- To avoid such an issue, create a new Domain Controller Policy to enable the auditing.
- Click OK . The software tries to enable the auditing and create the backup of the selected group policy on the server in the %systemdrive%\Windows\Lepide\GPOBKP_24-01-2017 18_13_35\ folder.
- Here, 24-01-2017 will be replaced with the date and 18_13_35 will be replaced with the time when you have clicked OK to enable auditing on the selected policy.
- If you face any issue in future, you can use this backup to restore the policy to an earlier state. Refer to the Advanced Configuration Guide to restore the group policy.
You will need to wait a short time until the auditing is enabled.
If there is a problem enabling the audit, you may receive the following or another error message:
Error Message
In the case of the above error or a different problem, you will have to enable the auditing settings manually on the Windows Server.
In this case, please select No from the next dialog box and proceed further.
Please refer to the Advanced Configuration Guide for information on enabling the auditing settings manually.
Once auditing is enabled, the solution displays the next step to configure the auditing.
### 1.2 Advanced Domain Configuration
Advanced Domain Configuration
All domain controllers in the domain will be listed here. You can select which modules are required:
### 1.3 Enable Auditing
Check or uncheck the following options to enable or disable auditing, backup snapshots and Health Monitoring.
- Audit Active Directory: Enable/disable the Auditing of Active Directory.
- Audit Group Policy: Enable/disable the Auditing of Group Policy Objects.
- Audit Exchange Server: Enable/disable the Auditing of Exchange Server.
- Non-owner Mailbox Auditing: Enable/disable the mailbox access auditing of non-owner users and owners.
- Health Monitoring: Enable/disable the Health Monitoring of Active Directory and Exchange Servers.
- Active Directory Backup: Enable/disable the backup snapshot feature to create snapshots of Active Directory.
- Group Policy Backup: Enable/disable the backup snapshot feature to create snapshots of Group Policy Objects.
To configure these components, please refer to the Advanced Configuration Guide .
Click Next to continue.
### 1.4 IP Settings
IP Settings
Please verify the IP Addresses resolved by the solution in this wizard.
If the field is blank or IP Address is wrong, double click the cell containing IP Address to make this field editable. Enter the correct IP Address and press the ENTER key.
You can click icon to restore the default options for this step.
You can also select the preferred domain controller, to which the calls related to backup snapshots will be sent.
NOTE : The selected domain controller should be located nearby to the application server, so that the actions related to these calls can be performed first. You can also select a domain controller which is comparatively idle or has lesser load.
If there is a long list of domain controllers, then you can use the top filtration row to filter for the required domain controllers that have to be modified.
The following image shows an example:
List of Domain Controllers
When finished click Next to continue.
### 1.5 Database Settings
In this step, you need to provide the details of SQL Server and database that will be used to store the audit data. The solution lets you connect both to a locally hosted or a networked SQL Server.
Database Settings
Provide the SQL Server username and password to allow the solution to access SQL using these credentials.
NOTE : Here, the selected user should have dbcreator role in SQL Server.
Provide the database name where the Lepide Data Security Platform will store the auditing logs.
NOTE : Lepide Data Security Platform connects to a database created by the solution itself. The solution alerts when you try to use an existing database.
If you are using the solution for the first time, you can provide a name for the new database that will be created with the solution. In the case of reinstallation, you can use a database created earlier by the solution.
You must test the connection between the solution and the selected SQL Server. This helps to authenticate the database connection.
Click Test Connection.
It displays either an error if failed to connect or the following message confirming the successful connection.
Test Connection is Successful
Click Finish to add the domain with the above settings.
A message box to restart the solution appears on the screen:
Restart the Solution
## More in Active Directory
- Prerequisites and Requirements - Active Directory
- Configuring with Least Privileges - Active Directory

---

PAGE: Configuration Steps - AWS S3
FILE: kb-configuration-steps-aws-s3.html

# Configuration Steps - AWS S3
Access keys are long-term credentials for an AWS Identity and Access Management (IAM) user or the AWS account root user. Access keys consist of two parts: an access key ID (for example, AKIAIOSFODNN7EXAMPLE) and a secret access key (for example, wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY). You must use both the access key ID and secret access key together to authenticate your requests.
## 1. How to Manage Access Keys for your AWS Account
Follow these steps to manage access keys for your AWS account. For information about managing access keys for IAM users, see Managing Access Keys for IAM Users in the IAM User Guide.
### 1.1 To create, disable, or delete an access key for your AWS account root user
Use your AWS account email address and password to sign in to the AWS Management Console as the AWS account root user.
If you previously signed in to the console with IAM user credentials, your browser might remember this preference and open your account-specific sign-in page. You cannot use the IAM user sign-in page to sign in with your AWS account root user credentials. If you see the IAM user sign-in page, choose Sign-in using root user credentials near the bottom of the page to return to the main sign-in page. From there, you can type your AWS account email address and password.
- On the IAM Dashboard page, choose your account name in the navigation bar, and then choose My Security Credentials .
- If you see a warning about accessing the security credentials for your AWS account, choose Continue to Security Credentials .
- Expand the Access keys (access key ID and secret access key) section.
- Choose your preferred action:
### 1.2 To create an access key:
- Choose Create New Access Key . Then choose Download Key File to save the access key ID and secret access key to a file on your computer. After you close the dialog box, you can't retrieve this secret access key again.
### 1.3 To disable an existing access key
- Choose Make Inactive next to the access key that you are disabling. To reenable an inactive access key, choose Make Active .
### 1.4 To delete an existing access key
- Before you delete an access key, make sure it's no longer in use. For more information, see Finding unused access keys in the IAM User Guide. You can't recover an access key after deleting it. To delete your access key, choose Delete next to the access key that you want to delete.
## More in AWS S3
- Pre-requisites and requirements - AWS S3
- Adding a Component - AWS S3

---

PAGE: Configuration Steps - Dell PowerScale (formerly Dell EMC Isilon)
FILE: kb-configuration-steps-dell-powerscale-formerly-dell-emc-isilon.html

# Configuration Steps - Dell PowerScale (formerly Dell EMC Isilon)
## On this page
- 1. Add a Dell PowerScale Component
- 2. Editing the EMC Server Credentials
This article takes you through the process of standard configuration of the Lepide Data Security Platform for Dell PowerScale. Please note that this was formerly called EMC Isilon and this product is still supported by Lepide.
## 1. Add a Dell PowerScale Component
- After you have installed the Solution and configured the Lepide service to run with administrative credentials, you can add an Dell PowerScale File Server for auditing.
Component Management Window
- From the Component Management window, under the Add Component section, click on the File Server icon to add this component to the solution.
- The File Server Settings Console dialog box is displayed:
File Server Console
- Windows File Server
- NetApp 7-Mode
- Netapp Cluster Mode
- EMC Server
- Nasuni Server
- Nutanix Server
- Click the Add File Server icon, select Single then select EMC Server (Dell PowerScale)
Add EMC Server
- The Add File Server wizard starts:
Add EMC Agent Server Details
- The default port is 8080
- Click the icon to see information about the Syslog Listing Port
- Add the User Name and Password
- Add the Share Access User Name and Password
- Click Next to go to the next step, to provide the details of SQL Server to create a database for storing auditing logs.
SQL Server Details to add EMC Server
- Enter the Server Name or click Browse to select the desired SQL Server.
- Windows Authentication: This mode can be selected if SQL Server is installed on the same computer where the solution is installed.
- SQL Server Authentication: Select this mode if SQL Server is installed on a remote or local computer. We recommend that this option is selected.
- Provide the username and password of a SQL user, who has sufficient rights to create the database.
- Enter a database name in the database name field to create a new database. You can also select an existing database created earlier by Lepide or another application.
- Click Next
- The Status dialog box is displayed:
Status
- Once complete, click Finish
- You will return to the Settings Console and the File Server will be listed with Auditing started:
Settings Console with File Server Installed
## 2. Editing the EMC Server Credentials
- To make changes to the credentials, right click on the File Server name and choose Properties
Properties Menu
- The Properties dialog box will be displayed:
Properties
- Make changes as required and click OK when finished
## More in EMC Server (Dell PowerScale)
- Prerequisites and Requirements - Dell PowerScale (formerly EMC Server)

---

PAGE: Configuration Steps - Dropbox
FILE: kb-configuration-steps-dropbox.html

# Configuration Steps - Dropbox
## Creating an Authentication Token
- Log into the Dropbox account that is to be audited
- Go to https://www.dropbox.com/developers/apps
- Click on Create app
- Select the options below:
- For Choose an API select Scoped Access
- For Choose the type of access you need select Full Dropbox
- For Name your app type a suitable name here. For example, LepideAudit
- Click on the Create App button
- Once the app is created, go to the permissions tab and select the following permissions: account_info.read, files,metadata.read, team_data.member, events.read and click on the Submit button
- Now switch to the Settings tab and the app information page appears with the details. Scroll down to the OAuth section and click on Generate to see the generated token.
- Save this token. When you add a Dropbox component, (explained in Section 3 of this Quick Start Guide) you will paste the token into the Authentication Token box on the Component Credential screen to validate the authentication.
## More in Dropbox
- Adding a component - Dropbox

---

PAGE: Configuration Steps - Entra ID (Azure AD)
FILE: kb-configuration-steps-entra-id-azure-ad.html

# Configuration Steps - Entra ID (Azure AD)
## On this page
- 1. Configure the Entra ID (Azure AD) Component
- 2. Permissions for the Auditing of Entra ID
## 1. Configure the Entra ID (Azure AD) Component
### 1.1 Register an App and Generate the Client ID and Secret Key for Entra ID (Azure AD) Auditing
- For information on this please use the following link and follow the steps described: Create or Update Client IDs and Secrets
NOTE: Copy the Client ID and Secret value for adding a Microsoft 365 component for Entra ID
- Click on the API permission tab for the given Client ID and select Add a Permission
## 2. Permissions for the Auditing of Entra ID
- Microsoft 365 Graph API’s, Office 365 Management API’s and select permission type(s) as detailed below:
Microsoft Graph API’s
AuditLog.Read.All | Application
Directory.Read.All | Application
Office 365 Management API’s
ActivityFeed.Read | Delegated
ActivityFeed.ReadDlp | Delegated
ActivityFeed.Read | Application
ActivityFeed.ReadDlp | Application
NOTE : Every permission change required must be granted admin consent
Now add the components with Client ID and Secret Key
## More in Entra ID (Azure AD)
- Prerequisites and Requirements - Entra ID (Azure AD)
- Configuring with Least Privilege for Entra ID
- Adding a Component - Entra ID (Azure AD)

---

PAGE: Configuration Steps - Exchange Online
FILE: kb-configuration-steps-exchange-online.html

# Configuration Steps - Exchange Online
## On this page
- 1. Configure the Exchange Online Component
- 2. Permissions for the Auditing Exchange Online
- 3. Assigning the Role to the Application
## 1. Configure the Exchange Online Component
### 1.1 Register an App and Generate the Client ID, Secret Key and ThumbPrint for Exchange Online Auditing
For information on this please use the following link and follow the steps described:
https://learn.microsoft.com/en-us/powershell/exchange/app-only-auth-powershell-v2?view=exchange-ps
Note : The user should copy Client ID and Thumbprint as needed for Login Information.
## 2. Permissions for the Auditing Exchange Online
- Microsoft 365 Graph API’s, Office 365 Management API’s and select permission type(s) as detailed below:
Microsoft Graph
MailboxSetting.Read | Application | For Enumerating the User Mailbox who has Exchange Online License for Auditing
User.Read.All | Application | For Enumerating the User Mailbox who has Exchange Online License for Auditing
Microsoft 365 Exchange Online
Exchange.ManageAsApp | Application | For Providing the Permission to Client Id and Secret Key to Manage Exchange as Application
Exchange.ManageAsApp | Delegated | For Enumerating the User Mailbox who has Exchange Online License for Auditing
MailboxSettings.ReadWrite | Delegated | Read and write all user mailbox settings
Microsoft 365 Management APIs
ActivityFeed.Read | Delegated | For Providing Permission to application to Read Activity Data of your Organization for Auditing.
ActivityFeed.Read | Application | For Providing Permission to application to Read Activity Data of your Organization for Auditing.
## 3. Assigning the Role to the Application
- Log into the Entra ID Portal ( https://portal.EntraID.com ) through Global Admin
- Select view button below Manage Microsoft Entra ID
- Under Roles and Administrators select Global Reader and double click on it to Add assignments
- In Add Assignments go to Select Member(s) then click add and select the newly created Application then click Next
- Then the Assignment Type will be eligible. Unlock permanently eligible and selection assignment duration and click Assign
- Under Roles and Administrators assign Exchange Administrator by following above steps.
NOTE : Global Reader: This is required for providing permission to the Application so that it can read different audit log events by using different technologies
## More in Exchange Online
- Prerequisites and Requirements - Exchange Online
- Configuring with Least Privilege - Exchange Online
- Adding a Component - Exchange Online

---

PAGE: Configuration Steps for Active Directory - Lepide Trust
FILE: kb-configuration-steps-for-active-directory-lepide-trust.html

# Configuration Steps for Active Directory - Lepide Trust
- To see what the Prerequisites and Requirements are for Active Directory, click here: Prerequisites and Requirements - Active Directory
- Have you added an Active Directory component? If not click here: Configuration Steps - Active Directory
- For information on configuring Active Directory with least privileges, click here: Least Privilege Configuration for Auditing
### 1. Add a Data Set for Active Directory
- From the Settings Screen
- Select the Current Permission Scan Settings option
Current Permission Scan Sett
- Create a new Data Set Profile by clicking the (+) icon and give the Data Set a name
- Click Next
Add a Data Set Name
- The Component and Server Information dialog box is displayed:
Component and Server Information
- From the Component Name drop-down menu, select Active Directory
- Scan Active Directory
- Scan Group Policy
- Select the domain(s) to scan Active Directory
The Scan Options dialog box is displayed:
Scan Options
- Scan Now: Check this box to start the Permission scan immediately
- Schedule Scan: Check this box and click Change Schedule to specify a time to run the scan
- Scan on Remote Agent: Check this box to run the Scan on a Remote Agent. This is explained further in the following section.
- Click Finish
#### 1.1 Running a Permission Scan using a Remote Agent
A permission scan can be configured to run using a remote agent. This can be done while setting up a new profile or when modifying a profile and is explained as follows:
- From the Add a Data Set Wizard, in the Scan Options dialog box, there is a check box for Scan on Remote Agent :
Permission Scanning Options
- Check this box to run the permission scan on a remote agent
- Once the Scan on Remote Agent box is checked, the Agent Location/IP option becomes available to enter the IP/Agent Location
- There is also a icon next to the Agent Location/Ip option
- Click on the icon and an Add Agent dialog box will be displayed with four fields: IP Address, Agent Path, Username, Password:
Add Agent
- Enter the Agent details and click OK when finished
## More in Active Directory - Lepide Trust
- Prerequisites and Requirements - Active Directory - Lepide Trust
- Adding a Component for Active Directory - Lepide Trust
- Configuring with Least Privilege for Active Directory - Lepide Trust

---

PAGE: Configuration Steps for Entra ID (Azure AD) - Lepide Trust
FILE: kb-configuration-steps-for-entra-id-azure-ad-lepide-trust.html

# Configuration Steps for Entra ID (Azure AD) - Lepide Trust
## On this page
- 1. Configure the Entra ID (Azure AD) Component
- 2. Add a Data Set for Azure Active Directory
- To see what the Prerequisites and Requirements are for Entra ID, click here: Prerequisites and Requirements - Entra ID (Azure AD)
- Have you added an Entra ID component? If not click here: Adding a Component - Entra ID (Azure AD)
- For information on configuring Entra ID with least privileges, click here: Least Privilege Configuration for Auditing
## 1. Configure the Entra ID (Azure AD) Component
### 1.1 Register an App and Generate the Client ID and Secret Key for Entra ID (Azure AD) Current Permissions Analysis (CPA)
- For information on this please use the following link and follow the steps described: Create or Update Client IDs and Secrets
NOTE: Copy the Client ID and Secret value for adding a Microsoft 365 component for Entra ID
- Click on the API permission tab for the given Client ID and select Add a Permission
### 1.2 Permissions for Current Permissions Analysis (CPA)
Exchange.ManageAsApp | Application
NOTE: Every permission change required must be granted admin consent
Now add the components with Client ID and Secret Key Analysis for Azure
## 2. Add a Data Set for Azure Active Directory
NOTE: The data set for Azure Active Directory is added in the main console and the steps to do this are explained below. The output reports are only available in the Web Console.
- From the Settings Screen
- Select the Current Permission Scan Settings option:
Current Permission Scan Settings
- Create a new Data Set Profile by clicking the (+) icon and give the Data Set a name
Add a Data Set Name
- Click Next
- Select Azure AD and add the Credentials:
Add Component and Server Information
- Click Validate Credentials and the Credentials will validate:
Validate Credentials
- Once the Credentials are Successfully verified, the Scan options dialog is displayed:
Scan Options
- Scan Now: Check this box to start the Permission scan immediately
- Schedule Scan: Check this box and click Change Schedule to specify a time to run the scan
- Scan on Remote Agent: Check this box to run the Scan on a Remote Agent. This is explained further in the following section.
#### Running a Permission Scan using a Remote Agent
A permission scan can be configured to run using a remote agent. This can be done while setting up a new profile or when modifying a profile and is explained as follows:
- From the Add a Data Set Wizard, in the Scan Options dialog box, there is a check box for Scan on Remote Agent :
Permission Scanning Options
- Check this box to run the permission scan on a remote agent
- Once the Scan on Remote Agent box is checked, the Agent Location/IP option becomes available to enter the IP/Agent Location
- There is also a icon next to the Agent Location/Ip option
- Click on the icon and an Add Agent dialog box will be displayed with four fields: IP Address, Agent Path, Username, Password:
Add Agent
- Enter the Agent details and click OK when finished
## More in Entra ID - Lepide Trust
- Prerequisites and Requirements - Entra ID (Azure AD) - Lepide Trust
- Adding a Component for Entra ID (Azure AD) - Lepide Trust
- Configuring with Least Privilege for Entra ID (Azure AD) - Lepide Trust

---

PAGE: Configuration Steps for Exchange Online - Lepide Trust
FILE: kb-configuration-steps-for-exchange-online-lepide-trust.html

# Configuration Steps for Exchange Online - Lepide Trust
## On this page
- 1. Configure the Exchange Online Component
- 2. Add a Data Set for Exchange Online
- To see what the Prerequisites and Requirements are for Exchange Online, click here: Prerequisites and Requirements - Exchange Online
- Have you added an Exchange Online component? If not click here: Adding a Component - Exchange Online
- For information on configuring Exchange Online with least privileges, click here: Least Privilege Configuration for Auditing
## 1. Configure the Exchange Online Component
### 1.1 Permissions for Current Permissions Analysis
For Office 365 Exchange Online
Exchange.ManageAsApp | Application | For Providing the Permission to Client Id and Secret key to Manage Exchange as Application | Role: Exchange Administrator
## 2. Add a Data Set for Exchange Online
- From the Settings Screen
- Select the Current Permission Scan Settings option:
Current Permission Scan Settings
Add a Data Set Name
- Create a new Data Set Profile by clicking the (+) icon and give the Data Set a name
- Click Next
- Select Exchange Online and Add the Credentials as specified below:
Add Component and Server Information
- The Credentials will validate:
Validate Credentials
- Once the Credentials are Successfully verified, the Scan Options dialog box is displayed:
Scan Options
- Scan Now: Check this box to start the Permission scan immediately
- Schedule Scan: Check this box and click Change Schedule to specify a time to run the scan
- Scan on Remote Agent: Check this box to run the Scan on a Remote Agent. This is explained further in the following section.
- Click Finish
### 2.1 Running a Permission Scan using a Remote Agent
A permission scan can be configured to run using a remote agent. This can be done while setting up a new profile or when modifying a profile and is explained as follows:
- From the Add a Data Set Wizard, in the Scan Options dialog box, there is a check box for Scan on Remote Agent :
Permission Scanning Options
- Check this box to run the permission scan on a remote agent
- Once the Scan on Remote Agent box is checked, the Agent Location/IP option becomes available to enter the IP/Agent Location
- There is also a icon next to the Agent Location/Ip option
- Click on the icon and an Add Agent dialog box will be displayed with four fields: IP Address, Agent Path, Username, Password:
Add Agent
- Enter the Agent details and click OK when finished
## More in Exchange Online - Lepide Trust
- Prerequisites and Requirements - Exchange Online - Lepide Trust
- Configuring with Least Privilege for Exchange Online - Lepide Trust
- Adding a Component for Exchange Online - Lepide Trust

---

PAGE: Configuration Steps for OneDrive - Lepide Trust
FILE: kb-configuration-steps-for-onedrive-lepide-trust.html

# Configuration Steps for OneDrive - Lepide Trust
## On this page
- 1. Configure the OneDrive Component
- 2. Add a Data Set for OneDrive
- To see what the Prerequisites and Requirements are for OneDrive, click here: Prerequisites and Requirements - OneDrive
- Have you added an OneDrive component? If not click here: Adding a Component - OneDrive
- For information on configuring OneDrive with least privileges, click here: Least Privilege Configuration for Auditing
## 1. Configure the OneDrive Component
### 1.1 Steps to Generate the Client ID and Secret Key for OneDrive Current Permissions Analysis (CPA)
- For information on this please use the following link and follow the steps described: Create or Update Client IDs and Secrets
NOTE: Copy the Client ID and Secret Value for adding an Office 365 component for OneDrive.
### 1.2 Permissions for Current Permissions Analysis for OneDrive
Office 365 SharePoint Online
Sites.FullControl.All | Application
User.Read.All | Application
Microsoft Graph API’s
Files.Read.All | Application
Sites.Read.All | Application
## 2. Add a Data Set for OneDrive
From version 21.1 onwards, the Lepide Data Security Platform is offering a capability to scan the permissions for OneDrive users as well. The component should be added for auditing in the solution to do a permission scan. Please follow the steps below to scan OneDrive for the permissions:
- Go to the Settings Page and click on Current Permission Scan Settings .
- Click on the icon and create a new Dataset for OneDrive.
Add Data Set
- In the next window, select the component name as OneDrive for Business:
Select OneDrive for Business
- Tenant URL
- The Username and Password (User must be Global admin)
- Now click to refresh the User account URL list
Add Details and Refresh
- Select the URL from the list and click Next :
Select URL
- Select the Scan Now option or Schedule Scan as per your requirements
- Click Finish
Scan Options
- The Data Set should be visible on the Current Permission Scan Settings Page:
Current Permission Scan Settings
## More in OneDrive - Lepide Trust
- Prerequisites and Requirements - OneDrive - Lepide Trust
- Configuring with Least Privilege for OneDrive - Lepide Trust
- Adding a Component for OneDrive - Lepide Trust

---

PAGE: Configuration Steps for SharePoint Online - Lepide Trust
FILE: kb-configuration-steps-for-sharepoint-online-lepide-trust.html

# Configuration Steps for SharePoint Online - Lepide Trust
- To see what the Prerequisites and Requirements are for SharePoint Online, click here: Prerequisites and Requirements - SharePoint Online
- Have you added an SharePoint Online component? If not click here: Adding a Component - SharePoint Online
- For information on configuring SharePoint Online with least privileges, click here: Least Privilege Configuration for Auditing
## 1. Configure the SharePoint Online Component
### 1.1 Steps to Generate the Client ID & Secret Key for SharePoint Online Current Permissions Analysis
- For information on this please use the following link and follow the steps described: Create or Update Client IDs and Secrets
NOTE: Copy the Client ID and Secret Value for adding an Office 365 component for OneDrive.
### 1.2 Permissions for Current Permission Analysis (CPA) of SharePoint Online
Office 365 SharePoint Online
Sites.FullControl.All | Application
User.ReadWrite.All | Application
Office 365 Management API’s
ActivityFeed.Read | Delegated
ActivityFeed.ReadDlp | Delegated
ActivityFeed.Read | Application
ActivityFeed.ReadDlp | Application
Now, create a dataset in Current Permission Scan Settings and scan it
## More in SharePoint Online - Lepide Trust
- Prerequisites and Requirements - SharePoint Online - Lepide Trust
- Configuring with Least Privilege for SharePoint Online - Lepide Trust
- Adding a Component for SharePoint Online - Lepide Trust

---

PAGE: Configuration Steps for Windows File Server - Lepide Trust
FILE: kb-configuration-steps-for-windows-file-server-lepide-trust.html

# Configuration Steps for Windows File Server - Lepide Trust
- To see what the Prerequisites and Requirements are for Windows File Server, click here: Pre-requisites and Requirements - Windows File Server
- Have you added a Windows File Server component? If not click here: Configuration Steps - Windows File Server
- For information on configuring Windows File Server with least privileges, click here: Least Privilege Configuration for Auditing
### 1. Add a Data Set for File Server
- From the Settings Screen
- Select the Current Permission Scan Settings option
Current Permission Scan Settings
- Create a new Data Set Profile by clicking the (+) icon and give the Data Set a name
Add a Data Set Name
- Click Next
- Choose File Server as the Component Name
- Click on the (+) icon
Add Component and Server Information
- Choose All Shares
Choose All Shares from the Menu
- Select the File Server from the list for which you want to add the All Shares option and click OK
Select the File Server(s)
The Database Mapping dialog box will be displayed:
Database Mapping
The Permission Scanning Options dialog box will be displayed:
Permission Scanning Options
- Scan Now: Check this box to start the Permission scan immediately
- Schedule Scan: Check this box and click Change Schedule to specify a time to run the scan
- Scan on Remote Agent: Check this box to run the Scan on a Remote Agent. This is explained further in the following section.
- Click Ok
#### 1.1 Running a Permission Scan using a Remote Agent
A permission scan can be configured to run using a remote agent. This can be done while setting up a new profile or when modifying a profile and is explained as follows:
- From the Add a Data Set Wizard, in the Scan Options dialog box, there is a check box for Scan on Remote Agent :
- Check this box to run the permission scan on a remote agent
- Check the Scan on Remote Agent box and add the information for the three fields which are: Domain Controller, User Name and Password.
- Click Finish
## More in Windows File Servers - Lepide Trust
- Prerequisites and Requirements - Windows File Servers- Lepide Trust
- Configuring with Least Privilege for Windows File Servers - Lepide Trust
- Adding a Component for Windows File Server - Lepide Trust

---

PAGE: Configuration Steps - Google Workspace
FILE: kb-configuration-steps-google-workspace.html

# Configuration Steps - Google Workspace
## 1. Steps to Register an App and Generate the Client ID and Client Secret Key for Google Workspace
### 1.1 Enable Google APIs and Create a Project
- Go to the Google Cloud Console ( https://console.developer.google.com/start/api?id=appactivity )
- Sign in with your Google Workspace (GSuite) account
- Click on the Select a project dropdown (top left) and click New Project
- Name your project and click Create
- Once the project is created, select it from the project list
### 1.2 Enable the Required APIs
( https://console.cloud.google.com/apis/library?project= )
- In the Cloud Console, go to APIs & Services > Library
- Search for the API you need (Google Drive API and Admin SDK API )
- Click on the API and then Enable it
### 1.3 Create OAuth Credentials
- Navigate to APIs & Services > Credentials
- Click Create Credentials > OAuth Client ID
- Click Configure Consent Screen
- Select Internal (for GSuite users) or External (for public apps)
- Fill in required fields (App Name, Support Email, Developer Contact)
- Add scopes if needed (like Gmail, Drive, etc.)
- Click Save and Continue
### 1.4 Navigate to Credentials
- Click on the Navigation Menu (☰) (top-left corner)
- Go to APIs & Services > Credentials.
### 1.5 Click "Create Credentials":
- Select OAuth Client ID
### 1.6 Find "Application Type" :
- You will see a section labeled Application Type
- Web application → For web-based apps
- Desktop app → For local applications
- Android → For mobile apps on Android
- iOS → For iPhone/iPad apps
### 1.7 Get Client ID and Secret Key
After creation, you will see a dialog box with:
- Client ID
- Client Secret
- Copy these and store them securely .
- You can also download them as a JSON file for API authentication.
## More in Google Workspace
- Adding a Component - Google Workspace

---

PAGE: Configuration Steps - Lepide Identify
FILE: kb-configuration-steps-lepide-identify.html

# Configuration Steps - Lepide Identify
## On this page
- 1. Accessing the Data Discovery and Classification Module
- 2. Configuring SQL Server Settings
- 3. Selecting or Creating the Classification Database
- 4. Understanding Classification Hierarchy
- 5. Verifying Database Connectivity
- 6. Final Verification
## 1. Accessing the Data Discovery and Classification Module
- Open the Lepide Data Security Platform console.
- From the left-hand navigation pane, select Data Discovery and Classification
- The main Data Discovery and Classification screen will appear.
Data Discovery and Classification Screen
## 2. Configuring SQL Server Settings
- Click the Settings icon on the top right corner of the Data Discovery and Classification screen.
- Enter the SQL Server IP Address or select it using the browse option.
- Windows Authentication Or SQL Server Authentication with valid credentials.
- Click Test Connection to verify SQL connectivity.
SQL Server Settings
- Once the test succeeds, click OK to proceed.
Successful Connection Message
## 3. Selecting or Creating the Classification Database
- Choose an existing database from the dropdown list Or Click Create New Database to generate a new one for classification data
- (Optional) Check Import previously classified files information if migrating from an older setup.
- Click OK to save and close the dialog box.
## 4. Understanding Classification Hierarchy
The DDC module identifies sensitive data based on defined patterns , tags , templates , and profiles . Each element works as a building block in the classification process.
### 4.1 Patterns
- Patterns are the smallest unit of classification.
- They are strings or regular expressions (RegEx) used to detect specific data types like credit card numbers, passport IDs, or postcodes.
- DDC comes with prebuilt patterns, but you can also create custom ones.
Patterns Tab
### 4.2 Tags
- A Tag groups related patterns under one label.
- This makes it easier to manage multiple related data identifiers.
Tags Tab
### 4.3 Templates
- Templates hold one or more Tags.
- You can group Tags into a broader category such as Financial Data or Personal Identifiers .
- Templates allow you to classify large data sets based on their business relevance.
Templates Tab
### 4.4 Profiles
- A Profile is the top layer of the DDC structure.
- It contains one or more Templates and applies them to a scanning target (such as a file server or SharePoint site).
- Profiles let you run targeted classification jobs and monitor their progress.
Profiles Tab
## 5. Verifying Database Connectivity
After saving settings:
- The platform will attempt to establish communication between the DDC Agent and the configured SQL Server .
- Ensure both systems are online and reachable on the configured port (default 1433 ).
If the connection test fails, check authentication credentials, SQL service status, and firewall configuration.
## 6. Final Verification
After configuration:
- The DDC dashboard will display an Active SQL Connection indicator.
- You can now proceed to create new classification profiles for supported platforms (e.g., Windows File Server, SharePoint, Exchange, etc.).
- All classification patterns, tags, templates, and profiles are stored in the connected SQL database.
- Only users with administrative rights can create or modify classification structures.
- Review the existing templates before creating new ones to avoid duplication.
## More in Step 2 - Lepide Identify (Discovery & Classification)
- Pre-Requisites and Requirements - Lepide Identify
- Configuration for Preview
- Creating a New Profile for Windows File Server - Lepide Identify
- Creating a New Profile for Other Platforms - Lepide Identify
- Data Discovery and Classification Reports
- How to Trial and Deploy our DDC
- Files Skipped Due to Size Report

---

PAGE: Configuration Steps - Microsoft Copilot
FILE: kb-configuration-steps-microsoft-copilot.html

# Configuration Steps - Microsoft Copilot
## On this page
- 1. Configure the Microsoft Copilot Component
- 2. Permissions for the Auditing of Copilot
- 3. Assigning the eDiscovery Manager Role in Microsoft Purview
- 4. Steps to Install the Online PowerShell Module
## 1. Configure the Microsoft Copilot Component
### 1.1 Register an App and Generate the Client ID and Secret Key for Microsoft Copilot Auditing
- For information on this please use the following link and follow the steps described: Create or Update Client IDs and Secrets
NOTE: The user should copy Client ID and Secret Key as needed for Login Information
- Click on the API Permission Tab for the given Client ID, click on Request API Permissions
## 2. Permissions for the Auditing of Copilot
- Microsoft 365 Graph API’s, Office 365 Management API’s and select permission type(s) as detailed below:
Office 365 Management APIs
ActivityFeed.Read | Delegated
ActivityFeed.ReadDlp | Delegated
ActivityFeed.Read | Application
ActivityFeed.ReadDlp | Application
Microsoft Graph Permissions
AuditLog.Read.All | Delegated
AuditLog.Read.All | Application
AuditLogsQuery-OneDrive.Read.All | Application
AuditLogsQuery-SharePoint.Read.All | Application
AuditLogsQuery.Read.All | Application
Directory.Read.All | Application
Files.Read.All | Application
InformationProtectionPolicy.Read.All | Application
Organization.Read.All | Application
User.Read.All | Application
AiEnterpriseInteraction.Read.All | Application
Grant Admin consent for Domain (Lepide Data Security Software) after API Permissions selection
NOTE: Every Permission change required must be granted Admin Consent for a given Domain.
NOTE: The user should be a member of the EDiscovery Manager Role to run a Content Search and Export query using PowerShell. This role should be assigned to the user whose email address was provided at the time of Copilot configuration.
## 3. Assigning the eDiscovery Manager Role in Microsoft Purview
Follow the steps below to assign the eDiscovery Manager role to a user in Microsoft Purview:
Steps to Assign the Role:
- Open your web browser and navigate to Microsoft Purview
- Go to Settings
- Select Roles and Scope
- Click on Role Group
- Locate and select eDiscovery Manager
- Click Edit
- Click on Choose Users
- Select the users whom you want to assign the role
- Click Select
- Click Next
- Ensure that the Manage eDiscovery Manager role is assigned
- Click Save to finalize the role assignment
By following the above steps, you can successfully assign the eDiscovery Manager role to the necessary users in Microsoft Purview.
## 4. Steps to Install the Online PowerShell Module
- Run the following commands firstly in Windows PowerShell(x86) then in Windows PowerShell
- Get-ExecutionPolicy
- Set-ExecutionPolicy RemoteSigned
- Get-Module -ListAvailable -Name NuGet
## More in Microsoft Copilot
- Prerequisites and Requirements - Microsoft Copilot
- Configuring with Least Privilege for Microsoft Copilot
- Adding a Component - Microsoft Copilot

---

PAGE: Configuration Steps - Microsoft Teams
FILE: kb-configuration-steps-microsoft-teams.html

# Configuration Steps - Microsoft Teams
## On this page
- 1. Configure the Microsoft Teams Component
- 2. Permissions for the Auditing of Teams
## 1. Configure the Microsoft Teams Component
### 1.1 Register an App and Generate the Client ID and Secret Key for Microsoft Teams Auditing
- For information on this please use the following link and follow the steps described: Create or Update Client IDs and Secrets
NOTE: Copy the Client ID and Secret value for adding Microsoft 365 component for Teams
- Click on the API permission tab for the given Client ID and select Add a Permission
## 2. Permissions for the Auditing of Teams
- Microsoft 365 Graph API’s, Microsoft 365 Management API’s and select permission type(s) as detailed below:
Microsoft 365 Management API’s
ActivityFeed.Read | Delegated
ActivityFeed.ReadDlp | Delegated
ActivityFeed.Read | Application
ActivityFeed.ReadDlp | Application
Microsoft Graph API’s
AuditLog.Read.All | Application
NOTE: Every permission change required must be granted admin consent. Now add the components with Client ID and Secret Key
Now add the components with Client ID and Secret Key
## More in Microsoft Teams
- Prerequisites and Requirements - Microsoft Teams
- Configuring with Least Privilege for Microsoft Teams
- Adding a Component - Microsoft Teams

---

PAGE: Configuration Steps - Nasuni
FILE: kb-configuration-steps-nasuni.html

# Configuration Steps - Nasuni
### 1. Add a Nasuni Component
After you have installed the Solution and configured the Lepide service to run with administrative credentials, you can add a Nasuni File Server for auditing.
Component Management Window
- From the Component Management window, under the Add Component section, click on the File Server icon to add this component to the solution.
The File Server Settings Console dialog box is displayed:
File Server Console
- Windows File Server
- NetApp Filer
- EMC Isilon
- Nasuni
- Click the Add File Server icon, select Single then select Nasuni .
Option to Add Nasuni File Server
- The Add File Server wizard starts:
NMC and Filer Information
- Select the required communication protocol: Syslog or AMQP
If Syslog is selected:
Enter the required details in the NMC File Server Configuration section.
- NMC Credentials
Enter the following NMC details:
o NMC Server Name/IP Address
o Syslog Listening Port
o Username
o Password
- Filer Credentials
o Share Access Filer Name/IP Address
If AMQP is selected:
NMC, Filer and AMQP Information
o AMQP Listening Port
Enter the following Share Access details:
o Filer Name/IP Address
- RabbitMQ Credentials
Enter the following RabbitMQ/AMQP details:
o AMQP SSL Certificate
o Host Name/IP Address
NMC, Filer and AMQP Details
- Click Next to go to the next step, to provide the details of SQL Server to create a database for storing auditing logs.
SQL Server Details to add Nasuni
- Enter the Server Name or click Browse to select the desired SQL Server.
- Windows Authentication: This mode can be selected if SQL Server is installed on the same computer where the solution is installed.
- SQL Server Authentication: Select this mode if SQL Server is installed on a remote or local computer. We recommend that this option is selected.
- Provide the username and password of a SQL user, who has sufficient rights to create the database.
- Enter a database name in the database name field to create a new database. You can also select an existing database created earlier by Lepide or another application.
- Click Next
The Status dialog box is displayed:
Status
- Once complete, click Finish
- You will return to the Settings Console and the File Server will be listed with Auditing started:
Settings Console with File Server Installed
### 2. Editing the Nasuni Credentials
- To make changes to the credentials, right click on the File Server name and choose Properties
Properties Menu
The Properties dialog box will be displayed:
Properties
- Make changes as required and click OK when finished
## More in Nasuni
- Prerequisites and Requirements - Nasuni

---

PAGE: Configuration Steps - NetApp
FILE: kb-configuration-steps-netapp.html

# Configuration Steps - NetApp
## On this page
- 1. Add a NetApp 7-Mode Component
- 2. Add a Netapp Cluster Mode Component
- 3. Steps after Adding a File Server Component
## 1. Add a NetApp 7-Mode Component
After you have installed the Solution and configured the Lepide service to run with administrative credentials, you can add a NetApp File Server for auditing.
Component Management Window
From the Component Management window, under the Add Component section, click on the File Server icon to add this component to the solution.
The File Server Settings Console dialog box is displayed:
File Server Console
- Windows File Server
- NetApp Filer
- Click the Add File Server icon, select Single then select NetApp 7-Mode .
Option to Add Netapp 7-Mode File Server
- The Add File Server wizard starts:
Select File Server Type
- Either enter the name or IP Address of NetApp Filer Name manually or click Add to select a NetApp Filer from the network.
Select a NetApp Filer
- Here, you can select a domain name and click Find to list the available Filers in it.
- Select a NetApp Filer and click OK .
- After the required NetApp Filer is selected, enter the login credentials of a NetApp Administrator to add it.
- Click Next to go to the next step, to provide the details of SQL Server to create a database for storing auditing logs.
SQL Server Details to add NetApp Filer
- Click the Server Name dropdown to select the desired SQL Server.
- Windows Authentication: This mode can be selected if SQL Server is installed on the same computer where the solution is installed.
- SQL Server Authentication: Select this mode if SQL Server is installed on a remote or local computer. We recommend that this option is selected.
- Provide the username and password of a SQL user, who has sufficient rights to create the database.
- Enter a database name in the database name field to create a new database. You can also select an existing database created earlier by Lepide or another application.
- Click Next
- The NetApp Agent Information dialog box is displayed:
NetApp Agent Information
- Enter the details of the system where you wish to install the agent to collect the changes from NetApp Filer.
NOTE: You can install the agent on another system apart from NetApp Filer. However, it is important to note that the agent can only be installed on any one client system or the domain controller. We recommend that you do not to install it on workgroup computers and the agent is installed only on the domain connected Windows Computer and not on NetApp Filer.
- Enter the name or IP Address of the agent system.
- Provide the Username and Password of an administrator of the agent system to allow access to the software to install the agent.
NOTE: The provided user should be a member of Administrators , Domain Admins , Group Policy Creator Owners , Enterprise Admins , and Schema Admins groups, at the agent system, to enable the auditing of NetApp Filer. If the above rights are not assigned to the user, then follow the steps below:
- Open Active Directory Users and Computers .
- Select User Properties .
- Go to Member Of , Add Group .
- Administrators
- Domain Admins
- Group Policy Creator Owners
- Enterprise Admins
- Schema Admins
- Click Apply and OK
- Asynchronous: This option is quick, but it cannot capture security details. It captures the security events but does not show details.
- Synchronous: This option captures security details, but the process slightly slows down the performance of the Filer.
NOTE: If you need the Permission Analysis of NetApp Filer, we recommend using synchronous mode to connect to NetApp Filer.
- Certain changes are required in the Local Security Policies to allow the software to audit Filers. The software provides a checkbox to make such changes automatically from its end.
- If you do not want to go for automatic changes or face an error in applying these changes automatically, then uncheck this option and make these manually.
- Click the checkbox to make the changes automatically. The software displays the list of required changes in the next screen and reconfirms it.
List of Changes to be made for Auditing NetApp Filer
- If you click No , then the changes will not be made, but still, the agent will be installed. Because of no agent installation, the audit reports will not be generated in this case.
- To generate the audit reports after clicking No , you must make these changes manually.
Installing the Agent for NetApp Filer
- Click Finish to complete the process.
## 2. Add a Netapp Cluster Mode Component
Follow the steps below to add NetApp Cluster Mode for auditing.
- Click the Add File Server button on the toolbar and click NetApp Filer .
Option to Add File Server
- You can also click the icon in the Right Panel, go to NetApp Filer sub-menu and click NetApp Cluster-Mode .
- The Wizard to add NetApp Cluster Mode is displayed:
Wizard to Add NetApp Cluster Mode
- Domain Name: Enter the name or IP Address of the domain, where the NetApp Cluster Mode is located, in the Domain text field.
- User Name: Enter the name of a user, who is a member of Domain Admins group.
- Password : Enter the password of the selected user.
- Check the Box which says, I have Management Access .
- The Add File Server dialog box is displayed:
Audit Log Configuration Settings
- User Name : Enter the name of a user, who has vsadmin role. You can use the default vsadmin user as well.
- Volume Name
- Aggregate Name
- Log format: XML
- Log File Size: 1 MB
NOTE: The Lepide Data Security Platform needs at least 3 GB of free space at the selected aggregate to enable the auditing automatically.
NOTE: The following error message may appear when you try to apply the Automatic Auditing option.
Error Message while Enabling Automatic Auditing
- vserver modify -vserver <server_name> -aggr-list <aggregate_value>
- vserver show -fields aggr-list
- The SQL Server Information dialog box is displayed. Here, you need to provide the details of SQL Server to create a database for storing auditing logs.
SQL Server Details to Add NetApp Cluster Mode
- Windows Authentication : This mode can be selected if SQL Server is installed on the same computer where the solution is installed.
- SQL Server Authentication : Select this mode if SQL Server is installed on a remote or local computer. We recommend that this option is selected.
- The installation of the agent starts:
Install Agent on NetApp Cluster Mode
## 3. Steps after Adding a File Server Component
A dialog box is displayed asking whether you want to apply a rule to the newly added file server:
Add Rule to the File Server Wizard
- Click Yes and create a new rule from the next window.
NOTE: You need an Audit Rule to start monitoring of the newly added File Server. If you want to skip the step of creating a rule, then click No . However, the audit reports will not be generated until you create an Audit Rule and update the agent. It is necessary to Update Agent if you are creating or modifying an Audit Rule.
Enter Rule Name and Select File Server
- Enter a rule name and select the File Server for which you want to create the rule if it is not already selected in the File Servers drop-down menu.
- Click Next . The audit policies dialog box is displayed:
NOTE: In this example, we are creating an audit rule with predefined policy. To create an auditing rule with a user- configured policy refer to the Advanced File Server Configuration Guide.
For this example, we will select the Audit All policy:
Select Policy Type
Add Users to Rule
- Select All Users in the Audit User tab and click Next . The rule is applied to all users in this case.
- The Summary box is displayed:
Summary
- Click Finish to complete the process. The newly added audit rule is displayed in the list.
- Click Update Agent on all File Servers to apply new Settings notification and follow the on-screen instructions to update the agent.
NOTE: It is necessary to update the agent each time you change the applied Audit Rule. If this is not done, the auditing will not be updated, and the reports will not include the new modifications when generated.
- After you have created the auditing rules, Restart the main console, and go to the Audit Reports tab in the main panel to view the reports.
## More in NetApp
- Prerequisites and Requirements - NetApp
- Configuring with Least Privilege - NetApp

---

PAGE: Configuration Steps - Nutanix
FILE: kb-configuration-steps-nutanix.html

# Configuration Steps - Nutanix
## 1. Add Nutanix
After you have installed the Solution and configured the Lepide service to run with administrative credentials, you can add an Nutanix File Server for auditing.
Component Management Window
- From the Component Management window, under the Add Component section, click on the File Server icon to add this component to the solution.
- The File Server Settings Console dialog box is displayed:
File Server Console
- Windows File Server
- NetApp Filer
- EMC Isilon
- Nasuni
- Nutanix
- Click the Add File Server icon, select Single then select Nutanix .
Option to Add Nutanix Server
- Add File Server wizard starts:
Nutanix Information
- Enter the Nutanix File Server IP or Name
- Enter Any Syslog Port - to start the auditing please enter a number more than 0
- Click the icon to see information about the Syslog Listing Port
- Enter the Username and Password for the domain user to share access
- Enter the Username and Password for Nutanix file Server Rest API
Nutanix File Information Completed
- Click Next to go to the next step, to provide the details of SQL Server to create a database for storing auditing logs.
SQL Server Details to add Nutanix
- Enter the Server Name or click Browse to select the desired SQL Server.
- Windows Authentication: This mode can be selected if SQL Server is installed on the same computer where the solution is installed.
- SQL Server Authentication: Select this mode if SQL Server is installed on a remote or local computer. We recommend that this option is selected.
- Provide the username and password of a SQL user, who has sufficient rights to create the database.
- Enter a database name in the database name field to create a new database. You can also select an existing database created earlier by Lepide or another application.
- Click Next
- The Status dialog box is displayed:
Status
- Once complete, click Finish
- You will return to the Settings Console, and the File Server will be listed with Auditing started:
Settings Console with File Server Installed
### 2. Editing the Nutanix Credentials
To make changes to the credentials, right click on the File Server name and choose Properties
Properties Menu
The Properties dialog box will be displayed:
Properties
Make the changes as required and click OK when finished.
## More in Nutanix
- Prerequisites and Requirements - Nutanix

---

PAGE: Configuration Steps - OneDrive
FILE: kb-configuration-steps-onedrive.html

# Configuration Steps - OneDrive
## On this page
- 1. Configure the OneDrive Component
- 2. Permissions for the Auditing of OneDrive
## 1. Configure the OneDrive Component
### 1.1 Register an App and Generate the Client ID and Secret Key for OneDrive Auditing
- For information on this please use the following link and follow the steps described: Create or Update Client IDs and Secrets
NOTE : Copy the Client ID and Secret value for adding an Microsoft 365 component for OneDrive
- Click on the API permission tab for the given Client ID and select Add a Permission
## 2. Permissions for the Auditing of OneDrive
- Microsoft 365 Graph API’s, Office 365 Management API’s and select permission type(s) as detailed below:
Microsoft Graph
AuditLog.Read.All | Application
Microsoft 365 Management API’s
ActivityFeed.Read | Application
ActivityFeed.ReadDlp | Application
ActivityFeed.Read | Delegated
ActivityFeed.ReadDlp | Delegated
NOTE : Every permission change required must be granted admin consent
- Now add the components with Client ID and Secret Key
## More in OneDrive
- Prerequisites and Requirements - OneDrive
- Configuring with Least Privilege for OneDrive
- Adding a Component - OneDrive

---

PAGE: Configuration Steps - SharePoint Online
FILE: kb-configuration-steps-sharepoint-online.html

# Configuration Steps - SharePoint Online
## On this page
- 1. Configure the SharePoint Online Component
- 2. Permissions for Auditing SharePoint Online
## 1. Configure the SharePoint Online Component
### 1.1 Register an App and Generate the Client ID and Secret Key for SharePoint Online Auditing
- For information on this please use the following link and follow the steps described: Create or Update Client IDs and Secrets
NOTE : Copy the Client ID and Secret value for adding a SharePoint Online component.
### 1.2 Steps to Grant Permissions
- Login to the Entra ID Portal ( https://portal.EntraID.com ) through Global Admin
- Open Microsoft Entra ID
- Click on App Registration from the right panel
- Click on view all application in the directory
- Search and then click the newly created application
- Click on API Permission from the right panel
- Click on Add a Permission
## 2. Permissions for Auditing SharePoint Online
- Microsoft 365 Graph API’s, Office 365 Management API’s and select permission type(s) as detailed below:
Microsoft 365 Management API’s
ActivityFeed.Read | Delegated
ActivityFeed.ReadDlp | Delegated
ActivityFeed.Read | Application
ActivityFeed.ReadDlp | Application
NOTE : Every permission change must be granted admin consent.
Now add the components with Client ID and Secret Key
## More in SharePoint Online
- Prerequisites and Requirements - SharePoint Online
- Configuring with Least Privilege - SharePoint Online
- Adding a Component - SharePoint Online

---

PAGE: Configuration Steps - SharePoint Server
FILE: kb-configuration-steps-sharepoint-server.html

# Configuration Steps - SharePoint Server
## 1. Add a SharePoint Component
Before going ahead, make sure that the prerequisites to add SharePoint Server are met. To find out more about prerequisites, refer to Section 2.1 Prerequisites to Audit SharePoint
To add a SharePoint Component:
- From the Add Component section of the Component Management window, click on the icon which says SharePoint Server to add this component to the solution.
Component Management Window
- The Add SharePoint Server wizard will start:
Add SharePoint Server
### 1.1 SharePoint Server Details
- SharePoint Details: In the SharePoint Details section, you will need to provide Central Administration URL, IP Address, User Name and Password.
- Provide the username in this format - Domain\User or Workgroup\User .
NOTE:
Required User Rights in Active Directory
The selected user should be a member of Administrators and Domain Admins group. Moreover, the user with which you are logged on to the computer running SharePoint and Auditing Agent, should be a member of Domain Admins group.
- Go to Administrative Tools .
- Open Active Directory Users and Computers .
- Select User Properties .
- Click Member Of .
- Click Add Group .
- Administrators
- Domain Admins
- Click Apply and OK .
Required User Rights in SharePoint
- Go to Central Administration → Security .
- Click Manage the farm administrators group link under Users .
- Check if the selected user is already added in the Farm Administrator Group or not.
- If the selected user is not listed here, click New .
- In Share 'Central Administration' pop-up, type the username. Once typed, SharePoint Server will recognize the name and show a list.
- Select the username in the appeared list.
- Click Share to add the user in Farm Administrator group.
The selected user must have the administrative rights over each Site Collection to be audited. For this, the user either should be the Site Collection Administrator or should have full control over the Web App.
- Open the Site Collection in the Web Browser, for which you need to enable the auditing.
- Click Settings icon on the top right corner and click Site Settings .
- In Site Settings, click Site Collection Administrators under Users and Permissions.
- Check whether the selected user is listed as Site Collection Administrator or not.
- If it is not listed, add the user.
If you want to enable the auditing of new sites that will be created in future, add the selected user as Primary or Secondary Site Collection Administrator while creating a new site.
- Go to Central Administration → Application Management → Manage Web Applications
- Select the required Web Application.
- Click User Policy button on the ribbon.
- Select All Zones and click Next
- Select Full Control - Has full control and click Next
- Click Finish to complete the process.
Once these rights are assigned, the user attains the administrative rights over each Site Collection in the Web App.
Required User Rights in Local Security Policy
- Go to Administrative Tools → Local Security Policy.
- In the left panel, go to Security Settings → Local Policies → User Rights Assignment . It displays the different policies in the right panel.
- Select Log on as a service and double click on it to access its properties.
- Make sure that the selected user is listed in Local Security Setting tab of Properties window.
- If the selected user is not added, then click Add User or Group button. It shows Select Object dialog box.
- Type the username and click Check Names button to validate the entry.
- Click OK to add the user. It takes you back to the policy properties.
Required User Rights in SP SQL Server
A login of the selected SharePoint User with Windows Authentication and sysadmin role should exist in SQL Server for SharePoint Content Database.
- Open SQL Server Management Studio .
- Select SQL or Windows Authentication.
- Enter the name and password of an SQL Administrator in case of SQL Authentication.
- Click Connect .
- In the left tree panel, go to Security  Logins .
- Right click on Logins and select New Login .
- Login – New wizard appears onscreen.
- Enter the same login name as that of SharePoint user with which you are adding SharePoint Server for auditing.
- Switch to Server Roles .
- Select both sysAdmin and dbcreator roles.
- Click OK .
- Enter the name and password of an SQL Server Administrator in case of SQL Authentication.
- Expand Logins and select the required user.
- Right click on the user and select Properties .
Select the authentication type and provide the credentials for the user.
- Click the Test Connection button to check for a successful connection to SQL Server.
- Click Next .
### 1.2 Install SharePoint Auditing Agent
The Solution starts installing the agent on SharePoint Server for auditing.
Installing Agent on SharePoint Server
NOTE: You may receive an error at this stage if you have not installed Microsoft System CLR Types for SQL Server 2012 and Microsoft SQL Server 2012 Management Objects Setup at the server. Install them both from the Redist folder of program installation folder.
NOTE: If the following error appears on screen while trying to connect to SharePoint, then it means either the login of SharePoint user does not exist, or the sysadmin role is not assigned to it.
Error in Connecting to SharePoint
Create the login of SharePoint User with Windows Authentication and sysadmin role in SQL Server for the content database.
Select the Site Collection(s)
### 1.3 Site Collection Settings
- In this dialog box, the list of all Sites on SharePoint is displayed. You can select the sites that you want to audit.
- All : Select this option if you want to audit all Site Collection(s).
- Exclude : Select this option if you want to audit all except the selected Site Collection(s).
- Include : Select this option if you want to audit the selected Site Collections.
Follow the steps below to choose the site name(s) :
- Selecting the include or exclude option enables you to select the sites for auditing.
- To add the site name directly, click the icon and type the name into the Site Name box.
- Click the icon and check the boxes of the sites to Include or Exclude depending on the option selected in the drop-down box
- To reduce the number of collections returned you can uncheck one or more of the following boxes:
Enable document View
Enable UPS Audit
Enable Site Collection creation changes
- To add from a CSV file, click Add from CSV and choose the CSV file from the list
The IP Setting dialog box is displayed.
IP Settings
- Click Next
The Database Settings dialog box is displayed.
#### 1.3.1 Database Settings
In this step, you need to provide the details of SQL Server and database that will be used to store the audit data. The solution lets you connect both to a locally hosted or a networked SQL Server.
Database Settings
Provide the SQL Server username and password to allow the solution to access SQL using these credentials.
NOTE: Here, the selected user should have dbcreator role in SQL Server.
You must test the connection between the solution and the selected SQL Server. This helps to authenticate the database connection.
- Click Test Connection .
It displays either an error if failed to connect or the following message confirming the successful connection.
Test Connection is Successful
Provide the database name where the Lepide Data Security Platform will store the auditing logs.
NOTE : Lepide Data Security Platform connects to a database created by the solution itself. The solution alerts when you try to use an existing database.
If you are using the solution for the first time, you can provide a name for the new database that will be created with the solution. In the case of reinstallation, you can use a database created earlier by the solution.
Audit Remotely: Selecting this checkbox allows you to specify a server to host the process to insert the collected audit logs into the audit database.
- Click Finish
Asking to Restart the Solution
## More in SharePoint Server
- Prerequisites and Requirements - SharePoint Server

---

PAGE: Configuration Steps - SQL Server
FILE: kb-configuration-steps-sql-server.html

# Configuration Steps - SQL Server
## 1. Add SQL Server
To add a Microsoft SQL Server, you need to perform the following steps:
Add Component Window
- Select the SQL Server option in Component Selection dialog box
Add SQL Server Wizard
- Express Configuration: Add SQL Server with minimum recommended settings.
- Advanced Configuration: Add SQL Server with the advanced settings to customize the auditing.
### 1.1 Add SQL Server with Express Configuration
Perform the below steps at the Add SQL Server wizard:
- Select Express Configuration at the wizard.
- Click Next . It asks you to provide the details of SQL Server to be added.
#### 1.1.2 SQL Server Details
Asking for SQL Server Details
- The solution lets you add a local or networked SQL Server. You can enter the name of SQL Server manually in the text box. Alternatively, you can click the icon to enumerate all SQL Servers in a list, from which you can select the required server.
- You need to select either Windows Authentication or SQL Server Authentication. We recommend that you select the latter option.
- Enter the name and password of a SQL Server user.
NOTE: The selected user should be assigned the role of sysadmin in SQL Server. If you are using a local system administrator or domain administrator to run Lepide Data Security Platform Service, then its login with Windows Authentication and sysAdmin role should exist in SQL Server.
- Click Next to proceed. The next step shows Database Settings .
#### 1.1.3 Database Settings
Perform the following steps to configure the database settings.
- Enter the name of an SQL Server. You can also click the icon to enumerate the list of all SQL Servers, from which you can select the desired one.
- Select the authentication type, preferably SQL Authentication .
- Enter the login credentials of an SQL administrative user.
NOTE: Here, the selected user should have dbcreator role in SQL Server, where the audit data must be stored.
- Enter the name of the database in which the auditing logs will be stored. Following screenshot displays the sample details.
- Click Test Connection to test the connection to SQL Server.
Database Settings
- Click Finish .
### 1.2 Add SQL Server with Advanced Configuration
- In the following wizard, you need to select the Advanced Configuration option.
Adding SQL Server with Advanced Configuration
- Click Next .
The following steps are the same as when adding SQL Server using Express Configuration and have previously been discussed in this guide. Click the following links to return to these topics:
- SQL Server Details - https://lepide.atlassian.net/wiki/spaces/LEPKB/pages/3845947393/Configuration+Steps+-+SQL+Server#1.1.2-SQL-Server-Details
- Database Settings - https://lepide.atlassian.net/wiki/spaces/LEPKB/pages/3845947393/Configuration+Steps+-+SQL+Server#1.1.3-Database-Settings
The remaining steps are discussed in detail as follows:
#### 1.2.1 SQL Health Monitoring
- The next step displays the SQL Server Health Monitoring Settings.
SQL Server Health Monitoring Settings
- Computer Name: Enter the name or IP Address of the computer where SQL Server is installed.
- User Name: Provide the name of an administrator user of that computer (It can be the domain admin user as well).
- Password : Enter the password for the above user.
- Click Next to proceed.
The next step displays Audit Settings .
#### 1.2.2 Audit Settings
Audit Settings
- Audit Everything : Everything at SQL Server including all server objects and databases will be audited.
- Audit Server : Only Server objects will be audited, whereas databases will not be audited.
- Audit Server with Selected Databases: All server objects and only selected database objects will be audited. If you select this option, then you must select which databases you want to audit.
Listing all Databases to Audit
- Check the boxes for the databases to be audited. Unchecked databases will not be audited or monitored. Click Next
The next step is Object Settings .
#### 1.2.3 Object Settings
Object Settings
In this step, you can specify the server objects, database objects, and operations for auditing. You can check the box for the object that has to be monitored. Also, you can click the operation list for an object to select which operations have to be included in or excluded from auditing.
Follow the steps below to select the operations for an object.
- Select an operation cell for an object either server or database.
Enabled Operations for an Object
- It will show the arrow. Click the down arrow to access the list of operations.
Listing all Operations for an Object
- Uncheck the operations that you do not want to audit.
Modifying the Selection of Operations
- Click OK to modify the selection of operations for Login object.
Selected Different Operations
- Click Next . The next page displays User Settings .
NOTE: DML changes event are not being captured.
#### 1.2.4 User Settings
User Settings
User Settings has the following options.
- Audit All Users: Select this option to audit all users.
- Audit Selected Users: Select this option to enable the Users section and enumerate all SQL users in it.
Listing all SQL Server Users
- Here, you can check the users to be audited and uncheck others to exclude from auditing.
- Click Next . The next page displays database settings.
#### 1.2.5 Archive Database Settings
Archive Database Settings to Add SQL Server
In this step, you need to provide archive data details. It is an optional step that you can skip it if you do not want to archive the audit data.
- Archive Database Settings are discussed in the process of adding a domain. For further information, please refer to our Advanced Configuration Guide for Active Directory .
- Click Finish to complete the process.
Asking to Restart the Solution
Once you have performed all steps to add an SQL Server through Express Configuration or Advanced Configuration, a message box appears onscreen that needs the permission to restart the solution.
- Click Yes to restart the solution.
- After the restart, a new tab is created in both Radar and Health Monitoring Tabs. Once restarted, a new SQL Server tab is created under Radar tab.
SQL Server Tab in Radar
- SQL Server Settings are displayed in Settings Tab under Component Management .
SQL Server Management
- SQL Server Management lets you manage and remove the listing of SQL Server. Here, you can uninstall the auditing agent, configure the auditing, reinstall the auditing agent, and manage health monitoring.
## More in SQL Server
- Prerequisites and Requirements - SQL Server

---

PAGE: Configuration Steps - Windows File Server
FILE: kb-configuration-steps-windows-file-server.html

# Configuration Steps - Windows File Server
## 1. Adding a Windows File Server Component
After you have installed the Solution and configured Lepide service to run with administrative credentials, you can add Windows File Server for auditing.
Component Management Window
- From the Component Management window, under the Add Component section, click on the File Server icon to add this component to the solution.
The File Server Settings Console dialog box is displayed:
File Server Settings Console
Windows File Server
NetApp Filer
- Click the Add File Server icon, select Single then select Windows.
Option to Add File Server
NOTE : This guide only explains the process for addition of a single windows file server. For adding multiple file servers, please refer to our Advanced Windows File Servers Configuration Guide .
- The Add File Server wizard starts.
Add File Server Wizard
- Enter the name or IP Address of the server along with its Domain or Workgroup name.
- Instead of typing manually, you can click Add button to scan the domain network and select the required file server.
Add File Server from Domain
- Type the name of the domain in the Select Domain Window.
- Click the Find button to list its computers in the blank area.
- Select the computer you want to audit and click OK. It takes you back to the previous wizard, which now displays the selected File Server.
- Select the user with which you want to add the File Server.
- If you are logged in as a user that has the above rights, then you can select Current User.
- If the logged in user does not have the required rights, then you must select The following User option and provide the login credentials of a user who has the required rights.
Enter File Server Details
- After entering the details, click Next .
- The next step is to provide the SQL Server details:
SQL Server Details
- Please set the “Insert audit data directly to database from file server” option to NO, if the port 1433 is not open from the file server to the SQL server.
- Type the Server Name or click Browse to select the desired SQL Server.
- Windows Authentication: . Please put in the domain account which has at least dbowner rights on the SQL server.
- SQL Server Authentication: Select this mode if SQL Server is installed on a remote machine or the local machine. We recommend that this option is selected.
Provide the username and password of an SQL User, which has sufficient rights to create a new database.
- Enter a database name in the Create Database field to create a new database or leave it as default. You can also select an existing database created by Lepide or another application.
- Click Next to start installing the auditing agent on the Windows File Server.
After the agent is installed, the following dialog box is displayed:
Auditing Agent is Installed
- Click Finish to complete the process.
A dialog box is displayed asking whether you want to apply a rule to the newly added file server:
Option to Create a Rule
- Click Yes and create a new rule from the next window.
Enter Rule Name and Select File Server
- Enter a rule name and select the File Server for which you want to create the rule if it is not already selected in the File Servers drop-down menu.
- Click Next . The audit policies dialog box is displayed:
Audit Policies
NOTE : In this example, we are creating an audit rule with predefined policy. To create an auditing rule with a user- configured policy refer to Advanced File Server Configuration Guide .
For this example, we will select the Audit All policy:
Select Policy Type
- Click Next
Add Users to Audit
- Select All Users in the Audit User Tab and click Next. The rule is applied to all users in this case.
The Summary page is displayed:
Summary
- Click Finish to complete the process. The newly added audit rule is displayed in the list.
- Click Update Agent on all File Servers to apply new Settings notification and follow the on-screen instructions to update the agent.
NOTE: It is necessary to update the agent each time you change the applied Audit Rule. If this is not done, the auditing will not be updated, and the reports will not include the new modifications when generated.
- After you have created the auditing rules, Restart the main console, and go to the Audit Reports tab in the main panel to view the reports.
## More in Windows File Server
- Pre-requisites and Requirements - Windows File Server
- Configuring with Least Privilege - Windows File Server

---

PAGE: Configure Mailbox Access Auditing
FILE: kb-configure-mailbox-access-auditing.html

# Configure Mailbox Access Auditing
## On this page
- 1. Introduction
- 2. Configure Mailbox Access Auditing
## 1. Introduction
Lepide Data Security Platform lets you audit owner and non-owner access to mailboxes in Exchange Server. This guide will take you through how to enable this feature.
## 2. Configure Mailbox Access Auditing
The Lepide Data Security Platform allows you to configure the auditing of Exchange Mailboxes while adding a domain or modifying its listing. Follow the steps below to configure these settings:
- From the Lepide main console, select Settings
- From the tree structure on the left-hand side, click on the domain node
- From the Actions options on the right-hand side of the screen, choose Properties
- From here, click on Advanced Domain Configuration (tree structure to the left-hand side) and the following screen appears:
Options to audit Exchange Server and Mailbox Access Auditing are Enabled
- Make sure that Change Audit Exchange Server and Non-owner Mailbox Access Auditing boxes are checked both on top and in the list.
- Now, click the icon for Non-Owner Mailbox Auditing to configure the auditing options for Exchange Mailboxes. It displays the following wizard.
Dialog box to customize the auditing of Exchange Mailboxes
- All Mailboxes: Select this option to audit the accesses to all mailboxes by default.
- Import from Text (txt) File: Select this option to import the names of mailboxes from a text file. Click icon to access the following dialog box.
Dialog box to open the text file
Select the location where the file is stored and then select the required txt file. Click Open to open the file and go back to the previous dialog box, which now shows the selected txt file.
Text file has been Selected
- Enter Mailboxes Names: Select this option to type the names of mailboxes in the text box itself. Make sure to separate the mailboxes' names with a space and semicolon ( ;).
- Click the button to add the mailboxes, which have been entered in the text box.
Option to type the Names of the Mailboxes
- The mailboxes added using any of the above methods are displayed in the table at the bottom.
Names of Mailboxes Added
- To remove any of the listed mailboxes' names, select a mailbox from the list and click button. An attempt to remove a name from the list triggers the following warning message.
Warning Message before Deleting the Mailbox(es) from the List
- Click Yes to remove the selected mailbox(es) from this list.
- Check the option Search Mailbox(es) with exact name to search the mailboxes that contain exactly the words you have entered.
- In this test case, we are selecting the option All Mailboxes .
All Mailboxes are Selected to Configure their Access Auditing
- Once you are done, click Next to proceed.
- The option to select audit types appears. Here you will need to select the audit types for which the auditing has to be performed on the selected mailboxes.
Select the Types of Auditing
- Let us have a look at the available auditing type categories.
- Create
- Copy
- FolderBind
- SoftDelete
- HardDelete
- Move
- MoveToDeletedItems
- SendAs
- SendOnBehalf
- Update
- MessageBind
- As the option of Non-Owner Mailbox auditing was checked while adding or modifying the domain, the non-owner audit types such Audit Delegate and Audit Admin types are already selected.
- You can scroll down in the dialog box and can select the audit types for Audit Owner .
- Click Next once you have selected the required Auditing Types.
Selecting the Owner Audit Types
- Click Next
- Now, the last step to configure the mailbox auditing appears.
Last Step to Configure the Mailbox Auditing
- The existing auditing types, newly selected auditing types, and the auditing status for the mailboxes are displayed.
- You can click any individual entry in the Existing Auditing Type(s) column to view the already existing auditing types for a mailbox.
Displaying the Existing Auditing Types for a Particular User
- Click the same entry in the New Audit Type(s) cell to view the newly selected auditing types.
Displaying the New Auditing Types
You can modify the audit types by checking the unselected audit types and unchecking the selected types.
If the auditing status of any selected mailbox is Disabled then it will be enabled once you click Finish button.
- Click Finish to apply the selected auditing types on the selected mailboxes.
Process to Enable and Apply the Auditing Types on the Selected Mailboxes
- Once finished, a successful message confirming the process completion is displayed onscreen.
Successful Configuration Message
- Click OK to complete the process and close the Configure Mailbox Auditing wizard.
You can follow the same steps to enable the auditing for all mailboxes.
## More in Using the Platform
- Web Console User Guide
- Lepide AI User Guide
- e Discovery User Guide
- Using Lepide Reports
- Upgrading and Reinstalling the Lepide Data Security Platform
- How to Configure Threat Detection Workflows
- How to Report on Stale Data
- How to Secure Copilot using Lepide

---

PAGE: Configuring Anomaly Analysis
FILE: kb-configuring-anomaly-analysis.html

# Configuring Anomaly Analysis
## On this page
- 1. How to Configure Anomaly Analysis (UEBA)
- 2. How to Report on Anomalies
With the Lepide Solution, you can identify single point anomalies to gain an understanding of when users are doing something that is outside of their normal behavior. The UEBA analysis within the Lepide Data Security Platform allows you to determine exactly why something has been flagged as unusual based upon a number of factors including, time, event criticality, operation, and location.
User behavior is analyzed based upon a predefined learning period to accurately identify potential insider threats.
## 1. How to Configure Anomaly Analysis (UEBA)
From the Component screen:
Component Screen
- Click the Settings icon
- Choose UEBA from the tree structure on the left-hand side
The following screen will be displayed:
UEBA Screen
The top area of the screen shows Added Components.
- Add components here to learn the user behavior for anomaly analysis
- You can specify here where you want anomaly alerts to be sent. One or more of the following options can be selected: Email, Live Feed and Mobile App
- To Add a new component, click the icon to the top right of the screen
The middle area of the screen shows Domain Management.
- Add a domain here to find the list of users for which the learning has to start. Once a domain has been added it will be scanned every 24 hours to fetch the newly created users.
- Right click on the domain to do a manual scan at any point in time.
- To add a new domain, click the icon
The bottom of the screen shows User Management.
All the users of the selected domain will be listed here.
The start date of learning will be shown for each user together with the OU Path and the Learning Stage.
### 1.2 Learning Stages
The Learning Stages are called Infancy, Childhood, Adolescence and Adulthood and these are based on the number of days specified in the learning duration which is found under the settings icon at the top right of the screen. To specify the Learning Duration:
- Click the settings icon and choose Learning Duration
The Learning Duration dialog box is displayed:
Learning Duration
- Specify the number of days over which the learning should take place. It is recommended that this is at least 3 months (90 days) but it can be any number up to 180 days.
- Click OK
The Learning Stages (Infancy, Childhood, Adolescence and Adulthood) are calculated based on the Learning Duration. The number of days is divided by 4 to determine each of the four learning stages. For example, if the Learning Duration was set to 80 days, then each of the learning stages would be 20 days.
### 1.2 Learning Information
From the UEBA screen, click on the learning stage for a particular user to find the Learning Information details for that user by component:
Learning Information
This shows the learning information for the user Adam. The learning stage for both the File Server and Active Directory components is Adulthood. These could be at different learning stages if the components had been installed at different times.
### 1.3 Reset or Extend Learning
- From the UEBA Screen, right click on a username for more options:
Reset or Extend Learning Options for a User
These options are to:
- Reset Learning to start the learning again for that user
- Extend Learning to increase the number of days of learning for that user
## 2. How to Report on Anomalies
Once anomaly analysis has been configured it needs to run for enough time for the Solution to be able to spot anomalous behavior. It will start finding anomalies immediately, but the longer it runs the better as it will be able to establish a pattern of normal user behavior and then spot anything unusual and flag it as an anomaly.
### The Anomaly Analysis Report
The Anomaly Analysis Report identifies any anomalous behavior for a particular time-period. The report is generated as follows:
- Click the User Entity & Analytics icon to display the States & Behavior window
A list of reports is displayed in a tree structure on the left-hand side of the screen
- Click on Anomaly Analysis and the report will be displayed:
Anomaly Analysis Report
From the top of the screen, set the filters as follows:
- Click Component to select the components required or leave as all
- Click Analysis Period to select a date range for the report
- Click User to select the users required or leave as all
- Click Analyze
The report will run and will display anomalies for the selected components, the specified time period and selected users:
- To see anomalies for a specific user, click on the username from the list of users in the middle section of the screen:
Anomaly Analysis for a Specific User
- In the example above, the user Paul has been selected and a graph shows a graphical representation of all anomalies for Paul
- Pausing on any of the points of the graph will show more information about the anomalies:
Anomaly Graph
- Below the graph is a list of all the anomalies for the selected user (Paul) showing Date, Time and Details of the anomaly:
List of Anomalies
- By clicking on an anomaly in this list, you can see details of the selected anomaly in the Anomaly Details window to the right:
Anomaly Details
- In the example above we have clicked on the first anomaly in the list which showed that the permissions of 23 files had been changed. The Anomaly Details window on the right shows more details about the files which were changed including the filename and path, operation, process name, from which server, severity and when it happened.
## More in Step 5 - Lepide Detect (Threat Detection)
- Configuring Threat Models and Real Time Alerts
- SIEM Integration

---

PAGE: Configuring HTTPS for the Lepide Web Console
FILE: kb-configuring-https-for-the-lepide-web-console.html

# Configuring HTTPS for the Lepide Web Console
### Overview
This article explains how to configure the Lepide Web Console to use HTTPS instead of HTTP by installing an SSL certificate and updating the Apache configuration files.
### Prerequisites
Before proceeding, ensure you have the following:
- An SSL certificate.
- The corresponding private key file.
- The password for the certificate (if applicable).
### Confirm the Certificate Type
Before starting the configuration, confirm the following with the customer:
- Is the certificate issued by an external Certificate Authority (CA) or is it a self-signed certificate ?
- If the certificate is issued by an external CA, kindly provide the name of the Certificate Authority .
### Files Required
Share the following files with the customer:
- httpd.conf
- httpd-ssl.conf
### Verify the Configuration Files
- Open httpd.conf .
- Search for the following line:
- LoadModule ssl_module
- If the SSL module is present, the correct configuration file is being used.
### Update the SSL Configuration
- Open httpd-ssl.conf .
- Locate the following directive:
- SSLCertificateKeyFile
- Update the path and filename to point to the correct private key file .
- Locate:
SSLCertificateFile
- Update it with the correct SSL certificate filename .
- Update the following directive:
ServerName
- Replace the existing value with the device/server hostname .
Example:
ServerName YourDeviceName:443
- Save the httpd-ssl.conf file.
### Replace the Apache Configuration Files
Step 1 – Stop the Apache Service
Stop the LDSP Apache service.
Step 2 – Replace httpd.conf
Navigate to:
C:\Program Files (x86)\Lepide Data Security Platform\LDSP Web Console\apache\conf
- Rename the existing httpd.conf (for example, to httpd.conf.bak ).
- Copy the new httpd.conf into this folder.
Step 3 – Replace httpd-ssl.conf
C:\Program Files (x86)\Lepide Data Security Platform\LDSP Web Console\apache\conf\extra
- Rename the existing httpd-ssl.conf .
- Copy the updated httpd-ssl.conf into this folder.
Step 4 – Copy the Certificate Files
Copy the following files to:
C:\Program Files (x86)\Lepide Data Security Platform\LDSP Web Console
- SSL Certificate (.crt/.cer)
- Private Key (.key)
Step 5 – Restart Apache
Restart the LDSP Apache service.
Verification
Open a web browser and browse to:
https://<DeviceName>
Replace with the hostname of the Lepide server.
If the SSL certificate has been configured correctly, the Lepide Web Console should open securely over HTTPS .
### Expected Result
- The Lepide Web Console is accessible using HTTPS .
- Apache starts successfully without SSL configuration errors.
- The SSL certificate is presented correctly by the browser.
- Secure communication is established between the browser and the Lepide Web Console.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: Configuring Lepide AI
FILE: kb-configuring-lepide-ai.html

# Configuring Lepide AI
## On this page
- 1. Generate the Token for Lepide AI
- 2. Setting Up the Azure OpenAI Service
- 3. Adding the Credentials to Lepide AI
## 1. Generate the Token for Lepide AI
NOTE: The following steps are not required if you already have a M365 Subscription.
- Click the following link to start your free trial of Microsoft 365: https://www.microsoft.com/en-gb/microsoft-365/try
- Click Start your free trial and follow the steps of the wizard
## 2. Setting Up the Azure OpenAI Service
Follow these steps to create your AI resource and obtain the credentials needed for integration:
### 2.1 Create the Azure OpenAI Resource
- Login: Sign in to the Azure Portal .
- Search: In the top search bar, type Azure OpenAI and select it from the services list.
Azure Open AI
- Initiate: Click the + Create button.
- Subscription: Choose your active Azure subscription.
- Resource Group: Select an existing one or click "Create new."
- Region: Choose a region (e.g., East US, Sweden Central) based on model availability.
- Name: Give your service a unique name.
- Pricing Tier: Select Standard S0 .
- Networking: Select your preferred network security (Standard is "All networks").
- Tags: You can set up tags for consolidated billing now, or skip this step if they aren't needed.
- Review + Create: Click Review + Create , then click Create once validation passes.
### 2.2 Deploy Your Model
Once your resource is "Successfully Deployed," follow these steps to activate a specific model (like GPT-4o).
- Go to Resource: Click the Go to resource button from your deployment screen.
- Launch Foundry: Under the Overview or Explore and deploy section, click on Go to Azure OpenAI Foundry (formerly AI Studio).
- Deployments: In the left-hand menu, select Deployments , then click Deploy model > Deploy base model .
- Select Model: Choose a Chat Completion model (e.g., gpt-4o ).
- Deployment Name: Give it a name (you will need this for your code).
- TPM (Tokens Per Minute): Adjust the slider based on your required capacity.
NOTE: For higher TPM limits, click Request Quota and complete the provided form to submit your application.
- Finalize: Click Deploy .
### 2.3 Collect Your Credentials
To connect your application to this model, you need three specific pieces of information. Navigate to the Resource Management > Keys and Endpoint section in the Azure Portal:
Credential | Description | Example
Endpoint | The base URL for your resource | https://my-ai-service.openai.azure.com/
API Key | Either Key 1 or Key 2 (keep this secret!) | 7a1b2c3d4e5f6g7h8i9j...
Deployment Name | The specific name you gave in Phase 2 | gpt-4o-production
Security Tip: Never hard-code your API keys directly into your front-end code. Use environment variables or a Key Vault to keep them secure.
### 2.4 Least Privilege Permission for the User to Deploy the Model
Follow the link below to see a summary of the Azure OpenAI Roles and Figure 1 shows an example of these permissions:
https://learn.microsoft.com/en-us/azure/ai-services/openai/how-to/role-based-access-control#summary
Azure OpenAI Roles Examples
## 3. Adding the Credentials to Lepide AI
- Login to the Lepide Web Console and the Home page will be displayed:
Lepide Web Console Home Screen
- Click the Settings icon (top right of the screen) to display the Admin Console
Lepide Admin Console
- From the Categories menu on the left-hand side, select Lepide AI (you may need to scroll down the menu to see the Lepide AI Option)
- Click on Configure Database
Configure Database
- Enter the database credentials:
Database Credentials for Lepide AI
- Enter the SQL Server name
- Windows Authentication: Add the domain account which has at least dbowner rights on the SQL server or
- SQL Server Authentication: Select this mode if SQL Server is installed on a remote machine or the local machine. We recommend that this option is selected .
- Provide the username and password of a SQL User. This user must have sufficient rights to create a new database.
- Click Test Connection to test the connection between the solution and the selected SQL Server.
It will either display an error if connection fails or a message confirming successful connection.
- Create Database : Enter a database name in the Create Database field to create a new database or
- Select Database: Select an existing database created by Lepide or another application
- Select the Data Retention Period : The options are 15, 30, 60 or 90 days
- Select the Time Out settings for Connection and Query
- Click Done when finished
- Click on Add Credentials
Lepide AI Screen
- Add the credentials
These are the credentials which were collected previously. For further information, please see the following section: https://lepide.atlassian.net/wiki/spaces/LEPKB/pages/4039999501/Configuring+Lepide+AI#2.3-Collect-Your-Credentials
- Click the Add Credentials button (top right of the screen)
- The Add Credentials dialog box is displayed:
Add Credentials
- Lepide AI Name
- API End Point URL
- API Key
- Deployed Model Name
- Click Add when done and the Lepide AI details will be displayed:
Lepide AI Details

---

PAGE: Configuring the Solution to Run a Scan
FILE: kb-configuring-the-solution-to-run-a-scan.html

# Configuring the Solution to Run a Scan
## On this page
- 1. Agent Machine Requirements and Pre-requisites
- 2. Current Permission Scan Settings
## 1. Agent Machine Requirements and Pre-requisites
- Agent IP address
- Share Folder and the permission should be full control
- Username (domainname\username) and Password
- Client ID, Secret Key and Thumbprint will be validated in local machines, but certificate should be installed in Remote Agent Machine as well as in Lepide Server Machine
- Internet should be enabled in Remote Agent Machine as well as in Lepide Server Machine
- Port - UDP-138/137, TCP-139, TCP-445 Bidirectional PowerShell Ports1.
## 2. Current Permission Scan Settings
- You can use the Current Permission Scan Settings to create the Data Set containing those folders for which you want to monitor current permissions.
Current Permission Scan Settings
- After configuring SQL Server, the Administrator can add, edit and delete the object lists.
### 2.1 Configure SQL Server
Follow the steps below to configure SQL Server Settings for accessing Current Permissions:
#### 2.1.1 Configure the Solution to Run a Scan
The Lepide Data Security Platform needs to be configured to run a File Server scan before the Current Permission Report can be run and the steps to do this are as follows:
- From the Lepide Main Console Home Screen:
Main Console Home Screen
- Click on the Settings icon (left hand side of the screen)
- Click on Current Permission Scan Settings
The following screen will be displayed:
- From the Primary Database area of the screen, click the icon to configure the Primary Database . It displays the following dialog box:
Database Settings
- The Solution lets you connect to a local or networked SQL Server. You can either enter the name of SQL Server manually in the text box or click the icon access a dialog box, which enumerates all SQL Servers in a list.
- Click the icon to expand the listings for local and network servers. You can click the icon to collapse the list.
- Select a server and click OK to go back to the SQL Server Settings box, which now shows the selected SQL Server.
- Windows Authentication: It lets the software login at SQL Server using the credentials of that user with which you are logged into the computer currently.
- SQL Server Authentication: It lets you provide the username and password of an SQL Server user.
NOTE: The selected user should have dbcreator role in SQL Server.
- Type a database name in the text box saying Database . If you are reinstalling the software, then you can reuse the earlier database.
- Click to test the connection between the software and the selected SQL Server using the provided details. It either displays an error if failed to connect or shows the following message confirming the successful connection.
NOTE: The software does not create this database until you add a Data Set and start its scanning.
SQL Server Connection is Successful
- Click Apply to save the database settings. It takes you back to Current Permission Scan Settings that shows the details of selected SQL Server and database.
Selected SQL Server and its Database
#### 2.1.2 Add a Secondary Database
- From the Secondary Database area of the screen, click the (+) icon to configure the Secondary Database . It displays the following dialog box:
Database Settings for Secondary Database
- Add the Database Name and click Apply
Database Settings with Secondary Database Name
The secondary database information is displayed:
Secondary Database Information
## More in Step 3 - Lepide Trust (Permissions Analysis)
- Scanning Permissions and How to Modify or Remove a Data Set

---

PAGE: Configuring Threat Models and Real Time Alerts
FILE: kb-configuring-threat-models-and-real-time-alerts.html

# Configuring Threat Models and Real Time Alerts
## On this page
- 1. What are Threat Models?
- 2. Responding to a Potential Attack
- 3. How to Enable and Configure the Ransomware Attack Threat Model and Create an Alert
## 1. What are Threat Models?
Real time alerts are generated whenever a potential threat is detected by enabling one of many pre-defined Threat Models which are included within the Lepide Data Security Platform. A threat model is a predefined alert for a particular scenario, for example a potential ransomware attack, or files copied. Real time alerts are generated whenever a potential threat is detected by enabling one of these predefined Threat Models.
To display a list all the Threat Models available within the Lepide Data Security Platform, select Lepide Identify , Alert Configuration and the following screen will be displayed:
Threat Models
The Threat Models can be enabled as needed. They can then be configured to generate an alert and respond to a threat.
## 2. Responding to a Potential Attack
Once alerts have been received, automated scripts can be executed to speed up the response time and address any threats immediately. Using custom script execution, user accounts and/or file servers can be shut down and other actions taken to prevent malware from spreading.
With a detailed and complete audit trail of all changes being made to your data, permissions and systems, the Lepide Data Security Platform can provide your security operations team with the information they need to investigate incidents faster and more efficiently.
### 2.1 Improve Incident Response and Integrate with your SIEM
The Lepide Data Security Platform can integrate with any SIEM solution to simplify your ransomware response. The Solution can be configured to send specific events to your SIEM and give more context to the raw audit data.
## 3. How to Enable and Configure the Ransomware Attack Threat Model and Create an Alert
One example of a Threat Model is for a Ransomware Attack and the steps to enable and configure this are as follows:
- From the Web Console Home Page, select Detect
Alert Configuration
The Alert Configuration screen will be displayed:
- This screen shows all the available threat models. Scroll down and until you can see the Potential ransomware attack Threat Model
Alert Status
This will start the Alerts Wizard:
- Slide the Status button to the right to enable the alert
- Click Next
- On the lower section of the dialog box, you can see the report you are working on which in this case is Potential Ransomware Attack .
Filter Options Displayed
#### 1.1 To Add a Filter
- Click the Add Filter button to add a filter if required. This will add filter options to the dialog box:
Select Field
- Click the drop down next to the field options and select the required field:
‘Include’ Options
- Click the drop-down arrow next to Include to select from the following options:
If an option other than All is selected, you can click the Add Filter button and specify the filter information
Add Filter
- Select a value from the list and click Done
- The threshold alert options can be customized as follows:
Threshold Alert: | Check this box to switch threshold alerting on
Send alert when all changes made by same user: | Check this if you want an alert to be sent when all changes have been made by a single user
Send alert only if event occurs : | Enter the number of times the event occurs, the time value and time-period here. This option is only available if the Threshold Alert button has been checked.
The Alert Settings dialog box is displayed:
Alert Settings
This dialog box allows you to set up responses to occur when an alert has been triggered and displays any existing responses which have been set up.
You can also select the following:
Alert Type : alert types are Critical, Warning or Normal
Process alert remotely: check this box and select an Agent Server from the drop-down menu to use an agent for processing the alert
- To create a new response to an alert, click the Add Action button.
- The Alert Action dialog box will be displayed:
Alert Action
- Click the Select Action drop down arrow to see a list of actions available:
Alert Actions
The Alert Actions are as follows:
- Send Email Alert
- Show in LiveFeed
- Send Alert to App
- Execute Script
- Send Alert to SIEM
The configuration of each of these actions is explained below:
Send Email Alert
Add Alert Action – Send Email Alert
This option allows you to send an email once an alert has been triggered. The elements of the dialog box are as follows:
Sender’s Email Account: The Sender’s email account will be displayed here if it has been selected. Click Add New Email Account to enter a new Sender’s Email Account. Further information on how to add a new email accounts is shown in Section 3.2.1 of this guide.
Recipient Email(s): Add recipient emails by typing the email addresses into the box. If there are multiple email addresses. separate them with a ‘,’
Send Actions for past xx days: This option allows you to see everything that this user has done over the last number of specified days. For example, if an alert is triggered because they have been copying files, then you may want to see what else they have been doing. Check this box and specify the number of days and an email will be sent with an attachment listing everything that the user has done over the specified number of days. The attachment will contain a report and the format(s) can be specified by checking the relevant box. The formats are CSV, MHT and PDF.
Send Email to user: Check this box to send an email to the user. The content of the email can be typed into the text box. To include the username within the content, use the variable %USERNAME%. Note that this option is only applicable to File Server alerts.
- Click Done to save the alert action.
#### 1.1.1 Add New Email Account
- Select Add Email Account from the menu
The following dialog box is displayed:
Configure New Email Account
- Check the Multi-Factor Authentication box if required
- Display Name
- Sender’s Email Id
- Check the Requires authentication box if required
- Logon Name
- Password
- Server Name/IP
- Port
- Check the Requires a secure connection (SSL) if required
- Select Send test mail to check that all the settings have been added correctly
- Click Done when finished
- You will return to the Alert Action dialog box
- Select the Sender Email Account
Add Alert Action – Show in LiveFeed
Show in LiveFeed
Show in LiveFeed means that the alert will be sent to the Lepide dashboard.
- Click OK to switch the LiveFeed alert on.
Send Alert to App
Add Alert Action – Send Alert to App
The Send Alert to App option sends the alert to a mobile device.
#### 1.1.2 Add an App Account
- Click the Add App Account button to add a new mobile account. The following dialog box is displayed:
Add App Account
- Enter the User ID and Password
- Enter the Mobile App ID which is generated by using the mobile device to scan the QR code displayed at the bottom of the dialog box.
- Click Done when you have finished adding the account. You will return to the Configure Report Delivery Action screen
- Select the newly added account from the list
Add Alert Action – Execute Script
Execute Script gives the option to execute one of the predefined PowerShell scripts when an alert is triggered.
The elements of the dialog box are as follows:
- File Path: Browse to choose the file path of the PowerShell script by clicking
- Run with SYSTEM account or
- Run with selected account .
If you choose Run with selected account , you can use the drop-down to select the account or click Add Account to specify the account to be used.
- Choose Notify me when a script is executed to send an email on script execution.
When this option is checked, the Configure button becomes available. Choose Configure to set up the sender’s account and recipient’s email address.
- Choose Parameterized input file contains to specify a variable to include in the script. When this option is checked, a drop-down menu becomes available to choose a variable:
List of Variables
- Click Test Script to test that the specified script runs with no errors.
Send Alert to SIEM
Add Alert Action - Send Alert to SIEM
- The Send Alert to SIEM option allows you to add a SIEM account and send an alert to the SIEM
#### 1.1.3 Add a SIEM Account:
- Click the Add SIEM Account button to add details of your SIEM account
Add SIEM Account
- Add the Name, IP Address and Port Number for the SIEM account
- Check the CEF Format box if required
- Click Submit
This will take you back to the Configure Report Delivery Action screen.
- Select the SIEM account and click Done when finished
- Click Done to return to Add Alert dialog box and details of the alert will be displayed
- Click Done when finished and the alert will be created
Edit Alert Screen Showing Alert Listed
- Click Done when finished to return to the Alert Configuration screen
## More in Step 5 - Lepide Detect (Threat Detection)
- Configuring Anomaly Analysis
- SIEM Integration

---

PAGE: Configuring with Least Privilege - Exchange Online
FILE: kb-configuring-with-least-privilege-exchange-online.html

# Configuring with Least Privilege - Exchange Online
### Exchange Online Auditing
## Please refer to the following for configuring with least privileges:
Least Privilege Configuration for Auditing
## More in Exchange Online
- Prerequisites and Requirements - Exchange Online
- Configuration Steps - Exchange Online
- Adding a Component - Exchange Online

---

PAGE: Configuring with Least Privilege for Active Directory  - Lepide Trust
FILE: kb-configuring-with-least-privilege-for-active-directory-lepide-trust.html

# Configuring with Least Privilege for Active Directory - Lepide Trust
## Please refer to the following for configuring with least privileges:
Least Privilege Configuration for Auditing
## More in Active Directory - Lepide Trust
- Prerequisites and Requirements - Active Directory - Lepide Trust
- Adding a Component for Active Directory - Lepide Trust
- Configuration Steps for Active Directory - Lepide Trust

---

PAGE: Configuring with Least Privilege for Entra ID (Azure AD)   - Lepide Trust
FILE: kb-configuring-with-least-privilege-for-entra-id-azure-ad-lepide-trust.html

# Configuring with Least Privilege for Entra ID (Azure AD) - Lepide Trust
## Please refer to the following for configuring with least privileges:
Least Privilege Configuration for Auditing
## More in Entra ID - Lepide Trust
- Prerequisites and Requirements - Entra ID (Azure AD) - Lepide Trust
- Adding a Component for Entra ID (Azure AD) - Lepide Trust
- Configuration Steps for Entra ID (Azure AD) - Lepide Trust

---

PAGE: Configuring with Least Privilege for Entra ID
FILE: kb-configuring-with-least-privilege-for-entra-id.html

# Configuring with Least Privilege for Entra ID
## On this page
- Microsoft Entra ID Auditing
- Please refer to the following for configuring with least privileges:
## Microsoft Entra ID Auditing
## Please refer to the following for configuring with least privileges:
Least Privilege Configuration for Auditing
## More in Entra ID (Azure AD)
- Prerequisites and Requirements - Entra ID (Azure AD)
- Configuration Steps - Entra ID (Azure AD)
- Adding a Component - Entra ID (Azure AD)

---

PAGE: Configuring with Least Privilege for Exchange Online   - Lepide Trust
FILE: kb-configuring-with-least-privilege-for-exchange-online-lepide-trust.html

# Configuring with Least Privilege for Exchange Online - Lepide Trust
## Exchange Online Get Permissions (CPA)
Least Privileges Permissions
API Name | Claim Value | Type | Permissions | Role
Office 365 Exchange Online | Exchange.ManageAsApp | Application | Allows the app to manage the organization's Exchange environment without any user interaction. This includes mailboxes, groups, and other configuration objects. To enable management actions, an admin must assign the appropriate roles directly to the app. | Global Reader
## More in Exchange Online - Lepide Trust
- Prerequisites and Requirements - Exchange Online - Lepide Trust
- Configuration Steps for Exchange Online - Lepide Trust
- Adding a Component for Exchange Online - Lepide Trust

---

PAGE: Configuring with Least Privilege for Microsoft Copilot
FILE: kb-configuring-with-least-privilege-for-microsoft-copilot.html

# Configuring with Least Privilege for Microsoft Copilot
## On this page
- Microsoft Copilot Auditing
- Please refer to the following for configuring with least privileges:
## Microsoft Copilot Auditing
## Please refer to the following for configuring with least privileges:
Least Privilege Configuration for Auditing
## More in Microsoft Copilot
- Prerequisites and Requirements - Microsoft Copilot
- Configuration Steps - Microsoft Copilot
- Adding a Component - Microsoft Copilot

---

PAGE: Configuring with Least Privilege for Microsoft Teams
FILE: kb-configuring-with-least-privilege-for-microsoft-teams.html

# Configuring with Least Privilege for Microsoft Teams
## Please refer to the following for configuring with least privileges:
Least Privilege Configuration for Auditing
## More in Microsoft Teams
- Prerequisites and Requirements - Microsoft Teams
- Configuration Steps - Microsoft Teams
- Adding a Component - Microsoft Teams

---

PAGE: Configuring with Least Privilege for OneDrive  - Lepide Trust
FILE: kb-configuring-with-least-privilege-for-onedrive-lepide-trust.html

# Configuring with Least Privilege for OneDrive - Lepide Trust
## Please refer to the following for configuring with least privileges:
Least Privilege Configuration for Auditing
## More in OneDrive - Lepide Trust
- Prerequisites and Requirements - OneDrive - Lepide Trust
- Configuration Steps for OneDrive - Lepide Trust
- Adding a Component for OneDrive - Lepide Trust

---

PAGE: Configuring with Least Privilege for OneDrive
FILE: kb-configuring-with-least-privilege-for-onedrive.html

# Configuring with Least Privilege for OneDrive
## On this page
- OneDrive Auditing
- Please refer to the following for configuring with least privileges:
## OneDrive Auditing
## Please refer to the following for configuring with least privileges:
Least Privilege Configuration for Auditing
## More in OneDrive
- Prerequisites and Requirements - OneDrive
- Configuration Steps - OneDrive
- Adding a Component - OneDrive

---

PAGE: Configuring with Least Privilege for SharePoint Online   - Lepide Trust
FILE: kb-configuring-with-least-privilege-for-sharepoint-online-lepide-trust.html

# Configuring with Least Privilege for SharePoint Online - Lepide Trust
## Please refer to the following for configuring with least privileges:
Least Privilege Configuration for Auditing
## More in SharePoint Online - Lepide Trust
- Prerequisites and Requirements - SharePoint Online - Lepide Trust
- Configuration Steps for SharePoint Online - Lepide Trust
- Adding a Component for SharePoint Online - Lepide Trust

---

PAGE: Configuring with Least Privilege for Windows File Servers  - Lepide Trust
FILE: kb-configuring-with-least-privilege-for-windows-file-servers-lepide-trust.html

# Configuring with Least Privilege for Windows File Servers - Lepide Trust
## Please refer to the following for configuring with least privileges:
Least Privilege Configuration for Auditing
## More in Windows File Servers - Lepide Trust
- Prerequisites and Requirements - Windows File Servers- Lepide Trust
- Configuration Steps for Windows File Server - Lepide Trust
- Adding a Component for Windows File Server - Lepide Trust

---

PAGE: Configuring with Least Privilege - NetApp
FILE: kb-configuring-with-least-privilege-netapp.html

# Configuring with Least Privilege - NetApp
## Please refer to the following for configuring with least privileges:
Least Privilege Configuration for Auditing
## More in NetApp
- Prerequisites and Requirements - NetApp
- Configuration Steps - NetApp

---

PAGE: Configuring with Least Privilege - SharePoint Online
FILE: kb-configuring-with-least-privilege-sharepoint-online.html

# Configuring with Least Privilege - SharePoint Online
## Please refer to the following for configuring with least privileges:
Least Privilege Configuration for Auditing
## More in SharePoint Online
- Prerequisites and Requirements - SharePoint Online
- Configuration Steps - SharePoint Online
- Adding a Component - SharePoint Online

---

PAGE: Configuring with Least Privilege - Windows File Server
FILE: kb-configuring-with-least-privilege-windows-file-server.html

# Configuring with Least Privilege - Windows File Server
## Please refer to the following for configuring with least privileges:
Least Privilege Configuration for Auditing
## More in Windows File Server
- Pre-requisites and Requirements - Windows File Server
- Configuration Steps - Windows File Server

---

PAGE: Configuring with Least Privileges - Active Directory
FILE: kb-configuring-with-least-privileges-active-directory.html

# Configuring with Least Privileges - Active Directory
## Please refer to the following for configuring with least privileges:
Least Privilege Configuration for Auditing
## More in Active Directory
- Prerequisites and Requirements - Active Directory
- Configuration Steps - Active Directory

---

PAGE: Copy Events Generated from Windows Process Activity
FILE: kb-copy-events-generated-from-windows-process-activity.html

# Copy Events Generated from Windows Process Activity
Issue :
Copy events were observed in Lepide reports without expected user action.
Findings :
- Copy events were reproduced during the session
- Using Process Monitor, it was confirmed that these events are generated by system/process activity
- Windows is generating these events at the OS level
- Lepide is auditing and reporting these events as received
Conclusion:
- Behaviour is environment-specific
- Lepide is working as expected
- Events are generated by Windows, not Lepide
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: Creating a New Profile for Other Platforms - Lepide Identify
FILE: kb-creating-a-new-profile-for-other-platforms-lepide-identify.html

# Creating a New Profile for Other Platforms - Lepide Identify
## On this page
- 1. Adding a Profile for NetApp Filer
- 2. Adding a Profile for Exchange OnPremise
- 3. Adding a Profile for Exchange Online
- 4. Adding a Profile for Windows Cluster
- 5. Adding a Profile for SharePoint OnPremise
- 6. Adding a Profile for SharePoint Online
- 7. Adding a Profile for OneDrive for Business
- 8. Adding a Profile for Dropbox
- 9. Adding a Profile for Linux
- 10. Adding a Profile for Unix
- 11. Adding a Profile for EMC Isilon
Lepide Identity allows you to create Profiles for multiple platforms, including NetApp, Exchange, SharePoint, OneDrive, Linux, Unix, and more.
## 1. Adding a Profile for NetApp Filer
- Choose the NetApp Filer component.
- Add the Username and Password.
Add a NetApp Filer Component
## 2. Adding a Profile for Exchange OnPremise
- Choose the Exchange OnPremise component.
- Add the Server Name/IP.
Add an Exchange OnPremise Component
## 3. Adding a Profile for Exchange Online
Global admin rights are required for Office 365 components.
- Choose the Exchange Online component.
- Add the Exchange Server Name.
- Add the Tenant Name, Client ID, and Secret Key.
- Click the Information icon for guidance on generating the Client ID and Secret Key.
- Click Enumerate Mailboxes . A list of Mailboxes will be displayed.
Select Objects
Select Objects with Mailboxes Enumerated
- Select or deselect mailboxes.
- Use Select All Items or Remove Selection icons if needed.
- Click Next once selections are made.
To add On-the-fly Classification:
On the Fly Classification
- Enter the Thumbprint value of the tenant’s certificate.
Add the Thumbprint Value
Thumbprint Added
Credentials Validation
Click Finish to complete setup.
## 4. Adding a Profile for Windows Cluster
- Choose the Windows Cluster component.
Add a Windows Cluster Component
## 5. Adding a Profile for SharePoint OnPremise
- Choose the SharePoint OnPremise component.
- Add the Central Admin URL.
Add a SharePoint OnPremise Component
## 6. Adding a Profile for SharePoint Online
- Choose the SharePoint Online component.
- Add the Client ID and Secret Key.
- Click Info to see how to generate the Client ID and Secret Key.
- Click Enumerate Site Collections .
- A list of Site Collection URLs will be displayed.
Add a SharePoint Online Component
Select Objects with Site Collections Enumerated
- Select or deselect items.
- Click Next after selections.
## 7. Adding a Profile for OneDrive for Business
- Choose the OneDrive for Business component.
- Add the Tenant admin URL.
- Click the Info icon for help generating Client ID and Secret Key.
- Click Enumerate User Accounts .
Select Object(s)
Select Objects with User Accounts Enumerated
## 8. Adding a Profile for Dropbox
- Choose the Dropbox component.
- Add the Server Name.
- Add the Authentication.
Add a Dropbox Component
## 9. Adding a Profile for Linux
- Choose the Linux component.
Add a Linux Component
## 10. Adding a Profile for Unix
- Choose the Unix component.
Add a Unix Component
## 11. Adding a Profile for EMC Isilon
- Choose the EMC Isilon component.
Add an EMC Isilon Component
- Only the Select Object(s) step changes for each platform. All remaining steps (Assign Templates, File Types, SQL Settings, Classification Method, Agent Installation) follow the same process as shown in the Windows File Server Profile section.
- Office 365 components require global admin rights .
- Always ensure classification agents are installed properly on remote systems when needed.
## More in Step 2 - Lepide Identify (Discovery & Classification)
- Pre-Requisites and Requirements - Lepide Identify
- Configuration Steps - Lepide Identify
- Configuration for Preview
- Creating a New Profile for Windows File Server - Lepide Identify
- Data Discovery and Classification Reports
- How to Trial and Deploy our DDC
- Files Skipped Due to Size Report

---

PAGE: Creating a New Profile for Windows File Server - Lepide Identify
FILE: kb-creating-a-new-profile-for-windows-file-server-lepide-identify.html

# Creating a New Profile for Windows File Server - Lepide Identify
## On this page
- 1. Adding a New Profile
- 2. Selecting the Windows File Server Component
- 3. Adding Folders
- 4. Assigning Templates
- 5. Creating a Tag and Pattern
- 6. Selecting File Types
- 7. SQL Server Settings
- 8. Classification Server
- 9. Agent Installation
- 10. Uninstalling an Agent
A Profile defines what to scan and how to classify data stored in your environment. Each profile can include one or more templates, tags, and patterns that determine which files are scanned and what kind of sensitive data is identified.
This section explains how to create a new profile for a Windows File Server using Lepide Identify .
## 1. Adding a New Profile
- From the Data Discovery & Classification screen, click on the Profile tab.
- Click the Add icon.
- Add a Profile Name and optional Description .
- Click Next
Profile Information Dialog Box
## 2. Selecting the Windows File Server Component
- The Select Object(s) dialog box is displayed.
Select Objects Dialog Box
- This dialog box lets you add one of the following components:
Windows File Server
NetApp Filer
Exchange On-Premise
Exchange Online
Windows Cluster
SharePoint OnPremise
SharePoint Online
OneDrive
Dropbox
Linux
Unix
The following steps cover the Windows File Server component. The other components are described later in this document.
- Select the Windows File Server component.
- Type in the Username and Password .
Select Object - Windows File Server
## 3. Adding Folders
You will need to specify the folder(s) where the data is stored. There can be multiple folders included within a profile.
- Click the Add icon. A menu is displayed with the following options:
All Shares
Import from Existing DataSet
Import from CSV
Set UNC Path
Scan Shares from audited File Servers
The Add Menu
For this example, select All Shares . The following dialog box appears:
Specify the File Server Path
- Specify the File Server path using \\server name format and click OK .
- Click Next .
Folder Path Specified
## 4. Assigning Templates
- Once the folder path is specified, the Assign Templates dialog box is displayed.
Assign Templates dialog box
- From here you can:
Select one or more existing Templates.
Click the Select All icon.
Click the Remove selection icon.
Click the Add Template icon.
- Add a Name and Description for the Template.
- Click the Add Tag ➕ icon.
Create Template dialog box
- You can do one of the following:
Import From Template
Select from Existing Tags
Create Custom Tag
For this example, choose Create Custom Tag .
## 5. Creating a Tag and Pattern
Create Tag
- Add a Name and Description for the tag
- Click the Add Pattern icon
- If you want to add an existing pattern, click Add Existing Patterns
- To create a new pattern, click Create New Pattern
Pattern Options
## 6. Selecting File Types
- Select the file types you want to scan for Data Classification (the default is All).
- Choose Include / Exclude file types.
File Type Dialog Box
## 7. SQL Server Settings
- Specify SQL Server settings.
SQL Server Settings
## 8. Classification Server
Classification Server
Classification Method options:
- On-the-fly Classification
- Classify Now
- Classification Schedule
- If using a schedule, click Change Schedule .
Define Schedule
- Specify the Classification Server (Console / Local File Server / Remote File Server).
- Click Finish .
Data Discovery & Classification Window showing Profile Progress and Profile Information
## 9. Agent Installation
If an Agent is not installed, a prompt appears.
Message Box Asking to Install an Agent
### 9.1 Install an Agent
The DDC Agent should be uninstalled after installing the latest setup.
Install Agent Dialog Box
- Click the Add Server icon.
Add Server Dialog Box
- Enter the server information: -IP address -Agent Path ( \\server\sharedfolder ) -Username & Password
- Click Install
Agent is Successfully Installed
- Click Close , then Finish .
## 10. Uninstalling an Agent
- Go to the Data Discovery & Classification screen.
- Select the Agents tab.
Data Discovery & Classification Screen
- Select the agent you want to uninstall.
- Click the Uninstall icon.
Uninstall Agent Dialog Box
Uninstall Agent
- Click Yes to start uninstalling.
- Click Close .
Confirm Uninstall of the Agent
- The DDC Agent should always be uninstalled before installing a newer version.
- Classification schedules can be created or modified at any time from the Profiles tab.
- Web Console notifications for scan start and completion can be configured separately
## More in Step 2 - Lepide Identify (Discovery & Classification)
- Pre-Requisites and Requirements - Lepide Identify
- Configuration Steps - Lepide Identify
- Configuration for Preview
- Creating a New Profile for Other Platforms - Lepide Identify
- Data Discovery and Classification Reports
- How to Trial and Deploy our DDC
- Files Skipped Due to Size Report

---

PAGE: Creating Custom Patterns in the DDC Profile
FILE: kb-creating-custom-patterns-in-the-ddc-profile.html

# Creating Custom Patterns in the DDC Profile
Creating custom patterns in the DDC profile.
The Customer wants to setup some custom pattern for their Hong Kong ID for the Data Discovery Classification profile.
The steps performed during the session were as below:
- Go to the Data Discovery and Classification section and click on Patterns as shown below:
- Go to the Patterns tab and create a custom Pattern by clicking on the + icon.
- In the Create New Pattern page, entered the details. In the Type filed select String. Also added the supporting evidence and saved the pattern for example:
- After that added that Pattern in the Tags --- Templates ---- and after that we created a Profile.
- Selected the shared folders that contain the Hong Kong ID and Confidential and Secret keywords.
- Execute the scan and scan got completed successfully.
- From the Permission & Privileges – Risk Analysis -Sensitive Data – Classified files, the report has started generating the updated records.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: Current Permission Scan is in Progress State
FILE: kb-current-permission-scan-is-in-progress-state.html

# Current Permission Scan is in Progress State
## Current Permission scan is in progress state and the LepideELMProPerm.exe is not showing in details.
The Customer informed us that the CPA scan status is showing ‘In-progress’ and they want to delete the dataset and start from the beginning.
The steps followed to troubleshoot the issue are as follows:
- We suggested selecting the CPA dataset profile and clicking on the refresh button. If the status of the CPA scan is still showing as ‘In progress’, we suggested to the customer that the likely reason was that the Lepide Services or the Lepide Server has been restarted.
- We suggested that the Customer go to the Installation directory and then delete the profiles as shown in the screenshot below as reference:
- After deleting the Profiles, go to the Current Permission Scan Settings and click the Refresh button to confirm that the dataset which was showing ‘In progress’ has been deleted.
- Create a new dataset
- Start the scan and ensure that the LepideELMProPerm.exe is running while the scan is running.
- We suggested to the Customer that while the scan was running, to ensure that the Lepide Services or Lepide Server are not be restarted.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: Data Discovery and Classification Reports
FILE: kb-data-discovery-and-classification-reports.html

# Data Discovery and Classification Reports
## 1. Reports
The classified reports for each service are available in the Lepide Identify Reports section of the Lepide Web Console .
### 1.1 Running a Report
To generate a data classification report:
- From the Home screen, select the Lepide Identify .
Web Console Home Screen
- The Identify-Reports window opens and displays the all the available reports:
Reports Section
- To view the reports available within a specific folder, click the folder name. For example, click OneDrive.
- To expand the list of reports within a folder, click the + icon.
- Select the required report by clicking its name. For example, select Classified OneDrive Objects Report.
- Apply the required filters.
OneDrive Reports Section
- Click Generate Report and the report is generated.
### 1.3 Previewing Classified Data
A Preview column is available in the generated report. Each record contains a Preview icon that allows you to view the classified data.
To preview classified data:
- Locate the record that you want to review.
- Click the Preview icon for the record.
Preview Data
- Server
- File Path
- File Type
- In the Pattern List column, select the pattern for which you want to view the classified data.
- The Total Count column displays the total number of matches identified for the selected pattern.
- The Value panel displays all values that match the selected pattern.
- Select the value you want to search for in the Preview pane. The preview navigates to the first occurrence of the selected value.
- The file preview is displayed in the Preview pane, with the classified values highlighted in yellow .
For example, if a TXT file has been classified, selecting a pattern displays the corresponding matched values and highlights those values within the file preview.
- The duplicate count for each value is displayed next to the corresponding value.
Navigation Button
- Use the Next and Previous navigation button to navigate between duplicate occurrences across multiple pages of the preview.
#### 1.4 Highlighting Duplicate Values
For TXT and DOCX files:
- Every occurrence of a duplicate value is highlighted in pale orange.
- The currently selected duplicate occurrence is highlighted in orange.
The following images illustrate the duplicate-value highlighting behavior:
TXT File:
Preview for TXT Format
DOCX File:
Preview for DOCX Format
- For Exchange Online , the email preview is displayed in the format shown below.
- To initiate the search, select the attachment in which the search is to be performed.
Preview for Email Format
PDF File :
- For PDF files, the highlighting of classified values in the preview panel follows the color reference below.
Highlight Color Reference
Color | Description
Yellow | All values matching the selected pattern
Pale Orange | All occurrences of the selected value
Green | The current occurrence selected during duplicate navigation
Preview for PDF Format
PPTX File:
- For PPTX files, the search is performed slide by slide , and the classified values are highlighted in yellow in the Preview panel, as shown below:
PNG File:
Preview for PNG Format
- For PNG files, the search is performed on the extracted text , and the classified values are highlighted in the Preview panel, as shown below:
### 1.5 Files Skipped Due to Size Report
This report will list any files which have been skipped from data classification due to their size.
To run the report:
- From, the Lepide Web Console Home Page, select Lepide Identify, Reports, Files Skipped Due to Size
- Click Generate Report
- The report will run and can be sorted, filtered and exported to CSV and PDF formats
Files Skipped Due to Size Report
## More in Step 2 - Lepide Identify (Discovery & Classification)
- Pre-Requisites and Requirements - Lepide Identify
- Configuration Steps - Lepide Identify
- Configuration for Preview
- Creating a New Profile for Windows File Server - Lepide Identify
- Creating a New Profile for Other Platforms - Lepide Identify
- How to Trial and Deploy our DDC
- Files Skipped Due to Size Report

---

PAGE: Data Insertion Errors Due to SQL Express Database Size Limit and Insufficient Server Resources
FILE: kb-data-insertion-errors-due-to-sql-express-database-size-limit-and-insufficient-server-resources.html

# Data Insertion Errors Due to SQL Express Database Size Limit and Insufficient Server Resources
## On this page
- Issue Summary
- Observations
- Root Cause
- How to Troubleshoot
- Immediate Resolution — Create a New Database
- Long-Term Recommendations
- Prevention Checklist
- Status
## Issue Summary
Lepide Auditor stops inserting audit data into the database across multiple file servers. Logs accumulate in the agent queue and are not processed.
This issue occurs in environments using Microsoft SQL Express as the database service. SQL Express has a hard 10GB per database size limit. When any individual Lepide database reaches this limit, data insertion halts immediately for that database — and if action is not taken promptly, logs continue to accumulate, further straining the server.
## Observations
- Data insertion failure notification appears in Lepide for one or more file servers
- File server reports show no new data in reports — audit logs stop updating
- Multiple file servers affected simultaneously if databases on each are near or at the size limit
- Server CPU and RAM usage increases as unprocessed logs accumulate in the agent queue
- Issue recurs periodically as new databases fill up over time
## Root Cause
The issue is caused by two compounding factors occurring together:
### Factor 1 - SQL Express 10GB Database Size Limit
Microsoft SQL Express enforces a strict 10GB maximum size per database. When a Lepide audit database reaches this limit:
- All new data insertion to that database stops immediately
- Lepide generates a data insertion failure notification
- Audit logs from file server agents are no longer written to the database and begin queuing
SQL Express does not warn proactively as the database approaches 10GB. The insertion simply stops when the limit is hit. If the notification is missed or ignored, logs continue to accumulate silently.
### Factor 2 - Insufficient Server Resources
When logs accumulate in the agent queue due to the database limit being hit, the server must hold those unprocessed logs in temporary storage. If the server has insufficient RAM (e.g., 16GB) or limited free disk space on the database drive (e.g., only 15GB free), this log accumulation causes:
- High RAM usage as the backlog builds up
- Disk space on the C drive filling up with temporary log files (if Lepide is installed on the C drive)
- Degraded overall server performance affecting the Lepide console responsiveness and other services
## How to Troubleshoot
### Step 1 – Check for Data Insertion Failure Notifications
In the Lepide console, check for any data insertion failure notifications or error alerts. These will identify which file server(s) and which database(s) are affected.
### Step 2 – Check Database Size in SQL Server Management Studio
Open SQL Server Management Studio (SSMS) on the Lepide server. Connect to the SQL Express instance and check the size of each Lepide database:
- Right-click on the affected database > Properties > General
- Check the Size field — if it is at or above 10GB, the limit has been reached
### Step 3 – Check Server Resource Usage
Open Task Manager on the Lepide server and check:
• Disk space on C drive and database drive — check available free space in File Explorer
## Immediate Resolution — Create a New Database
The fastest way to restore data insertion is to create a new database in Lepide and point the affected file server to it. This immediately bypasses the full database and resumes log processing.
The steps to do this are as follows:
- Open the Lepide console and navigate to the affected file server configuration.
- Create a new database — name it clearly with the year or a sequence number (e.g., LepideFileServer_2026_DB2) so it is easy to identify later.
- Save the configuration . Data insertion will resume immediately.
- Verify data is flowing by checking the file server report. New logs should appear within a few minutes.
Data insertion resumes immediately after creating a new database. All previously accumulated logs in the agent queue will begin processing automatically.
If there is a large backlog of accumulated logs, expect increased CPU and RAM usage for 1-2 days while the backlog is processed. This is normal and will stabilize once the queue is cleared.
Historical data from the old (full) database is not lost. It can be accessed via the Explore Backup option in the Lepide console — select the old database to browse historical audit records.
## Long-Term Recommendations
### Recommendation 1 — Monitor Database Size Regularly
Check Lepide database sizes in SSMS at least once every 1–2 weeks , especially in environments with multiple file servers and high log volumes. Do not wait for a failure notification - proactively create a new database before the 10GB limit is reached.
### Recommendation 2 — Increase Server RAM
For environments with multiple file servers generating high log volumes, a minimum of 32GB RAM is recommended . Low RAM (16GB) significantly increases the risk of performance degradation when log backlogs accumulate due to database limit events.
### Recommendation 3 — Increase C Drive Free Space
Ensure at least 100GB of free space is maintained on the C drive at all times (if Lepide is installed on the C drive). Temporary log files accumulate quickly during a database limit event, and a nearly-full C drive will make the situation significantly worse.
## Prevention Checklist
- Check all Lepide database sizes in SSMS every 1–2 weeks
- Set a reminder to create a new database when any database reaches 8GB (before hitting the 10GB limit)
- When you receive a data insertion failure notification - act immediately and create a new database. Do not wait.
- Maintain at least 32GB RAM on the Lepide server in multi-file-server environments
- Keep at least 100GB free on the C drive and Database drive at all times
- Keep Lepide updated to the latest version
- Plan for a SQL Express to licensed SQL Server upgrade for long-term stability
## Status
Resolved - Creating a new database immediately restored data insertion. Accumulated log backlog began processing automatically.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: Data Insertion Failed Message showing in the Details section of the Active directory module
FILE: kb-data-insertion-failed-message-showing-in-the-details-section-of-the-active-directory-module.html

# Data Insertion Failed Message showing in the Details section of the Active directory module
The Customer informed us that they are receiving an Alert for the Active Directory component that the data insertion failed: Conversion failed when converting date and/or time from character string as shown in the screenshot below:
The steps taken to troubleshot the issue are as follows:
- Checked that the data insertion status is showing failed as per above error message.
- From the Lepide Installation folder go to the domain folder and check the DB_Temp folder .
- In the Successful logon logoff folder that is AD_GP_TYPE2_1 there is a log which is showing in absurd characters and that was not processing.
- We deleted that log and then clicked on refresh in the AD properties.
- The status is now showing Data insertion successful.
- Failed logon queries from the Customer were also addressed.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: DDC Scan Issue: Troubleshooting Steps and Resolution
FILE: kb-ddc-scan-issue-troubleshooting-steps-and-resolution.html

# DDC Scan Issue: Troubleshooting Steps and Resolution
Troubleshooting Note: DDC Scan Issue
The customer reported an issue with the DDC scan being stuck at 1%.
The following troubleshooting steps were performed:
- Verified that the scan was not progressing and remained stuck at 1%.
- Checked the DDC agent machine and found that the processed data file was not being generated.
- Reviewed the Event Viewer logs and identified errors related to the DDC agent.
- Noted that OCR was enabled and all file types, including .pdf, were selected by default.
- Advised that the issue could be caused by corrupt .pdf files affecting the scan process.
- Disabled the .pdf file type along with other unnecessary file types and turned off the OCR option.
- Restarted the DDC scan and requested the customer to monitor the progress.
- Confirmed that the scan resumed successfully, as the processed data file was created and records indicated that the scan was in progress.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: Disable Non-SSL Port 7779 After Configuring SSL on Port 443
FILE: kb-disable-non-ssl-port-7779-after-configuring-ssl-on-port-443.html

# Disable Non-SSL Port 7779 After Configuring SSL on Port 443
### Issue Description
The Lepide Data Security Platform web console has been successfully configured to use an SSL certificate and is accessible through HTTPS on port 443 . However, the server is still listening on the non-SSL port 7779 .
The requirement is to disable port 7779 so that the application only responds through the secure SSL port 443 .
### Cause
By default, the Lepide Apache configuration may still have the non-SSL listener enabled on port 7779. This needs to be disabled manually from the Apache configuration file.
### Resolution
Follow the steps below to disable port 7779:
Step 1: Navigate to Apache Configuration File
- Go to the following location on the Lepide server:
C:\Program Files (x86)\Lepide Data Security Platform\LDSP web console\apache\conf\httpd.conf
Step 2: Edit the httpd.conf File
- Open the httpd.conf file using a text editor (Run as Administrator).
- Search for the following line:
Listen 7779
- Add a # before the line to comment it out:
#Listen 7779
Step 3: Save Changes
- Save the httpd.conf file after making the changes.
Step 4: Restart Lepide Services
- Lepide Apache Service
- Lepide MySQL Service
Step 5: Verify the Configuration
- Launch the Lepide web console again.
- Verify that the application is accessible through:
https://<server-name>:443
- Confirm that port 7779 is no longer responding.
### Result
After disabling the Listen 7779 entry and restarting the Lepide services, the server will stop listening on the non-SSL port 7779 and will only accept connections through the secure SSL port 443.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: e Discovery User Guide
FILE: kb-e-discovery-user-guide.html

# e Discovery User Guide
## On this page
- 1. Introduction
- 2. How Lepide Helps with e-Discovery
- 3. Starting e-Discovery
- 4. Setting Up a Case
## 1. Introduction
E-discovery (electronic discovery) is the legal procedure for locating, collecting, and delivering Electronically Stored Information (ESI) as evidence to be used in court cases or investigations. Information governance programs frequently incorporate e-discovery since it is an obligatory legal and regulatory requirement.
E-discovery is frequently ignored by organizations and only becomes meaningful after a case is launched. Moreover, the e-discovery process is often unfamiliar ground for many organizations with investigations into data privacy concerns and digital infiltration proving to be a challenge, even with experienced internal staff.
Organizations that store large amounts of data need to know exactly what data they have, and where it is located. Large databases might take months to search, and investigators need to have access to the right information quickly.
## 2. How Lepide Helps with e-Discovery
The Lepide Web Console provides an out-of-the-box e-Discovery tool that will scan your repositories to locate files containing Personally Identifiable Information (PII).
Our Solution allows you to combine multiple values as well as search an expansive range of file types ensuring you get the most accurate results possible, thereby avoiding time-consuming false positives.
## 3. Starting e-Discovery
- Hover over the Identify icon on the menu to the left side of the screen
e-Discovery Menu Option
- Select e -Discovery
The e-Discovery screen will be displayed:
e-Discovery Screen
## 4. Setting Up a Case
The first step in the e-Discovery process is to set up a Case to specify the details of the data you want to find. A case can be Non Indexed or Indexed depending on your requirements and the instructions for setting these up are given in Sections 4.2 and 4.3 of this guide.
You can use Local Host or an Agent when setting up an e-Discovery Case. The following steps explain how to install an Agent:
### 4.1 Install Agent
- Click the Settings tab (top of the screen next to the Cases tab)
- This will display the Settings window with Categories listed on the left hand side
- Ensure that the Agents category is displayed by clicking the Agents icon:
- All installed agents are listed here
- Agent settings can be edited by clicking the icon
- To add a new Agent, click the Install Agent button
This displays the Install Agent dialog box:
Install Agent
To add a new agent:
- Click the icon
This displays the Add Server dialog box:
Add Server
- IP Address: Add the IP Address
- Agent Path : Use \\Server name\Share name format
- User Name : Use domain name\User name format
- Password : Enter Active Directory password
- Click Done when finished
- Once all the Agents have been added, check the box(es) to select Agents individually or choose Select All to select all Agents
- Click the Install button to install the Agents.
Install Agent with Server Added
### Creating a New Case – Non Indexed
To create a non indexed Case:
- On the top left of the screen are two tabs: Cases and Settings
- Ensure that the Cases tab is selected
- Click the button (top right of the screen)
- The Create New Case dialog box is displayed:
Create a New Case
- Type in the Name of the case and add a Description
- Click Next
The Select Objects dialog box is displayed:
Select Objects
- Select the Component from the drop down list
- Select Non Index for the Search Type . To use the Index Search Type, please refer to section 4.3 of this guide
- Add the User Name in Domain name\User name format
- Type the Password (this is the Active Directory login password)
- Click the Add File Server button to add a File Server. The file server will be listed at the bottom of the dialog box.
- Click the Add UNC Path to specify a UNC path in this format: \\Server name\Share name. This will be listed at the bottom of the dialog box.
Select Objects for Non Index
The File Type dialog box is displayed:
File Type
This allows you to specify all the details for the files you want to find. The more specific you can be here, the better the search results will be.
Choose the following:
- File Criteria: All, Include or Exclude
File Criteria
- If you choose Include or Exclude , the following file type options will be displayed:
Select from File Types
This is a long list of file types. Scroll down to see the complete list.
Check or uncheck the file type boxes to choose which ones you want to Include or Exclude
- Enable OCR: Check enable OCR (Optical Character Recognition) if you want image files containing text to be scanned
- Select All: Check this box to select all file types
- Search File Type: Type a file type here to search for and it will list all file types containing that value.
For example, if you type .doc into the search box, it will show *.doc, *.docx and *.docm and so on.
Search File Type
- Click the icon to add a file type
Add File Type
- Type the file type name and click Add
- If you want to remove this file type, select the file type to be removed and click the icon
- Check Last Modified to specify a date when the file(s) was last modified
Last Modified Date
- File Size Limit: This can be KB or MB. The suggested limit is 20MB
- Search For: Here you can type strings of characters that you want to search for. Click Add to add each string.
In the example below where we are searching for Marty Byrde we could add search strings for his name, address, DOB and so on
- Choose the Operator . In this case it is OR to search for any of the strings
Each string will be displayed at the bottom of the dialog box along with the operator specified:
Add Character Strings
The Search Server dialog box will be displayed:
Search Server
Here you can specify when the Search should start:
- Search Now – search immediately
- Do not Search – the Case is set up, but the search can be initiated at a later date
- Search Later - specify a date and time for the search to start
- Choose Local Host or Agent Server
- If you choose Agent Server , you will need to click the Validate Agent button
Validate Agent
- No of Threads: For quick results keep the minimum thread count value as 20
- A message will appear: Case Created Successfully
The Case will be listed in the e-Discovery screen:
### 4.3 Running a Report
Once a Case has been set up, and a scan has been run, you can run a report to see the data returned based on the criteria specified in the Case.
- From the e-Discovery screen, click the icon next to the case on which you want to run the report
This will show the following menu:
Case Action Menu – Non index
- Choose Success Report
The Report is displayed:
Success Report
- The Case Name, Operator and search strings are shown at the top of the screen
- File Server and File Paths are listed for all the files that have been found to contain the search criteria we specified in the Case
- The report can be Exported to CSV or PDF by clicking the Export button
Here is an example of a report exported to PDF format:
Report Exported to PDF Format
#### 4.3.1 Other Non Index Case Action Menu Options
The other menu options are as follows:
- Start Scan: Starts the scan running
- Remove: Delete the Case
If you choose Remove , you will have to confirm the action:
Confirm Removing the Case
- Edit: Edit the scan settings
- Failed Report: List all Failed Reports for this Case
### 4.4 Creating a New Case – Indexed
When you create a new case which is Indexed you will need to select a Location . A Location contains server and file type information and once a location has been created, you can use it for multiple cases.
The steps for setting up a new Location are given below. If you already have the Location set up, then you can move to Section 4.4.2 of this guide.
#### 4.4.1 Create a New Location
The steps to create a Location, to use with an indexed case, are as follows:
- From the e-discovery window, choose the Settings tab
- This will display the Settings window with Categories listed on the left-hand side
All Location Names are listed on this screen
- To add a new Location, click the button
This displays the Create New Location dialog box:
Create New Location
- Type in the Name of the location and add a Description
- Select the Component
- Index will be selected for the Search Type
- To add an entire file server to be indexed, click the Add File Server button. Once added, the file server will then be listed at the bottom of the dialog box.
- To add a specific location to be indexed, click the Add UNC Path in this format: \\Server name\Share name. Once added, this will then be listed at the bottom of the dialog box:
Select Objects with UNC Path Specified
Index Server
- Index Now – search immediately
- Do not Index – the Case is set up, but the search can be initiated at a later date
- Index Later - specify a date and time for the search to start
- If you choose Agent Server, you will need to click the Validate Agent button
- A message will appear: Location Created Successfully
The Location will be listed in the e-Discovery screen:
e-Discovery Screen with Location Listed
#### 4.4.2 Create Case
Once you have set up a Location, you can create an indexed Case. The steps for doing this are as follows:
- On the left of the e-Discovery screen are two tabs: Cases and Settings
- Click the + Create Case button (top right of the screen)
- Select Index for the Search Type . To use the Non Index Search Type, please refer to Section 4.1
- Select the Location. For information on how to create a Location , please refer to https://lepide.atlassian.net/wiki/spaces/LEPKB/pages/edit-v2/4056743940#4.4.1-Create-a-New-Location
Select Objects with Location Names Displayed
- The Location Name will be displayed at the bottom of the dialog box:
- Click Done
The Case name will be displayed. Indexed cases are shown in blue while non-indexed cases are shown in black.
#### 4.4.3 Specify the Search Criteria for an Indexed Case
Once an Indexed Case has been set up, you can specify the search criteria.
- Click on the Case Name (shown in blue for an Indexed Case)
- Type the search string and click Add
Search String
- The string will be displayed at the bottom of the dialog box
- From the Operators drop down list, select AND/OR as required
- Click Search
- The results will be displayed at the bottom of the screen:
Search Results
- From here you can click the icon to preview the file:
File Preview
- Click Close and then click Export to export the file to PDF or CSV format:
Files Exported
#### 4.4.4 Action Menu for Indexed Cases
- From the e-Discovery screen, click the icon
Case Action Menu – Index
The Action Menu options are as follows:
- Search: Display the Search dialog box
## More in Using the Platform
- Web Console User Guide
- Lepide AI User Guide
- Using Lepide Reports
- Upgrading and Reinstalling the Lepide Data Security Platform
- How to Configure Threat Detection Workflows
- How to Report on Stale Data
- How to Secure Copilot using Lepide
- How to Compare Group Policies

---

PAGE: Enable Auditing Manually
FILE: kb-enable-auditing-manually.html

# Enable Auditing Manually
## On this page
- 1. Introduction
- 2. Enable Auditing Automatically
- 3. Issue
- 4. Solution
- 5. Restore Backed up Group Policy
## 1. Introduction
Welcome to the Enable Auditing Manually guide created for Lepide Data Security Platform. This solution provides a comprehensive means of auditing Active Directory, Group Policy, Exchange Server, SharePoint, SQL Server, and File Server.
This guide helps you to enable domain auditing manually. If you have any questions at any point in the process, you can contact our Support Team. The contact details are mentioned at the end of this document.
## 2. Enable Auditing Automatically
Option to Enable Auditing Automatically
While adding a domain, after you provide the appropriate details, the Lepide Data Security Platform shows the following dialog box to enable auditing at the domain level automatically.
While modifying the properties of an already added domain, the Enable Audit option appears for Domain Credentials property.
Modifying an Existing Domain
Enable Auditing
Enter either IP Address of the primary domain controller or name of the domain. Select any of the following options.
- Create New Policy (Recommended): Select it to create a new Domain Controller Policy. Once selected, you have to provide the name of new Group Policy to be created.
Creating new Group Policy
Click OK to create a new Group Policy at the domain to enable the auditing.
- Use Selected Domain Controller Policy: This option lets you select a policy to enable the auditing.
Select a GPO
Select this option to enable its section. Perform the following steps to select an existing Group Policy.
- If a Group Policy is not listed here, you can click the icon to rescan the domain for listing the updated set of Group Policies.
- You cannot select Default Domain Controller Group Policy or Default Domain Group Policy to enable the auditing using Lepide Data Security Platform. If you try, the following error message appears on the screen.
Error Message while Enabling Auditing at Default Domain Controller Policy
- Select a custom Group Policy created at the Domain Level or Domain Controller Level upon which the auditing setting has to be applied.
- Make sure to check Create backup of selected GPO before enable auditing box if you are enabling the auditing on an existing Group Policy. This backup allows you to restore the previous default Domain Controller Policy if any issue persists after enabling the auditing. It is recommended to create a new Domain Controller Policy to enable the auditing to avoid any such issue.
- Click OK. The software tries to enable the auditing and create the backup of the selected group policy on the server in "%systemdrive%\Windows\Lepide\GPOBKP_24-01-2017 18_13_35\" folder. Here, 24-01-2017 will be replaced with the date and 18_13_35 will be replaced with the time when you have clicked OK to enable auditing on the selected policy.
If you face any issue in future, you can use this backup to restore the policy to the earlier state. Refer to Section 5 of this document restore the group policy.
- Wait until the auditing is enabled.
## 3. Issue
If Lepide Data Security Platform faces any problem in enabling the auditing, it displays the following error message while adding/modifying the domain.
Error message for problem in enabling the auditing
In such cases, you have to enable the auditing settings manually on the Windows Server.
## 4. Solution
Auditing settings of the Active Directory environment could be set up as follows:
Auditing Entries for | AD Forest Partition for | Object | Access type | Apply onto
All Active Directory objects | Domain naming context | Everyone | Successful | This object and all descendant or child objects.
Active Directory Configuration Objects | Configuration context | Everyone | Successful | This object and all descendant or child objects.
Active Directory Schema Objects | Schema Context | Everyone | Successful | This object and all descendant or child objects.
If Lepide Data Security Platform displays any error message or does not enable the auditing, then you have to enable the auditing manually in the domain in both Group Policy Management Console and ADSIEdit Console. The steps to be performed in both consoles are listed below.
### 4.1 Enable Auditing using Group Policy Objects
You have to enable the local and advanced auditing policies in the Group Policy Management Console.
#### 4.1.1 Enable Local Audit Policies
Follow the steps below to configure the Audit Polices for Windows Server 2008, Windows Server 2008 R2, Windows Server 2012, Windows Server 2012 R2 and Windows Server 2016.
- Go to Start Menu 🡪 All Programs 🡪 Administrative Tools 🡪 Group Policy Management . It opens Group Policy Management."
NOTE : You can also type GPMC.msc in Run box and press Enter to access it.
- In the left panel of Group Policy Management Console, navigate to "Forest: domain.com 🡪 Domains 🡪 domain_controller.com 🡪 Domain Controllers .
- Select an already existing customized policy in Domain Controllers folder, which is active and enabled on the domain controller organizational unit.
NOTE : We do not recommend to edit Default Domain Policy or Default Domain Controllers Policy to enable auditing at domain level for Lepide Data Security Platform.
- If an existing custom policy does not exist, right-click on Domain Controllers node.
Option to Create a New Group Policy
- Click Create a GPO in this domain, and Link it here..." to create a new Custom Group Policy. This command also links the newly created Group Policy to the domain controller’s node.
- The following dialog box appears on the screen, in which you have to provide the name of new policy.
Dialog Box to Create a New Group Policy
- Enter the name of new Group Policy. Keep none selecting in Source Starter GPO .
- Click OK to create the new Group Policy Object. It takes you back to Group Policy Management Console, which now shows the newly created Group Policy in the left panel under Domain Controllers node.
- Right-click newly created Group Policy to access the following context menu.
Option to edit Group Policy
- Click Edit to access Group Policy Management Editor for the selected policy.
- Browse to Computer Configuration 🡪 Policies 🡪 Windows Settings 🡪 Security Settings 🡪 Local Policies 🡪 Audit Policy . It displays the policies in the Right Panel.
Group Policies
- Audit account logon events
- Audit Account Management
- Audit directory service access
- Audit Logon Events
- Audit Policy Change
- Double-click Audit account logon events policy to access its properties.
Properties of Account Logon Events
- Check the Define these policy settings box. It enables the subsequent section.
- Check both Success and Failure boxes under Audit these attempts.
- Click Apply and OK . It takes you back to Group Policy Management Editor , which now shows the configured policy.
The Required Policies have been Configured
NOTE : Do not close the Group Policy Management Editor as you have to perform more steps here to enable the Advanced Audit Policies, which are mentioned in the next section.
#### 4.1.2 Enable Advanced Audit Policies
There are two different methods for Windows Servers to enable the advanced auditing policies in Group Policy Management Console. You have to run the commands on Command Prompt for Windows Server 2008, whereas you have to use Group Policy Management Console for Windows 2008 R2, Windows Server 2012, Windows Server 2012 R2, and Windows Sever 2016.
Start the Command Prompt using Administrator privileges and execute the following commands one by one.
- Auditpol /set /category: Account Logon /success:enable /failure:enable
- Auditpol /set /category: Account Management /success:enable /failure:enable
- Auditpol /set /category: DS Access /success:enable /failure:enable
- Auditpol /set /category: Logon/Logoff /success:enable /failure:enable
- Auditpol /set /category: Object Access /success:enable /failure:enable
- Auditpol /set /category: Policy Change /success:enable /failure:enable
You must perform the following steps to enable the Advanced Auditing Policies in the same customized Group Policy Object, in which you have enabled the Local Auditing Policies in the previous steps.
- In the left panel of Group Policy Management Editor, navigate to Computer Configuration → Policies → Windows Settings → Security Settings → Advanced Audit Policy Configuration → Audit Policies . It displays the different policy categories in the Right Panel.
Group Policy Objects Management Editor
- Audit Credential Validation
- Audit Kerberos Authentication Service
- Audit Kerberos Service Ticket Operations
- Audit Other Account Logon Events
- Audit Application Group Management
- Audit Computer Account Management
- Audit Distribution Group Management
- Audit Other Account Management Events
- Audit Security Group Management
- Audit User Account Management
- Audit Detailed Directory Service Replication
- Audit Directory Service Access
- Audit Directory Service Changes
- Audit Directory Service Replication
- Audit Account Lockout
- Audit IPsec Extended Mode
- Audit IPsec Main Mode
- Audit IPsec Quick Mode
- Audit Logoff
- Audit Logon
- Audit Network Policy Server
- Audit Other Logon/Logoff Events
- Audit Special Logon
- Audit Application Generated
- Audit Certification Services
- Audit File Share
- Audit File System
- Audit Filtering Platform Connection
- Audit Filtering Platform Packet Drop
- Audit Handle Manipulation
- Audit Kernel Object
- Audit Other Object Access Events
- Audit Registry
- Audit SAM
- Audit Audit Policy Change
- Audit Authentication Policy Change
- Audit Authorization Policy Change
- Audit Filtering Platform Policy Change
- Audit MPSSVC Rule-Level Policy Change
- Audit Other Policy Change Events
- Click Account Logon category in the left panel to list all of its policies.
Account Logon Policies
- In the Right Panel, double-click any policy say Audit Credential Validation to access its properties.
Properties of Audit Credential Validation
- Check both Success and Failure boxes.
- Click Apply and OK. It takes you back to Group Policy Management Editor , which now shows the configured policy.
- Execute the above steps to configure other policies of Account Logon category.
- Follow the same steps to configure all policies in the above-listed categories.
- Close the Group Policy Management Editor. It takes you back to Group Policy Management Console.
- Select the newly created Group Policy to view its details the right panel.
- In Right Panel, the Security Filtering section lets you select the objects like users, groups and computers on which this policy will be applied.
- Click Add to display the box to add the objects upon which this policy will be applicable.
- Type Everyone in the text box as adding everyone means this Group Policy will be applicable on all Active Directory Objects.
Selecting Everyone
Click Check Names . It verifies the provided entry and formats it as a link.
- Click OK to add it. It takes you back to Group Policy Management Console , which now shows Everyone has been added to the selected custom Group Policy.
Added Everyone to apply new Group Policy on all Active Directory Objects
- Close Group Policy Management Console .
- In Run box or at Command Prompt , execute the following command to update the Group Policy on all domain controllers.
gpupdate /force
Updating Group Policy
### 4.2 Enable Auditing using ADSIEdit.msc
Perform the following audit settings using the ADSIEdit.msc on any Windows Server. Visit http://technet.microsoft.com/en-us/library/cc773354(v=ws.10).aspx to know more about installing and using ADSIEdit.msc.
You have to perform the following steps for all Windows Server.
- Open ADSIEdit.msc using the Run dialog box. You can also open it from Start Menu 🡪 Administrative Tools 🡪 ADSIEdit ”.
- Connect to the Active Directory. Select any node and perform below steps. Repeat these steps for each root node.
- Right-click on the root ADSI Edit and select Connect to .
- Default Naming Context
- Configuration
- Schema
NOTE: We will connect to all these naming contexts one by one and then turn on their auditing.
Select the naming context to which you want to connect
- Select Default Naming Context .
- Click OK to establish the connection. Default Naming Context will be connected and its root node will be displayed in Left Panel .
- Expand the root node to access the domain controller’s node – DC=www,DC=domain,DC=com .
- Again, right click on ADSIEdit parent node and select Connect To .
- In Connection Settings box, select Configuration for naming context and click OK .
Connecting to Root Configuration
- It connects ADSI Edit to the Domain Configuration and displays its root node in the Left Panel.
- Expand the node to access CN=Configuration,DC=www,DC=domain,DC=com .
- Right click on ADSI Edit parent node and select Connect To .
- Select Schema as the naming context and click OK to connect to it.
Connecting to Schema
- It connects ADSI Edit to the Schema and displays its root node in the Left Panel.
- Expand its node to access CN=Schema,CN=”Configuration,DC=www,DC=domain,DC=com .
- DC=www,DC=domain,DC=com
- CN=Configuration,DC=www,DC=domain,DC=com
- CN=Schema,CN=Configuration,DC=www,DC=domain,DC=com
- The user has to perform the following steps one by one for each of the above nodes.
- Right click on DC=www,DC=domain,DC=com under Default Naming Context .
Right click on root node of Default Naming Context
Figure 24: Right click on root node of Default Naming Context
- Select Properties option to access its properties.
- Switch to Security tab.
- Click Advanced button to access the Advanced Security settings.
- Switch to Auditing tab in Advanced Security Settings .
Auditing tab
- Click Add to add Everyone for auditing using the following box:
Add User
- Type Everyone to audit the changes made by all objects.
- Click Check Names to verify the username.
- Click OK to add the user. It shows Auditing Entry dialog box.
Auditing Entries for www
- Select This object and all descendant objects in Apply onto drop-down menu.
- Click Full Control in Successful column first.
- Full Control
- List contents
- Read all properties
- Read permissions
Keep other entries checked in Successful column.
- Make sure all checkboxes in Failed column are blank or not checked.
- Keep Apply these auditing entries to objects and/or containers within this container only unchecked.
- Click OK to apply the auditing entries. It takes you back to Auditing tab of Advanced Security Settings.
- Click Apply and OK to apply the auditing settings.
- Close Properties .
- Close the window of ADSIEdit.msc.
## 5. Restore Backed up Group Policy
While enabling the auditing, Lepide Data Security Platform lets you select an existing Group Policy or create a new one. If you are selecting an existing Group Policy, the solution allows you to take its backup. The backup is created on the server in "%systemdrive%\Windows\Lepide\GPOBKP_24-01-2017 18_13_35\" folder. Here, 24-01-2017 will be replaced with the date and 18_13_35 will be replaced with the time when you have clicked OK to enable auditing on the selected policy. You can perform the following steps to restore the Group Policy using this backup to restore to its earlier state before enabling the auditing.
- Go to Start → Administrative Tools → Group Policy Management Console to access its console.
- In the left panel of Group Policy Management Console , browse to Forest → www.domain.com .
- Right click on Group Policy Objects node and click Manage Backups option.
Option to manage the Group Policy Backups
- Manage Backups dialog box appears on the screen.
Manage the backups of Group Policies
- Click Browse and open "%systemdrive%\Windows\Lepide" folder.
- Now select GPOBKP_*" folder of that date and time when you have selected to create the backup while enabling the auditing.
- Click "OK . It takes you back to Manage Backups dialog box that shows the Group Policy from the selected backup.
- You can click Restore to restore this backup.
## More in Using the Platform
- Web Console User Guide
- Lepide AI User Guide
- e Discovery User Guide
- Using Lepide Reports
- Upgrading and Reinstalling the Lepide Data Security Platform
- How to Configure Threat Detection Workflows
- How to Report on Stale Data
- How to Secure Copilot using Lepide

---

PAGE: Enable Logon and Logoff Events Monitoring
FILE: kb-enable-logon-and-logoff-events-monitoring.html

# Enable Logon and Logoff Events Monitoring
## On this page
- 1. Introduction
- 2. Issue
- 3. Manage Logon/Logoff Audit Module
- 4. Generate Logon.exe file
- 5. Create Group Policy Object at Server
## 1. Introduction
This guide takes you through the necessary steps to enable the auditing of logon/logoff events. In both agentless and agent-based auditing, the following steps must be completed:
- Generate Logon.exe from the software, while adding or modifying the domain, and create a Group Policy on the server to assign it. It will collect logon and logoff events and passes them to Logon/Logoff Audit Module.
- Install Logon/Logoff Audit Module on any of the domain controllers of the domain, which will process logon/logoff events and send it to the software for display.
Both modules should run continuously at the server for collecting logon/logoff events. The following items will not be generated if the above steps are not performed.
- Successful User Logon/Logoff and Domain Controller Logon/Logoff Reports
- Custom Reports, LiveFeed, alerts, and scheduled reports for above reports
## 2. Issue
Error While Generating Logon/Logoff Reports
If you have neither installed Logon/Logoff Audit Module nor generated logon.exe nor linked it with the server, the following error appears onscreen while generating Successful User Logon/Logoff or Domain Controller Logon/Logoff .
You will need to generate logon.exe, link it with a Group Policy, and install Logon/Logoff Audit Module to enable the auditing of logon/logoff events to fix this issue.
## 3. Manage Logon/Logoff Audit Module
The steps to install, manage, and uninstall the logon/logoff Audit Module are listed here.
### 3.2 Install Logon/Logoff Audit Module
To audit logon/logoff events, you will need to install the Lepide Data Security Platform Logon/Logoff Audit Module on any of the domain controllers of the domain to collect logon/logoff events. The installer file for this module will come with setup file, which you can download from https://www.lepide.com/start-free-trial.html . After downloading this installer file, execute the following steps to install the Logon/Logoff Audit Module.
- Double-click the downloaded installer file to start the installation.
- Click Next to proceed to the next step of the license agreement.
- It is recommended to read the license agreement carefully before installing the software.
- If you agree to the license agreement and want to continue with the installation, check I accept the agreement and click Next .
- The next step lets you customize the location of the shortcuts folder in the Start Menu.
- Click Browse and select a different location to modify the location of the shortcuts folder in the Start Menu.
- Click Next to use the default or customized shortcuts folder.
- Check the boxes titled Create a desktop icon and/or Create a Quick Launch icon , if you want.
- Click Next to proceed further. The software is now ready to be installed.
- Click Install to begin the installation procedure.
- Once installed, the following page comes in the wizard. It asks for the login credentials of a user having administrative privileges.
Asking for Login Credentials of an Administrator to Create the Service
- Enter the login credentials of a local administrator, domain administrator or a Managed Service Account object on this page. Leave the password text box blank when you select to enter the name of a Managed Service Account object.
- Click Next after entering the login credentials of an administrator. The next page displays the message of successful installation of the module.
NOTE: You should use any of the following accounts or objects:
- A local system administrator
- A member of Domain Admins Group
- Manage Service Account object
- Click Finish to complete the process.
### 3.2 Stop Logon/Logoff Module
You may have to stop the app server either to stop receiving logon/logoff events or to uninstall the Module. Perform the following steps.
- Go to Start Menu → Administrative Tools → Services to access the services.
- Locate Lepide Logon Logoff Service . Right-click on it to access the context menu.
- Click Stop to stop the service.
### 3.3 Uninstall Logon/Logoff Audit Module
Execute the following steps.
There are two ways to start the uninstallation.
- Go to Start → All Programs → Lepide Data Security Platform Logon/Logoff Audit Module , click Uninstall Lepide Data Security Platform Logon/Logoff Audit Module .
- Go to Start → Control Panel → Add/Remove Programs or Programs . Select Lepide Data Security Platform Logon/Logoff Audit Module and click Remove .
Following any of the above methods displays a warning message.
- Click Yes to uninstall the module. After completing the uninstallation, the message box appears.
- Click OK to complete the process.
## 4. Generate Logon.exe file
Perform the following steps on software to generate logon.exe file.
- While adding a domain with Advanced Configuration, you arrive at the following step.
- In domain properties, go to Object Class and Other Settings to access the following settings.
Advanced Domain Configuration
Modifying Object Class and other Settings
- Check Audit Successful User Logon/Logoff option.
- Click icon to access the following dialog box.
Dialog box to create logon/logoff script
- Enter the IP Address of the domain controller, where Logon/Logoff Audit Module has been installed.
- Click the icon to select the location on the server to the save this executable file.
Browse for Folder
It is recommended to save the executable file in the shared folder on the server, of which logon/logoff events you want to monitor.
- Select the folder.
- Click OK to go back to the previous dialog box, which now shows the selected folder.
- Click OK to generate and save the executable file to the specified location. The following message appears on the screen to confirm the same.
Successfully Generated Executable File
Click hyperlink titled Please follow the link to know the steps to be performed at the server. It opens an HTML file in the default Web Browser.
Document Showing Further Steps to be Performed
## 5. Create Group Policy Object at Server
Execute the steps below at the domain, of which logon/logoff monitoring you want to enable.
- Go to Start Menu → All Programs → Administrative Tools → Group Policy Management . It opens Group Policy Management .
Group Policy Management
- In the left panel, expand the nodes to reach the node of the domain controller.
- Right click on the node of the domain to access the following context menu.
Context Menu for a DC in Group Policy Management
- Select the option Create a GPO in this domain, and Link here... . It displays the following dialog box to create a new Group Policy Object (GPO).
- Provide a name for the new Group Policy e.g. Logon Logoff by Lepide Data Security Platform.
Providing a name for the GPO
- Click OK . It creates the new GPO and shows it in the Group Policy Management.
Showing the newly created GPO
- Right-click newly created GPO.
Right Click Menu for the new GPO
- Click Edit to access Group Policy Management Editor console.
- In the left panel, go to Logon Logoff by Lepide Data Security Platform → User Configuration → Policies → Windows Settings → Scripts (Logon/Logoff)". It displays two policies – Logon and Logoff in the Right Panel.
Showing Logon and Logoff Policies
- Here, you have to modify any of these two policies. In this test case, we are modifying the logon policy.
- Double-click Logon policy in the Right Panel to access the following dialog box.
Logon Properties
- Click Add on this tab. It displays the following box to add a script.
Dialog Box to Add a Logon Script
- Click Browse in this new box. Leave this box opened up as it is.
Dialog box to Open a Logon Script File
Open the shared folder where you have copied the Logon.exe script file. Copy it.
Copying file Logon.exe
- Paste this file logon.exe in the folder section of the Browse window.
Pasted the File Named Logon.exe
- Select the file and click Open . It opens the file and takes you back to the Add a Script box, which now displays the selected file.
File has been Selected
- Click OK . It takes you back to the Logon Properties .
Required Logon Properties
- Click Apply and OK to apply the changes.
- Steps for Windows Server 2016 and Windows Server 2012 R2:
The following steps are required to remove the delay in running logon.exe:
- In the same Group Policy Management Editor, go to Computer Configuration → Policies → Administrative Templates → System . Select Group Policy node under System . It shows all the sub-policies in the right panel:
List of Policies in Group Policy Category under System
- Double-click Configure Logon Script Delay to access its properties.
Configure Logon Script Delay Policy
- Enter the value as 1 to run the logon scripts after one minute of the logon.
- Click Apply and OK .
- It is required to perform the following steps to remove this delay in running logon.exe.
- In the same Group Policy Management Editor, go to Computer Configuration → Policies → Administrative Templates → System . Select Scripts node under System . It shows all the sub-policies in the right panel.
List of Policies in the Scripts Category
- Double-click Maximum wait time for Group Policy Scripts to access its properties.
NOTE : In Windows Server 2012, this policy is available as Specify Maximum wait time for Group Policy Scripts .
Maximum Wait Time for Group Policy Scripts Policy
- Click Enabled .
- Enter the value for seconds. The idle value is 1 second.
- Close Group Policy Management Editor console.
- Come back to Group Policy Management console.
- Select the newly created/modified policy in the Left Panel. It shows its details in the Right Panel.
Showing the Properties of the Newly Created Policy
- In its Right Panel, the Security Filtering section lets you select the objects such as users, groups, and computers on which this policy will be applied.
- Click Add to display the box to add the objects upon which this policy will be applicable.
Select the Objects to be Affected by this Policy
- Type Everyone in the text box and click Check Names . It selects all objects.
- Click OK to confirm the change. It takes you back to the Group Policy Management window, which now displays the newly added object.
Showing 'Everyone' in Security Filtering
- Close the Group Policy Management console.
- Go to Run or Command Prompt and type the command gpupdate .
- Press Enter to run the gpupdate command to update the group policies.
Updated the Group Policies Successfully
- You will need to logoff the current user and then logon again in the Windows Server to run the logon.exe file.
You can follow the above steps to enable both the collection of logon/logoff events and to generate relevant reports, alerts, and LiveFeed updates.
## More in Using the Platform
- Web Console User Guide
- Lepide AI User Guide
- e Discovery User Guide
- Using Lepide Reports
- Upgrading and Reinstalling the Lepide Data Security Platform
- How to Configure Threat Detection Workflows
- How to Report on Stale Data
- How to Secure Copilot using Lepide

---

PAGE: Enable Successful User Logon
FILE: kb-enable-successful-user-logon.html

# Enable Successful User Logon
The following article explains how to enable successful user logon/logoff through event viewer security logs.
When the Successful Logon/Logoff Report from Security Event viewer logs is run, if the service account has local admin rights instead of domain admin rights, please follow the steps below:
- Step 1: Create a folder called AuditLgnLgf in the root installation
- (Optional) To skip Netlogon events, create an ExcludeNetLgnEvents folder under the AuditLgnLgf folder in the installation folder
- Step 2: Un-install and re-install the AD Auditing Agent by clicking on Upgrade agent
- Step 3: Un-check the option Audit Successful User Logon/Logoff
- Step 4: Re-start the Lepide service by right-clicking on Component Management
- If the AD auditing is without agent, please perform the steps 1, 3 and 4 above
- After some time, it will start populating the successful User Logon/Logoff
- You can verify this by checking the security logs of DCs under Event ID: 4624
## More in Troubleshooting Configuration Issues - Active Directory
- How to Add a New Domain Controller for Auditing

---

PAGE: Event Log Error on Server 2025
FILE: kb-event-log-error-on-server-2025.html

# Event Log Error on Server 2025
## On this page
- Overview
- Issue
- Environment
- Cause
- Symptoms
- Steps
- Notes
Unable to Access Event Log (Error 1783) on Windows Server 2025
## Overview
This article explains the issue where Lepide is unable to access event logs from Domain Controllers running on Windows Server 2025 and provides the recommended resolution.
## Issue
Connection Failed. Reason: Unable to access event log 1783. Make sure that Windows Event Log Service is running.
## Environment
- Lepide Server: Windows Server 2022
- Domain Controllers: Windows Server 2025
- Auditing Method: Without Agent
## Cause
Windows Server 2025 includes enhanced security restrictions that limit remote access to Event Logs. When using the Without Agent auditing method, Lepide depends on RPC/WMI, which may be restricted.
## Symptoms
- Error 1783 during DC connectivity
- Events visible locally but not in Lepide
- Issue specific to Server 2025 DCs
Resolution
Switch to "With Agent" auditing method.
## Steps
- Open Lepide Console
- Go to Settings
- Click Domain > Properties
- Under Domain Credentials, select "With Agent"
- Click OK
### Post-Change
Agent deployment may take up to 15 minutes. Verify status and confirm logs are collected.
## Notes
This is expected due to OS-level changes. Agent-based auditing is recommended.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: Excessive File Copy / Read Events and Disk Space Growth on File Server
FILE: kb-excessive-file-copy-read-events-and-disk-space-growth-on-file-server.html

# Excessive File Copy / Read Events and Disk Space Growth on File Server
Article ID | 1
Product | Lepide File Server Auditing
Category | False Alerts / Noise Tuning / Disk Management
Version | 26.1
Platform | Windows File Server
### 1. Issue Summary
The customer was receiving back-to-back email alerts triggered by a large volume of File Copy and File Read events on their Windows file server. Alerts were firing because more than 50 events were being generated within a short time window. Investigation revealed the bulk of these events were system-generated noise (shortcut files with .lnk, .ix, and .msg extensions) rather than genuine user activity.
### 2. Symptoms / What the Customer Observed
- Back-to-back email alerts triggered for File Copy and/or File Read operations.
- Alerts fire even when users only browse (click open) a folder without copying any files.
- File Rename alerts appearing even though users did not manually rename files (system auto-renamed shortcut files upon creation).
- Lepide database size growing unusually fast (3.15 TB observed).
- Disk space nearly full, prompting concern about needing to increase disk capacity.
- No alerts received after the support session resolved the issue.
### 3. Root Cause Analysis
### 3.1 System-Generated Noise from .lnk Files
When a user opens a folder on a Windows file server, the operating system automatically reads and generates shortcut (.lnk) files for every file inside that folder. Each such action triggers a File Read event for all files in the folder in Lepide. This is normal Windows behaviour but creates a large volume of events that are not reflective of actual user activity.
Note: When the Customer opened the IT folder and then navigated back, the system generated 413 File Read events — none of which were actual file operations performed by the user.
### 3.2 .lnk Extension Not Excluded in Policy
The Lepide file server monitoring policy was not configured to exclude system-generated file extensions. As a result, all events — including those for .lnk, .ix, and .msg files — were being captured and stored in the database, contributing to both excessive alerts and rapid database growth.
### 3.3 .msg and .ix Extensions Also Generating Noise
During deeper analysis, additional system-generated extensions were identified — specifically .ix and .msg — which were also contributing noise to the event log and triggering alerts.
### 4. Resolution Steps Performed
### 4.1 Exclude System-Generated File Extensions from Policy
Navigated to the file server monitoring policy in Lepide and added exclusions for the following file extensions:
- .lnk (Windows shortcut files)
- .ix (system index files)
- .msg (system message files)
These exclusions were applied across all monitored file servers.
### 4.2 Validate That Alert Threshold Is No Longer Being Breached
After applying the exclusions, a report was generated to verify the number of events. The event count dropped well below the defined threshold for the alert, confirming that alerts would no longer be triggered by system noise.
### 5. Recommendations for the Customer
### 5.1 Monitor Disk Space Growth
Continue monitoring how fast the Lepide database disk is filling up. If the rate of growth is still high after exclusions, there may be additional unfiltered extensions or activity that needs further tuning.
## More in Troubleshooting Configuration
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module
- File Server Auditing – Data Flow to Lepide

---

PAGE: Exchange On-Prem Auditing Issues
FILE: kb-exchange-on-prem-auditing-issues.html

# Exchange On-Prem Auditing Issues
### Exchange On-Premises Troubleshooting – Partial Exchange Servers Not Getting Audited:
#### Issue :
Some Exchange On-Premises servers appear as excluded and are not getting audited correctly under Non-Owner Mailbox Auditing.
#### Cause:
The Exchange servers listed in the following file are considered for Non-Owner Mailbox Auditing:
LDSPInstallationPath\Domain\NonOwnerConfig\MBMapList.txt
If an Exchange server is missing from this file, it will appear as excluded in the Lepide console.
#### Resolution Steps:
#### Step 1: Stop the LDSP Service
On the Lepide server:
- Stop the LDSP Service .
Step 2: Clear the NonOwnerConfig Folder
Navigate to: LDSPInstallationPath\Domain\NonOwnerConfig
- Delete all files present inside the folder.
Step 3: Stop LDSP Service on Working Exchange Servers
On the Exchange servers that are currently working/audited:
- Stop the LDSP service.
Step 4: Clean NonOwn Folder on Affected Exchange Servers On the affected Exchange servers:
- Navigate to: Windows\LP_LA\NonOwn
- Delete the MBList folder.
- Delete the MBList file.
- Remove all additional files and folders inside the NonOwn directory.
Ensure that only the executable (.exe) files remain inside the folder.
Step 5: Start LDSP Service
Return to the Lepide server and
- Start the LDSP Service .
Step 6: Wait for Configuration Sync
- Allow approximately 5–10 minutes for the configuration to synchronize across all Exchange servers.
#### Expected Result:
All Exchange servers should automatically reconfigure and begin appearing correctly under Non-Owner Mailbox Auditing without showing as excluded.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: Exchange Online Troubleshooting Steps
FILE: kb-exchange-online-troubleshooting-steps.html

# Exchange Online Troubleshooting Steps
- While configuring the Exchange Online component, we need to run the PowerShell commands for generating the Thumbprint and Certificate , first in 32bit PowerShell (x86) and then in 64-bit PowerShell .
- We need to make sure that native M365 auditing is already enabled in the Compliance Center (Purview).
- We also need to make sure that the App has appropriate permissions and roles assigned based on the POLP document provided.
- The Customer must be running 23.1.1, then you do not need to provide any patch as the latest version has the patch already.
- Run this command in PowerShell “connect-Exchangeonline” and see if it asks for the login credentials. Login to the same and see if the PowerShell connects fine with Exchange Online. This is mandatory, as Lepide also uses PowerShell at the backend.
- TLS 1.2 should be installed.
- .NetFramework 4.7.2 required.
- Create an Email.txt file under the Exchange Online component folder in the installation directory and put a valid email address in it.
After following the steps above, if you still notice the Connection Fail error with the Exchange Online component, collect the debug folder. Steps for debug folder created:
- Under the Exchange Online Component Folder in the installation directory, create a folder naed “ExchangeOnlineErrorLogs” and then within this folder create another folder called “DebugLog” .
- Restart the LepideDSPSvc service.
- Wait for 10 to 15 min and then collect the logs to escalate the case.

---

PAGE: Exclude User from Auditing in Net App File Server.
FILE: kb-exclude-user-from-auditing-in-net-app-file-server.html

# Exclude User from Auditing in Net App File Server.
The Customer informed us that they are receiving high volume of logs from one NetApp file server and that user is being used as a service account in Lepide.
Steps to troubleshoot the issue are as below:
- Observed that the Lepide version is 26.1 and they have many file servers out of which 4 are NetApp file servers.
- The Customer want to exclude one user from one NetApp filer as that user is generating huge amount of data in the report.
- Created a text file with the name Exuser.
- Copy the name in the same format from the NetApp reports.
- Add that name in the Exuser file and save it.
- Paste that file in the following location: \\Installation folder\FSA\FSMonAgent\NetApplistner\NetApp file server.
- After doing this, restart the services of FSMON.
- We observed that there were no more records generating from that user in the NetApp file server reports.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: Excluding Folders from Inheritance in the Lepide Data Security Platform
FILE: kb-excluding-folders-from-inheritance-in-the-lepide-data-security-platform.html

# Excluding Folders from Inheritance in the Lepide Data Security Platform
## On this page
- 1. Issue
- 2. Resolution
- 3. Expected Outcome
## 1. Issue
Certain folders need to be excluded from permission-based reports in Lepide Data Security Platform. These folders should not be included in inheritance-based auditing and reporting.
## 2. Resolution
To exclude a folder from inheritance and ensure it is not included in reports, follow the steps below:
### Step 1: Disable Inheritance on the Target Folder
- Navigate to the shared folder that you want to exclude.
- Right-click on the folder and select Properties .
- Go to the Security tab.
- Click on Advanced .
- Click on Disable inheritance .
- Choose the appropriate option (convert or remove inherited permissions as required).
### Step 2: Verify in Lepide Data Security Platform
- Open the Lepide Data Security Platform .
- Navigate to Permission and Privileges .
- Go to Current Permission Analysis .
- Select Permissions by Object .
## 3. Expected Outcome
- The folder with disabled inheritance will be highlighted in red .
- This indicates that inheritance is disabled for that folder.
- Reports will now be generated only for folders with inheritance enabled , effectively excluding the selected folder from auditing reports.
## More in Troubleshooting When Using the Platform
- Troubleshooting Folders

---

PAGE: Execution Timeout Error in Current Permission Scan and Permission by Object
FILE: kb-execution-timeout-error-in-current-permission-scan-and-permission-by-object.html

# Execution Timeout Error in Current Permission Scan and Permission by Object
### Issue
Customers may encounter the following error while accessing or running Current Permission Analysis or Permission by Object :
Error: Execution Timeout Expired. The timeout period elapsed prior to completion of the operation or the server is not responding.
This issue can occur when the Current Permission Scan database has become very large, especially in environments with large file server clusters.
### Cause
The existing Current Permission Scan databases may become very large over time. This can result in queries taking longer than the configured execution timeout, causing Current Permission Analysis and Permission by Object operations to fail with an execution timeout error.
### Resolution
To resolve the issue, create new Primary and Secondary databases from the Current Permission Scan settings and then run the scan again.
### Steps
- Open the Lepide Data Security Platform Main Console .
- Navigate to Current Permission Scan Settings .
- Open the database configuration/settings for the Current Permission Scan.
- Create a new Primary Database .
- Create a new Secondary Database .
- Save/apply the database configuration.
- Re-run the Current Permission Scan .
- Current Permission Analysis
### Expected Result
After the new Primary and Secondary databases are created and the scan is completed, the Execution Timeout Expired error should be resolved, and Current Permission Analysis should work as expected.
Note: For large file server environments, creating new Current Permission Scan databases can help avoid performance issues associated with very large or older databases.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: Exporting Full Permissions Report for CPA
FILE: kb-exporting-full-permissions-report-for-cpa.html

# Exporting Full Permissions Report for CPA
## How to Export Permissions Across Full Folder Hierarchy in Lepide
### Summary
When exporting permissions directly from the report view, only a partial data set may be returned. To export permissions for all folders under a selected hierarchy in a single report, use the Schedule Report option on the Permission by Object report.
### Applies To
- Lepide Data Security Platform – 26.1
- Report: Permission by Object
### Issue Description
When a user attempts to save or export data directly from the Permission by Object report view, the export does not capture permissions for the complete folder hierarchy. Only top-level or partial permission data is included in the output.
### Resolution
To export the full folder hierarchy permissions in a single report, use the Schedule Report option as described in the steps below.
### Step-by-Step Instructions
- Open the Permission by Object Report – Navigate to “Permission and Privileges” and then to “Current Permission Analysis”.
- Right-click on the Report – Right-click on the “Permission by Object” report.
- Click “Schedule Report” – Select the Schedule Report option from the context menu.
- Configure the Report Settings – Follow the on-screen instructions to set the scope, frequency, and output format for the report.
- Provide Your Email Address – Enter a valid email address where the completed report should be delivered.
- Generate the Report – Complete the wizard and submit. The report covering all folders under the selected hierarchy will be generated and emailed to you.
### Expected Outcome
Upon completion, you will receive an email containing a full permissions export for all folders within the selected hierarchy. This report includes data that is not available when saving or exporting directly from the view.
Note : Do not use the Save or Export option from the report view for full hierarchy exports, as this will only capture a partial data set.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: File Server Advanced Guide
FILE: kb-file-server-advanced-guide.html

# File Server Advanced Guide
## On this page
- Contents
- 1. Introduction
- 2. Requirements and Prerequisites
- 3. Required User Rights
- 4. Install the Lepide Data Security Platform
- 5. Configure Service Credentials
- 6. Add Windows File Server with Advanced Configuration
- 7. Add NetApp Filer with Advanced Configuration
- 8. Adding Multiple File Servers
- 9. Audit Rule Management
- 10. Create Audit Policy
- 11. Add User Group
## Contents
## 1. Introduction
This guide helps you to install, configure, and manage the Lepide Data Security Platform for File Server. The solution provides a comprehensive means of auditing Windows File Servers and NetApp Filers (both 7-Mode and Cluster Mode).
If you have any questions at any point in the process, you can contact our Support Team. The contact details are listed at the end of this document.
## 2. Requirements and Prerequisites
Before you start installing the Lepide Data Security Platform for File Server, make sure that your computer meets the requirements and prerequisites. Please refer to the Windows File Server Quick Start Guide or the NetApp Quick Start Guide for information on what these requirements are.
## 3. Required User Rights
To install and work with Lepide, you need to have appropriate rights to the system where it will be installed. You will also need to have appropriate rights to access Active Directory, SQL Server, Windows File System, and NetApp Filer.For more information please refer to the Prerequisites and Installation Guide.
## 4. Install the Lepide Data Security Platform
To install the Lepide Data Security Platform, please refer to the Prerequisites and Installation Guide .
## 5. Configure Service Credentials
For information on how to configure service credentials, please refer to the Prerequisites and Installation Guide .
## 6. Add Windows File Server with Advanced Configuration
### 6.1 Service Rights
A Windows File Server can be audited with minimum permissions given to the Lepide Service Account. Please refer to our Principle of Least Privilege Guide to know the rights required for the service account.
After you have installed the software and configured Lepide service to run with the service account, you can add a File Server for auditing.
Component Management Window
From the Component Management window, under the Add Component section, click on the File Server icon to add this component to the solution.
The Settings Console dialog box is displayed:
File Server Console
- Windows File Server
- NetApp 7-Mode
- NetApp Cluster Mode
- EMC Server
- Nasuni Server
- Nutanix Server
- Click the Add File Server icon, select Single then select Windows .
Option to add File Server
- The Add File Server wizard starts:
Add File Server Wizard
- Enter the name or IP Address of the server along with its Domain or Workgroup name.
- Instead of typing manually, you can click Add button to scan the domain network and select the required file server.
Add File Server from Domain
- You can select the Domain name in the drop-down menu or type its name.
- Click the Find button to list its computers in the blank area.
- Select the computer you want to audit and click OK . It takes you back to the previous wizard, which now displays the selected File Server.
- Cluster Name/IP: If you are using Windows Failover Cluster Configuration, then you will need to add all the nodes of the cluster separately in the solution as individual file servers. The reports will be visible under the Section of the active node in the solution.
- Please add the cluster IP or Name here for scanning the permissions of the shares on a cluster.
- You can use the default Admin$ location for the agent if the Service Account has admin rights on the File Server. If not, you can create any shared folder on the File Server and specify its path in the Share Path Option. The Service account should have at least Modify permission on this folder.
- Select the user with which you want to add the File Server.
- If you are logged in as a user that has the above rights, then you can select Current User .
- If the logged in user does not have the required rights, then you have to select The following user option and provide the login credentials of a user who has the required rights.
Enter File Server Details
- After entering the details, click Next .
The next step is to provide the SQL Server details:
SQL Server Details
- Type the Server Name or click Browse to select the desired SQL Server.
- Windows Authentication: In this method, you can use any domain user windows account which have at least dbcreator role on the SQL server.
- SQL Server Authentication: Select this mode if SQL Server is installed on a remote machine or the local machine. We recommend that this option is selected. Provide the username and password of an SQL User, which has sufficient rights to create a new database.
- Please select Insert Audit Data Directly to Database from File Server as YES, only if the SQL connection from the File Server to the SQL Server is open. Please select NO if the connection is not open and the insertion will happen from the Application Server then.
- Enter a database name in the database name field to create a new database. You can also select an existing database created by Lepide or another application.
- Click Next to start installing the auditing agent for Windows File Server. After the agent is installed, the following dialog box is displayed:
Auditing Agent is Installed
- Click Finish to complete the process.
A dialog box is displayed asking whether you want to apply a rule to the newly added file server:
Option to Create a Rule
Audit Rule Management is explained in Section 9 of this document. Please refer to this for information on creating a rule.
## 7. Add NetApp Filer with Advanced Configuration
You can add NetApp 7-Mode and NetApp Cluster Mode for auditing.
### 7.1 Add NetApp 7-Mode
#### 7.1.1 Prerequisites to Audit NetApp 7-Mode
Please refer to this section: Prerequisites and Requirements - NetApp for information about Prerequisites. If you chose to setup the Netapp 7 mode manually, please make sure the following conditions are met:
- You need to verify the settings on the NetApp Filer before installing the agent. Ensure that the httpd.admin.enable option is on. It is ON by default, but we still recommend you check it first before installing the agent.
- Ensure that the NetApp Filer time is synced with the time on the agent system to get precise report timings.
- In the Agent system GPO Settings, change the required settings as shown:
Highlighting Group Policies for NetApp Filer
Follow the steps below to perform these settings:
- Type gpmc.msc in Run or search in the Start Menu . Press the ENTER key to open Group Policy Management.
- Under the forest, navigate to Domains, Local Domain, Default Policy .
- Right-click on it and select Edit . The Group Policy Management Editor window opens.
- Under the default domain policy, navigate to C omputer Configuration, Policies, Windows Settings, Security Settings, Local Policies.
- Network Access: Do not allow anonymous enumeration of SAM accounts, Disabled
- Network Access: Do not allow anonymous enumeration of SAM accounts and shares, Disabled
- Network Access: Do not allow storage of passwords and credentials for network authentication, Disabled
- Network Access: Let Everyone permissions apply to anonymous users, Enabled
- Double-click Network Access: Named pipes that can be accessed anonymously and select the checkbox to define policy settings. Type NTAPVSRQ and click Apply .
- Network Access: Restrict anonymous access to Named Pipes and Shares, Disabled
#### 7.1.2 Auditing Flow of NetApp 7-Mode
Please refer to Section 3 of the NetApp Quick Start Guide
Follow the steps below to add NetApp 7-Mode for auditing.
Option to Add NetApp 7-Mode File Server
- Click the Add File Server icon, select Single then select NetApp 7-Mode .
Select File Server Type
- Either enter the name or IP Address of NetApp Filer Name manually or click Add to select a NetApp Filer from the network.
Select a NetApp Filer
- Here, you can select a domain name and click Find to list the available Filers in it.
- After the required NetApp Filer is selected, enter the login credentials of a NetApp Administrator to add it.
- Click Next to go to the next step, to provide the details of SQL Server to create a database for storing auditing logs.
SQL Server Details to add NetApp Filer
- Click the Server Name dropdown to select the desired SQL Server.
- Windows Authentication: This mode can be selected if SQL Server is installed on the same computer where the solution is installed.
- SQL Server Authentication: Select this mode if SQL Server is installed on a remote or local computer. We recommend that this option is selected. Provide the username and password of a SQL user, who has sufficient rights to create the database.
- Enter a database name in the database name field to create a new database. You can also select an existing database created earlier by Lepide or another application.
- Click Next
The NetApp Agent Information dialog box is displayed:
NetApp Agent Information
- Enter the details of the system where you wish to install the agent to collect the changes from NetApp Filer.
NOTE : You can install the agent on another system apart from NetApp Filer. However, it is important to note that the agent can only be installed on any client system or the domain controller. We recommend that you do not to install it on workgroup computers and the agent is installed only on the connected Windows Computer and not on NetApp.
- Enter the name or IP Address of the agent system.
- Provide the Username and Password of an administrator of the agent system to allow access to the software to install the agent.
NOTE : The provided user should be a member of any one group out of Administrators, Domain Admins , Enterprise Admins , and Schema Admins groups, at the agent system, to enable the auditing of NetApp Filer. If the above rights are not assigned to the user, then follow the steps below.
- Go to Administrative Tools .
- Open Active Directory Users and Computers .
- Select User Properties .
- Go to Member Of , Add Group .
- ­ Administrators
- ­ Domain Admins
- ­ Enterprise Admins
- ­ Schema Admins
- Click Apply and OK
- Asynchronous : This option is quick, but it cannot capture security details. It captures the security events but does not show details.
- Synchronous : This option captures security details, but the process slightly slows down the performance of the Filer.
NOTE: If you need the Permission Analysis of NetApp Filer, we recommend using synchronous mode to connect to NetApp Filer.
- Certain changes are required in the Local Security Policies to allow the software to audit Filers. The software provides a checkbox to make such changes automatically from its end.
- If you do not want to go for automatic changes or face an error in applying these changes automatically, then uncheck this option and make these manually. To know more, refer to Section 7.1.1 Prerequisites to Audit NetApp 7-Mode.
- Click the checkbox to make the changes automatically. The software displays the list of required changes in the next screen and reconfirms it.
List of Changes to be made for Auditing NetApp Filer
- Click Yes to make these changes and to install the agent.
If you click No , then the changes will not be made, but still, the agent will be installed. Because of no agent installation, the audit reports will not be generated in this case.
To generate the audit reports after clicking No , you have to make these changes manually. For further information, refer to Section 7.1.1 Prerequisites to Audit NetApp 7-Mode.
Installing the Agent for NetApp Filer
#### 7.1.3 Add NetApp Cluster Mode
Follow the steps below to add NetApp Cluster Mode for auditing.
- Click the Add File Server button on the toolbar and click NetApp Cluster Mode .
Option to Add File Server
The Wizard to add NetApp Cluster Mode is displayed:
Wizard to Add NetApp Cluster Mode
- Domain Name: Enter the name or IP Address of the domain, where the NetApp Cluster Mode is located, in the Domain text field.
- User Name: Enter the name of a user, who is a member of Domain Admins group or a normal domain user account with at least Change Permissions to the C$ of the SVM which is to be audited.
- Password : Enter the password of the selected user.
The Add File Server dialog box is displayed:
Audit Log Configuration Settings
- File Server Name/IP : Enter the name or IP Address of NetApp Filer.
- User Name : Enter the name of a user, who has vsadmin role.
- Audit Configuration : Select either Manual Auditing or Automatic Auditing . Please refer to the following points to understand these two options further to make your selection:
You can select the Automatic Auditing option to enable the auditing settings automatically without giving any user input. However, you should select Manual Auditing when you are doing any of the following:
- receiving errors in enabling Automatic Auditing
- wanting to allocate 2 GB to 3 GB (not less than 2 GB and not more than 3 GB) space to a volume for auditing
- wanting to allocate more than 3 GB space to a volume for auditing
Make sure that any existing manual auditing meets the following prerequisites:
- Auditing should be enabled.
- The minimum Log File Size (rotate-size) should be 1 MB.
- The format of auditing should be XML.
- The size of the selected volume should be at least 3 GB.
- The rotate limit should be set to 2000.
If manual auditing does not exist already or does not meet the above prerequisites, you need to add and enable an Audit Setting manually on the selected Storage Virtual Machine (SVM). To do this, perform the following steps:
- Execute the following commands to configure auditing manually at NetApp Cluster Mode.
- <Name_SVM> : Name of SVM
- <Name_Volume> : Name of Volume
- WARNING : The minimum size of the selected volume should be 3 GB.
- <XX> : Value in numbers. It is the size of Log File.
- <XB> : Measurement of the file size. It can be in KB, MB, GB, TB, or PB.
NOTE: The minimum Log File Size (rotate-size) must be 1MB.
- After creating the auditing setting, you can execute the following command to view the auditing setting created for an SVM.
Commands to Set Auditing and Show its Status
- Execute the following command to enable the auditing:
setting. vserver audit enable -vserver <Name_SVM> Replace <Name_SVM> with the name of SVM.
- After enabling the auditing setting, execute the following command to view the status of added auditing.
- Manual Auditing: In the Audit Configuration Section, click the Manual option to enable its options. If the manual auditing is already configured on the selected Storage Virtual Machine (SVM) and if it meets the above-listed prerequisites, you can click the Detect button to find and add it here.
NOTE: Old log files existing in the log volume generated before adding the file server in the solution will be moved to the Back Up folder in the log volume.
The following message box appears on the screen in this case:
Audit Log Message
Manual Auditing Selected
- Volume Name
- Aggregate Name
- Log Volume Size :3 GB
- Log format: XML
- Log File Size: 1 MB
NOTE : The Lepide Data Security Platform needs at least 3 GB of free space at the selected aggregate to enable the auditing automatically.
Selected Automatic Auditing for NetApp
NOTE: The following error message may appear when you try to apply the Automatic Auditing option. To solve this issue, add the aggregate in the Vserver's list by the following command: vserver modify -vserver <server_name> -aggr-list <aggregate_value> To see whether the aggregate has been added to the list, use the following command: vserver show -fields aggr-list
SQL Server Details to Add NetApp Cluster Mode
- The SQL Server Information dialog box is displayed. Here, you need to provide the details of SQL Server to create a database for storing auditing logs.
There are two authentication options under it:
- Windows Authentication : This mode can be selected if SQL Server is installed on the same computer where the solution is installed.
- SQL Server Authentication : Select this mode if SQL Server is installed on a remote or local computer. We recommend that this option is selected.
- Provide the username and password of a SQL user, who has sufficient rights to create the database.
The installation of the agent starts:
Install Agent on NetApp Cluster Mode
### Steps after Adding a File Server Component
After you have added a Windows File System or NetApp Filer component, the application asks you if you want to create a new rule for File Server.
Starting Add Rule to the File Server Wizard
- Click Yes to add a new rule.
NOTE: You need an Audit Rule to start monitoring of the newly added File Server. If you want to skip the step of creating a rule, then click No . However, the audit reports will not be generated until you create an Audit Rule and update the agent. It is necessary to Update Agent if you are creating or modifying an Audit Rule.
- After the Audit Rule has been created, or you clicked No in above step, a dialog box appears on the screen:
Message to Restart the Software
- Click OK . then close the File Server Auditor console and restart the software.
- After the restart, the software displays the File Server in the Radar Tab and a node under Component Management in the Settings Tab.
- You can click File Server node under Component Management to manage the added File Server.
File Server Management
Click the Click Here link to access the File Server Auditor console
Displaying the Added File Servers
## 8. Adding Multiple File Servers
You can now add multiple file servers to the solution in one step. Please follow the instructions below:
### 8.1 Adding Multiple Windows File Servers
After you have installed the software and configured the Lepide service to run with administrative credentials, you can add multiple File Servers for auditing in one step.
- NetApp Filer
- Click the Add File Server icon, select Multiple then select Windows .
Option to add Multiple File Servers
- The Add File Servers wizard starts:
- Add From AD: Click on Add from AD button to scan the domain network and select the required file servers.
- You can select the Domain name in the drop-down menu or type it in the box provided.
- Select the computers you want to audit and click OK . It takes you back to the previous wizard, which now displays the selected File Servers.
Add File Server from OU
- Add from OU: Click on the Add from OU button if you want to select the file servers from specific OUs.
- Select the File Servers to be added and click OK . The following dialog box is displayed:
Selected File Servers
Here you can specify the following:
- Current user or The following user
- If you select The following user , you will need to specify the User Name in the format Domain\UserName and the Password
- Check the Common Share and Logical Path box if you want to use this
- Specify the share name – for example Admin$ and the Share Logical Path which will be C:\Windows for admin$
- Click Next to continue
- It takes you back to the previous wizard, which now displays the selected File Servers.
- Add Manually: Click on the Add Manually button to add the file server manually into the solution by specifying its name and domain name.
Add File Server Manually
File Servers added Manually
- Specify the options you require.
- Click Next to continue It takes you back to the previous wizard, which now displays the selected File Servers.
- Add IP Range: Click on Add IP Range button to scan the domain network and select the required file servers.
Add File Server using IP Range
- Type the Domain/Workgroup name and the IP Start and Stop Addresses .
- Click OK. The following dialog box is displayed:
File Servers added using IP Range
- Add From CSV: Click on Add from CSV button to scan the domain network and select the required file servers.
Add File Server using CSV File
- Click Browse to select the CSV file required
- Select the user with which you want to add the File Server If you are logged in as a user that has the above rights, then you can select Current User .
- If the logged in user does not have the required rights, then you have to select The following user option and provide the login credentials of a user who has the required rights
- You can use the default Admin$ location for the agent if the Service Account has admin rights on the File Server. If not, you can create any shared folder on the File Server and specify its path in the Share Path Option.
- Click Apply to All to apply these settings to all selected file servers.
Enter User Name Details
- SQL Server Authentication: Select this mode if SQL Server is installed on a remote machine or the local machine. We recommend that this option is selected.
Provide the username and password of an SQL User, which has sufficient rights to create a new database.
- Click Next to start installing the auditing agent for Windows File Servers.
The following dialog box is displayed showing the progress of agent installation.
- Click Finish once the agents are installed to complete the process.
Audit Rule Management is explained later in this document. Please refer to this for information on creating a rule.
### 8.2 Adding Multiple NetApp 7 Mode File Servers
After you have installed the software and configured Lepide service to run with administrative credentials, you can add multiple File Servers for auditing in one step.
- Click the Add File Server icon, select Multiple then select NetApp 7-Mode .
- From this screen, you can add the file servers. Click the button to select where the file server should be added from. The options are: Add from AD, Add from OU, Add Manually, Add IP Range, Add from CSV..
Enter File Server Name
- Enter the File Server Name or IP
- Click Add
- Repeat the two steps for all File Servers you want to add
- Click OK when finished adding file servers
Enter Agent Server Details
- Enter the Agent Server Details and click Next
- The status dialog box will be displayed showing the status of the installation of each agent:
Status of Agent Installation
### 8.3 Adding Multiple NetApp Cluster File Servers
- Click the Add File Server icon, select Multiple then select NetApp Cluster Mode .
Add NetApp File Server Wizard
- From this screen, you can add the file servers. Click the button to select where the file server should be added from. The options are: Add from AD, Add from OU, Add Manually, Add IP Range, Add from CSV.
NetApp Filer to be Added
- The dialog box above will be displayed listing the file servers to be added
- Click OK
Alternatively, you can check the Agent IP box and you will need to then add the Agent IP address:
Add NetApp Filer with Agent IP Selected
Add the NetApp file information as follows:
Username : This should be a domain user account with at least CHANGE permission on the C$ of the SVM.
Agent IP : This is the IP address where the auditing agent will be installed. By default, it is installed on the local application server. Select this option only if you want to install the agent on a different machine.
Management Access: Check this box if the Management Access to the Network Interface is allowed. In this mode, the solution will do the configuration on the NetApp automatically. Keep the box unchecked if you are using the Least Privilege Model.
Management Access Credentials: Add the username and password with vsadmin role on the Netapp.
Audit Configuration:
Manual : Enter the name of the Audit Log Volume which has been created manually if the Least Privilege Model is used.
Automatic : Select this option if the Full Privilege Model is being used and Management Access is enabled. Enter the Volume Name and the Aggregate Name in the boxes.
Apply to All: Click this option to apply the same settings to all the NetApp Cluster Mode filers.
## 9. Audit Rule Management
After you have added the File Server to the application, you must create an audit rule for that File Server. In the audit rule, you can base your auditing on:
- Objects such as Directories, Drives, Events, Files, Monitoring Time, and Processes that you want to audit.
- Users/ User Groups actions which you want to audit.
### 9.1 Create Audit Rule
Follow the steps below to create a new Audit Rule. If you have selected Yes in the last step of the Add File Server Wizard, the Add Rule to the File Server wizard starts automatically.
Option to Add Rule
Settings Console
Create New Rule
- Enter a rule name and select the File Server for which you want to create the rule if it is not already selected in the File Servers drop-down menu. You can select multiple file servers to apply the audit rule.
- Click Next . The audit policies dialog box is displayed:
Audit Policies
- Select the policy type from the following options:
Lepide allows you to link an Audit policy to both a User and a User Group.
- Individual User Policy: Data will be collected as per the specified users only. Data will not be collected if the changes are made by other users, who are not listed.
- Group Policy: Data will be collected as per the Group's policy no matter which User of the Group has logged in. This means that the policy associated with the user will be overridden by the group's policy.
A few possible scenarios are listed below:
- Four users have been added. Each of them belongs to the same group and they have the same or different audit policy. In this example, if you select Individual User Policy , the audit data will be collected as per each user's policy.
- Four users have been added. Each of them belongs to different groups, and they have the same or different audit policy. In this example, if you select Individual User Policy , the audit data will be collected as per each user's policy.
- Four users have been added. Each of them belongs to same group, and they have the same or different audit policy. In this example, if you select Group Policy , the audit data will be collected as per that group's policy.
- Four users have been added. Each of them belongs to different groups, and they have same or different audit policy. In this example if you select Group Policy , the audit data will be collected as per the policy applied on the group of each user. Selecting Individual User policy and Group Policy will not generate a report here as we have not yet created any User Group in the application. These policies can be selected only if you have pre-defined groups in the application.
- Audit All: Audit all File and Folder accesses to the File Server
- Audit Shares Only: Audit only shared files and folders.
- Audit all but Shares: Audit all File and Folder accesses except shared files and folders.
- Create New Policy: Create new policy where you can define what Objects you want to audit.
NOTE: In this example, we are creating an audit rule with predefined policy. To create an auditing rule with a user- configured policy refer to the Create Audit Policy section in this Guide.
For this example, we will select the Audit All policy:
Select Policy Type
Add Users to Audit
- All users: The selected rule will be applicable to all users.
- Include Selected Users: The rule will be applicable to the selected users only. Other users will be excluded from the rule.
- Exclude Selected Users: The rule will not be applicable to the selected users, but it will be applied to all other users.
Selecting Include Selected Users or Exclude Selected Users enables the next section. Follow the steps below to add the selected users.
- Click the Add User button.
Add Users to Rule
- If no user is listed here, then it means that no user group has been created in the Solution. Refer to the Add User Group section in this Guide to follow the steps to create a user group.
- You can also click the Add User button here to create a new user group and add the user to it.
- After adding and listing the users you can check the boxes of the users to include them and uncheck others to exclude them.
- Click OK to go back to the previous wizard which now shows the list of selected users.
- Click the Add Group button to add the group.
Select User Group from the List
If no group is listed here, then it means that you have not added a group. Refer to Section 11 Add User Group to know more. You can also click Add new user group list button to add a new group.
- Select the group and click OK . It takes you to the Add Rule wizard, which now shows the list of users added from the selected group.
Added Users
- You can select any user here and click the Remove button to remove a user from the list.
The rule is applied to all users in this test case.
The Summary box is displayed:
Summary
- Click Finish to complete the process. The newly added audit rule is displayed in the list.
- Click Update Agent on all File Servers to apply new Settings notification and follow the on-screen instructions to update the agent.
NOTE: It is necessary to update the agent each time you change the applied Audit Rule. If this is not done, the auditing will not be updated, and the reports will not include the new modifications when generated.
After you have created the auditing rules, go to the Audit Reports tab in the main panel to view the reports.
### 9.1.1 Common Issues with Reports
If you cannot view the reports after doing the configuration, try the following:
- Navigate the root node of the File Server Console, which displays the list of all added File Servers. Here, you must check if the agent on File Server is properly installed and working. For the selected File Server, Agent Status should be Installed and Auditing Status should be started.
- If the agent status is not installed, then install the agent and start the auditing. If the auditing status is stopped, but agent status is installed, then you should start the auditing.
- If the agent is properly installed, check whether the Rule and Policy have been properly applied. Check the Rule Name (box should be filled), Rule Status (it should be enabled) and Assigned Policies (policy name should be displayed) under File Server in the left pane.
- Type services.msc in RUN and press Enter to access the Windows Services, on the system where the software is installed.
- Double click Lepide FSA Service, go to Logon tab and select This Account .
- Browse the username by which you have logged into the system.
- Provide the password in the given field.
- In case the username is already selected re-enter the password in the given field.
- Click Apply and OK .
- Again right-click on Lepide FSA Service and select Restart in the pop-up menu.
### 9.2 Change the Priority of Audit Rule
Follow the steps below to change the priority of Audit Rule:
- Navigate to File Servers section from the left panel and go to Rules Management .
Rules Management
- In Rules Management, click the icon. It displays the following dialog box.
Set Priority
- Select an audit rule and click icon to decrease its priority.
- Select an audit rule and click icon to increase its priority.
- Click OK .
## 10. Create Audit Policy
By creating a new audit policy, you can ensure that you audit only the objects you require such as specified Files, Folders, Directories, Events, and Processes.
There are three default policies:
- Audit All: Select this policy to audit all objects on the File Server.
- Audit Shares Only: Select this policy to audit the shared folders only.
- Audit All but Shares: Select this policy to audit all except shared folders.
For customized auditing, you need to create an audit policy with the desired object monitoring list. While creating a policy, an administrator can set the priority of policy rules to streamline the audit report further.
The following steps explain how to create new audit policy. Once this is done, you can associate it with an audit rule to audit only selected objects.
- Navigate to the Audit Policies in the left pane.
Audit Policies section
- At the top of the Policy Name section click the icon to add a new Policy
Add New Policy Wizard
- Enter the Policy Name and description.
- Directory
- File Mask
- Process
- Event
- Monitoring Time
- Select Directory and click Add to open the following dialog box:
Add Directory
- If you wish to add all directories, check the All Directories box. Uncheck this option to add a customized list of directories.
- Manually: Select this option to add a directory manually with its name. It displays the following dialog box.
Add Directory Manually
Enter the name of the directory and click OK . It takes you back to Add Directory dialog box, which now displays the name of the added directory.
- Scan: Select this option to scan the File Server and select the directories from the list.
Scan and Add Directory
After you have selected the directories, click OK . It takes you back to Add Directory wizard.
- Default: You can select this option to add the selected default directories on the File Server. It displays the following dialog box.
Add the Default User Directories
Select the desired default directories and click OK. It takes you back to Add Directory wizard.
- You can add the directories using any of the above methods. The added directories are listed in the dialog box.
Displaying the Added Directories
- To delete a directory, you can select it and click the Remove button.
- Click OK after you have added the required directories. It takes you back to the Add New Policy wizard, where all added directories are listed in the section as a separate category named Directories .
List of Added Directories
- You can expand or collapse the Directories categories.
- You can click the Include radio button to include the list of added directories in the auditing, which means that only the listed directories will be audited.
- Click the Exclude radio button to exclude the list of added directories from auditing.
After adding the directories, if you click Add button again for adding further directories, then the Modify Directory dialog box appears on the screen. Follow the same steps as listed above to add or remove the directories.
- Select File Mask in the Objects drop-down menu and click OK . It displays the Add File Mask dialog box:
Add Files to Policy
If you have checked the All Files option, then all files on the File Server will be added. Uncheck this option to add a customized list of files.
- The process to add File Mask is same as when adding directories except for the Default option.
Click the Add button to access the following options:
Add File Mask Manually
- Manually: Click this option to add a file mask manually by providing its name. Provide the name or extension of the file and click OK . It adds the file mask and takes you back to Add File Mask dialog box.
- Scan: Select this option to scan the File Server and add the selected files.
Scan and Add
- Select the files in the left panel and click the icon to add the file mask.
- In the Right Panel, you can uncheck the files which you do not want to add.
- To remove a file from the added list, select it and click the icon to remove it.
- After you have selected the file masks, click OK . It takes you back to Add File Mask dialog box, which displays the list of all added File Masks.
Add File Masks
- Click OK after you have added the required file masks. It takes you back to Add New Policy wizard, where all added File Masks are listed in the section as a separate category named File Masks .
Enter Policy Name
You can expand or collapse File Masks categories.
- You can click Include radio button to include the list of added file masks in the auditing, which means that only the listed file masks will be audited.
- Click Exclude radio button to exclude the list of added file masks from auditing.
After adding the file masks, if you click Add button again for adding further file masks then Modify File Mask dialog box appears onscreen. Follow the same steps as listed above to add or remove the file masks.
- Select Process in the drop-down menu of Objects and click OK . It displays the Add Process dialog box:
Add Processes
If you have checked the All Processes option, then all processes running on the File Server will be added. Uncheck this option to add a customized list of processes.
- Manually : Click this option to add a process manually by providing its name:é
Add Process Manually
Provide the name of the process and click OK . It adds the process and takes you back to Add Process dialog box.
- Default : Select this option to choose the processes from a predefined list.
Check the boxes of those processes, which want to add. Click OK after you have made your selection. It takes you back to Add Process dialog box that now shows the list of added processes.
Add Process to Policy
- To delete a process, you can select it and click the Remove button.
- Click OK after you have added the required processes. It takes you back to Add New Policy wizard, where all added Processes are listed in the section as a separate category named Processes .
List of added processes
- You can expand or collapse the Processes categories.
- You can click the Include radio button to include the list of added processes in the auditing, which means that only the listed processes will be audited.
- Click the Exclude radio button to exclude the list of added processes from auditing.
- Click the Modify button to modify a process. Follow the same steps as listed above to Modify the processes.
- Click the Remove button to remove a process
Add Event : Follow the steps below to add events.
- Click the Add button to access the following dialog box, which has two tabs, File Events and Folder Events:
Add File Event
Add Folder Event
- In both tabs, you can check the boxes of the events to be added.
- You can uncheck the events, which you do not want to add.
- Click OK after you have selected the required events. It takes you back to Add New Policy wizard, where all added events are listed in the section as a separate category named Events .
List of Added Events
- You can expand or collapse Events categories.
- You can click Include radio button to include the list of added events in the auditing, which means that only the listed events will be audited.
- Click Exclude radio button to exclude the list of added events from auditing.
After adding the events, if you click Add button again for events, then Modify Event dialog box appears onscreen. Follow the same steps as listed above to add or remove the events.
- Select Monitoring Time in the Objects drop-down menu and click Add button to access the following dialog box:
Add Monitoring Time
- Always : Select this option to audit always.
- Daily : Select this option to audit daily. You need to provide the start and end time for the auditing.
Add Daily Monitoring Time
- Weekly : Select this option to audit on a weekly basis.
Add Weekly Monitoring Time
- Define the start and date time. Select the days on which the auditing will be performed.
- Monthly : Select this option to audit monthly.
Add Monthly Monitoring Time
Define the start and end time for auditing. Select the months and define the day on which the auditing will be performed.
Add One-Time Monitoring
- One Time Only: Select this option to run the auditing only once at the selected date and time.
- Select the required option and provide the necessary input for it as explained above.
- Click OK to add the selected monitoring time. It takes you back to Add New Policy wizard, which now shows the added monitoring time.
- After you have added the required objects of the different categories such as directories, file masks, processes, and events, you can now select whether or not to include the entire category in the auditing.
Added Objects in Different Categories
- The defined monitoring time specifies when the auditing will be done.
- You can select a category and click Remove button to remove it from the auditing list.
- Click OK to create the new audit policy.
- If the notification appears, then you must update the agent as well.
NOTE: You can follow the above similar steps to modify an existing user-created audit policy. The software also allows you deleting an audit policy.
## 11. Add User Group
You can create Users Groups of the selected users in an organization to apply similar policies over the groups. With the User Groups Section, you can create a group of individual users. The users of the user group are assigned a common policy and the users added to the User Group List are by default added to the User List.
Click User Group option on the Left Panel to add, modify, or delete the user group. Follow the steps below to add a new user group.
- Click the icon, Add New User Group dialog appears.
- Enter the name and description of the new user group.
Add User
- Click Add button and select any of the following options to add the users.
Options to add the user accounts
- Users : You can select this option to add the users of Active Directory.
Add users from Active Directory
Follow the steps below to add the users:
- Select the domain from the drop-down menu or type a domain name manually.
- Click Find to list all available users. You can tap and hold CTRL button to select multiple users.
- Click OK to add the users.
It takes you back to Add User wizard, which now shows the list of added users.
- Groups : You can select this option to add the users from a group.
Select the Groups
Follow the steps below to select the group. All users in the selected group will be added.
- Click Find to list all available groups.
- You can tap and hold CTRL key to select the multiple groups.
- Click OK to add the groups.
It takes you back to the Add User wizard, which now shows the list of users added from the selected group.
- Containers/OUs: You can select this option to add the users from a container or organizational unit.
Add Users from the Container or Organizational Unit
Follow the steps below to select the container of which all users will be added.
- Click Find to list all available containers or Organizational Units.
- Check the boxes of containers or organizational units, from which you want to add the users.
It takes you back to Add User wizard, which now shows the list of users added from the selected container.
- Manually : Select this option to add the user manually by providing its username and name of its domain or computer.
Add User Manually
Follow the steps below to add a user manually.
- Enter the username.
- Enter the name of the domain or computer.
- Select whether it is a local user or a domain user.
- Click OK to add the user. It takes you back to Add User wizard that shows the added user.
- Local User : Select this option to add the local users.
Add Local User
Follow the steps below to add the local user.
- Click Find to list all available computers and their local users.
- Check the boxes of the users, which you want to add.
- Click OK . It takes you back to Add User wizard, which now shows the list of added users.
List of Added Users
- To remove the user(s), you can select the user(s) and click Remove button.
- You can use the drop-down menu of Apply Policy to select the audit policy applicable for the added users. It lists three default audit policies (Audit all, audit shares only, and audit all but shares) and all customized audit policies created in the software.
- Click OK . It creates the user group for the selected policy.
- The notification appears on screen to update the agent. You have to update the agent to make the modifications in the auditing of the File server.
NOTE: Perform the same steps, mentioned above, to modify an existing user group. The software also allows you deleting a user group.
## More in Using the Platform
- Web Console User Guide
- Lepide AI User Guide
- e Discovery User Guide
- Using Lepide Reports
- Upgrading and Reinstalling the Lepide Data Security Platform
- How to Configure Threat Detection Workflows
- How to Report on Stale Data
- How to Secure Copilot using Lepide

---

PAGE: File Server Auditing
FILE: kb-file-server-auditing-data-flow-to-lepide.html

# File Server Auditing – Data Flow to Lepide
The image above explains how File Server Auditing data flows to Lepide and where data is queued or logged during failure scenarios. Lepide supports two deployment modes for File Server Auditing:
### Option 1: File Server Mode
#### Normal Data Flow
- User activity occurs on the File Server.
- Lepide Agent installed on the File Server captures file access events.
- The agent directly sends audit data to the SQL Database.
Flow:
File Server → Lepide Agent (on File Server) → SQL Database
#### Failure Scenario: SQL Server Unreachable
- If the SQL Server is down or unreachable, the Lepide Agent cannot insert records into the database.
- Audit data is queued locally on the File Server until SQL connectivity is restored.
Data Queue Location:
<Agent-Directory>\LFSAgent\LepideDBFailedRecord
#### Logs to Check (File Server Mode)
Debug logs are available only on the agent server:
- Agent errors:
C:\Windows\LFSAgent\FSAagentLog.txt
- SQL insertion errors:
C:\Windows\LFSAgent\FsaErrLog.txt
### Option 2: Lepide Console Mode
- Lepide Agent on the File Server captures events.
- Events are forwarded to the Lepide Server (Console).
- Lepide Server inserts the data into the SQL Database.
File Server → Lepide Agent → Lepide Server → SQL Database
#### Failure Scenario 1: Lepide Server Unreachable
- If the Lepide Server service is down or unreachable:
- Audit data is queued locally on the File Server.
C:\Windows\LFSAgent\Logs
#### Failure Scenario 2: SQL Server Unreachable
- If the Lepide Server is reachable but the SQL Server is down:
- Data is queued on the Lepide Server until SQL connectivity is restored.
<Lepide-Directory>\FSA\LepideFSASettings
#### Logs to Check (Lepide Console Mode)
- Agent errors (on File Server):
- SQL insertion errors (on Lepide Server):
C:\Program Files (x86)\Lepide Data Security Platform\FsaErrLog.txt
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: File Server Logs Not Processing Due to Incorrect File Server Name in Configuration
FILE: kb-file-server-logs-not-processing-due-to-incorrect-file-server-name-in-configuration.html

# File Server Logs Not Processing Due to Incorrect File Server Name in Configuration
## On this page
- 1. Issue Summary
- 2. Observations
- 3. Root Cause
- 4. Resolution — Reconfigure File Server with Correct Server Name
- 5. Post-Fix Behaviour — Backlog Processing
- 6. Prevention & Best Practices
- 7. Status
Product | Lepide Auditor
Category | File Server Auditing / Configuration
Affected Area | File Server Agent / Log Processing / SQL Ingestion
Severity | High — No file server audit data appearing in reports
Status | Resolved
Version | 26.1
## 1. Issue Summary
File server audit logs are not being processed into the SQL database and are not appearing in Lepide reports, even though the agent is deployed and running on the file server. No error messages or failed record codes are visible in the Lepide console, making the issue difficult to diagnose at first glance.
## 2. Observations
- File server reports in Lepide show no data after a certain time.
- Agent appears to be running correctly on the file server
- Logs are accumulating/queuing in the agent but not being forwarded to SQL
- Issue started after initial configuration or after a reconfiguration of the file server component
## 3. Root Cause
The file server was configured in Lepide using an incorrect, custom, or mismatched server name. The name entered during the file server setup in Lepide did not match the actual server hostname or the name being used to access the server on the network. The name entered was a DC name. A DC was converted to File server and customer entered the domain name in place of the File server name. The agent got successfully deployed because of that on the DC. In this case agent will deploy on all the DCs.
This issue can occur when: a friendly/custom label is used instead of the actual server hostname, when the server has multiple names (e.g., FQDN vs NetBIOS vs alias), or when the configuration was set up using a different name than the one the server actually identifies with on the network.
In this case, the file server was the Domain Controller itself. The DC had multiple names it could be referenced by, and the name used during Lepide setup did not match the name the server was actively using — causing the log processing pipeline to break silently.
## 4. Resolution — Reconfigure File Server with Correct Server Name
The fix is to reconfigure the file server component in Lepide using the correct server name that matches the actual hostname of the server as it is identified on the network.
#### Step 1 – Identify the Correct Server Name
On the file server, open Command Prompt and run the following to get the exact hostname:
hostname
Alternatively, check the server name from: System Properties > Computer Name, or from Active Directory Users and Computers.
#### Step 2 – Open File Server Configuration in Lepide
In the Lepide console, navigate to the file server component that is not working:
- Uninstall the agent and click “Stop Auditing”
- Right-click or click Edit/Properties to open the configuration
#### Step 3 – Update the Server Name
In the file server configuration screen, update the server name field to match the exact hostname identified in Step 1. Ensure there are no typos, extra spaces, or incorrect domain suffixes.
#### Step 4 – Re-enter Service Account Credentials
After updating the server name, re-enter the Lepide service account credentials to ensure the connection is authenticated correctly with the updated configuration.
#### Step 5 – Save and Verify
- Click OK or Save to apply the changes. Monitor the Lepide console to confirm:
- Logs begin processing — you will see the data insertion counter start moving • Data begins appearing in file server reports
## 5. Post-Fix Behaviour — Backlog Processing
If logs were accumulating in the agent queue for a period of time before the fix was applied, Lepide will process the entire backlog after the configuration is corrected. This is expected behaviour.
If there is a large backlog of accumulated logs (e.g., 50,000+ records), you may observe increased CPU and memory consumption on the Lepide server and/or SQL server for 1–2 days while the backlog is processed. This is normal and will return to baseline once the queue is cleared.
All backlogged logs will be processed and will appear in historical reports with their original timestamps — no audit data is permanently lost.
## 6. Prevention & Best Practices
- Always use the exact server hostname (output of the 'hostname' command) when configuring file servers in Lepide — do not use custom labels, aliases, or friendly names in the server name field.
- If the server has multiple names (FQDN, NetBIOS, alias), confirm which name Lepide should use by checking network connectivity and testing with the correct hostname before saving the configuration.
- After any new file server configuration or reconfiguration, generate a test report within 15–30 minutes to confirm data is flowing correctly.
- If a Domain Controller is being used as a file server, document the exact hostname being used in Lepide to avoid confusion during future reconfigurations.
## 7. Status
Resolved — Reconfiguring the file server with the correct server name restored log processing and data flow to reports immediately.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: File Server MDF File Size Increasing Continuously in Lepide Data Security Platform
FILE: kb-file-server-mdf-file-size-increasing-continuously-in-lepide-data-security-platform.html

# File Server MDF File Size Increasing Continuously in Lepide Data Security Platform
Issue Description
The File Server MDF database file size is increasing continuously on a daily basis.
Cause
The increase in MDF size can occur due to a high volume of audit events being generated from the File Server. Certain temporary, system-generated, or frequently modified files may generate unnecessary audit events, which increases the amount of data stored in the database.
Resolution
Create an audit policy to exclude unnecessary file types from monitoring.
Steps to Configure Exclusions:
- Open Lepide Data Security Platform .
- Navigate to: File Server Settings → Audit Policies
- Create a new audit policy.
- Add the following file masks to exclude:
*.ink ~$* *.tmp *.ini *.db *.dat
- Click OK to save the policy.
- Navigate to: File Server → Rule Management
- Select the newly created policy.
- Click OK to apply the rule.
- Finally, update the agents to push the newly created audit policy changes to the File Servers.
Expected Result
After applying the exclusion policy and updating the agents, unnecessary file events will no longer be captured, which will reduce the number of audit events being stored and help control further MDF file growth.
Additional Notes
The existing MDF size may not reduce immediately because previously collected audit data is already stored in the database. The expected change is a reduction in the rate of future database growth.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: File Server Reports are Showing Blank
FILE: kb-file-server-reports-are-showing-blank.html

# File Server Reports are Showing Blank
Issue
- File Server reports are generated but contain no data.
- No file activity is displayed in the reports despite auditing being enabled.
- The File Server agent is installed, but no events are reflected in the reports.
Cause
A corrupted or empty EventInfo file on the File Server agent can prevent the agent from processing events correctly, resulting in blank File Server reports.
Resolution
- Uninstall the existing File Server agent.
- Install the latest File Server agent.
- Verify whether the reports are generating data.
- If the logs are not being accumulated or processed, proceed to check the EventInfo file.
- On the File Server, navigate to:
<File Server Name>\C$\Windows\LFSAgent
- If the file size is 0 KB , delete the EventInfo file.
- Reinstall the File Server agent.
- Restart the File Server to ensure all agent components and services initialize correctly.
- Once the File Server has restarted, allow the File Server agent to reconnect and begin accumulating and processing events.
- Generate the File Server reports again and verify that the reports are now populated with data.
Expected Result
After deleting the corrupted EventInfo file, reinstalling the File Server agent, and restarting the File Server, the agent should resume accumulating and processing events successfully, and the File Server reports should display the expected data.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: Files Skipped Due to Size Report
FILE: kb-files-skipped-due-to-size-report.html

# Files Skipped Due to Size Report
This report will list any files which have been skipped from data classification due to their size.
To run the report:
- From, the Lepide Web Console Home Page, select Lepide Identify, Reports, Files Skipped Due to Size
- Click Generate Report
- The report will run and can be sorted, filtered and exported to CSV and PDF formats
Files Skipped Due to Size Report
## More in Step 2 - Lepide Identify (Discovery & Classification)
- Pre-Requisites and Requirements - Lepide Identify
- Configuration Steps - Lepide Identify
- Configuration for Preview
- Creating a New Profile for Windows File Server - Lepide Identify
- Creating a New Profile for Other Platforms - Lepide Identify
- Data Discovery and Classification Reports
- How to Trial and Deploy our DDC

---

PAGE: How to Add a New Domain Controller for Auditing
FILE: kb-how-to-add-a-new-domain-controller-for-auditing.html

# How to Add a New Domain Controller for Auditing
## On this page
- 1. Overview
- 2. Prerequisites
- 3. Steps to Add a Domain Controller for Auditing
- 4. Expected Result
Product | Lepide AD Auditing
Category | Configuration
Version | 26.1
Platform | Lepide Data Security Platform
## 1. Overview
This article describes how to add a newly joined Domain Controller (DC) to your auditing configuration. Once a new DC is added to the domain, it must be manually registered within the audit tool to begin collecting audit data from it.
## 2. Prerequisites
The Domain Controller has already been joined to the domain.
## 3. Steps to Add a Domain Controller for Auditing
### Step 1 – Open Domain Properties
- Click on the Settings (gear) icon in the left navigation pane.
- Expand the Component Management section and select your Domain Name (e.g., lst43.com).
- In the right-side panel, click Properties. Alternatively, right-click the domain name and select Properties from the context menu.
Right Click the Domain Name
### Step 2 – Navigate to Advanced Domain Configuration
- In the Properties window, click on Advanced Domain Configuration from the left-hand menu (second option).
### Step 3 – Refresh the Server List
- Click the Rescan Server List icon located in the bottom-right corner of the window (magnifying glass icon).
- The tool will now display all available Domain Controllers, including any newly added ones.
### Step 4 – Select the New Domain Controller
- Locate the newly added Domain Controller(s) in the list under Active Directory & Exchange Servers or Group Policy Servers.
- Check/tick the checkbox next to the new DC to enable auditing for it.
- Click OK to save the changes.
#### Step 5 – Refresh the Configuration
- After saving, right-click the domain name in the left pane and click Refresh to apply the updated configuration.
Note: After refreshing, the new Domain Controller will appear in the audit scope and events will begin to be collected from it.
## 4. Expected Result
Upon completion, the newly added Domain Controller will be included in the auditing configuration. Audit events from the new DC will begin appearing in reports and alerts.
## More in Troubleshooting Configuration Issues - Active Directory
- Enable Successful User Logon

---

PAGE: How to Clear Live Feed Alerts in the Lepide Main Console
FILE: kb-how-to-clear-live-feed-alerts-in-the-lepide-main-console.html

# How to Clear Live Feed Alerts in the Lepide Main Console
### Issue
Old or unwanted alerts are appearing in the Live Feed section of the Lepide Main Console, and the customer wants to clear them.
### Resolution
Follow the steps below to clear the Live Feed alerts:
- Stop the Lepide services on the Lepide server.
- Open the Lepide installation root directory : C:\Program Files (x86)\Lepide Data Security Platform
- Navigate to the following folder: Predefine Alerts → Email Accounts → Alert Report → Data
- Clear/delete the contents of the Data folder.
- Start the Lepide services again.
- Open the Lepide Main Console .
- Navigate to the Live Feed section and click Refresh .
### Expected Result
The existing Live Feed alerts should be cleared from the Lepide Main Console.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: How to Compare Group Policies
FILE: kb-how-to-compare-group-policies.html

# How to Compare Group Policies
## On this page
- 1. Introduction
- 2. Verify the Group Policy Comparison Report
- 3. Configure Database for GPO Backup
- 4. Backup Group Policy
- 5. Steps to Configure Group Policy Comparison and Generate a Report
- 6. Export the Report to a CSV File
- 7. Excluded Group Policy Objects Nodes
## 1. Introduction
Lepide Auditor now features a new Group Policy Comparison Report within the web console, designed to simplify the process of identifying differences between selected Group Policies across multiple domains. This report provides users with a clear, side-by-side comparison, whether the policies are from the same domain or different domains. By enabling users to efficiently track policy changes and ensure consistency, this new tool helps maintain control over group policy settings across the network. This guide outlines the steps to generate the Group Policy Comparison Report and leverage its features for enhanced policy management.
## 2. Verify the Group Policy Comparison Report
### 2.1 Verify the New Report
- Login to the Web Console
- Navigate to the Auditor tile
- Under the Group Policy tree node, confirm that Group Policy Comparison is available
Confirm Group Policy Comparison Report
## 3. Configure Database for GPO Backup
### 3.1 Configure SQL Settings
- Go to the Settings section of the web console.
Configure Database for GPO Backup
- Check and configure the SQL connection details for the Group Policy SQL Settings to ensure the report functions correctly.
## 4. Backup Group Policy
Follow the steps below to enable a Group Policy backup in the Lepide console:
- Open the Lepide Main Console
- Click on Settings
- Select Component Management from the available options
Open the Component
- Click on Added Domain as shown above.
- In the right-hand panel, click on Create Group Policy Backup as shown in the image below.
Create Group Policy Back Up
- Once clicked, the Group Policy Backup started.
Group Policy Backup Started
NOTE : Group Policy Backup can also be scheduled. Click on Properties from the left panel click on Advanced Domain Configuration. Then select Active Directory Backup and click the side icon beside . Backup Setting wizard will open. Select the backup timings to schedule Group Policy Backup.
Group Policy Backup is Successful
- Group Policy Back up is successful
NOTE : If you change the database from web console in SQL Configuration (Fig 2). Then you need take Group Policy Backups again following the above steps.
If you change the default location of Group Policy backup, then you need again restart LepideDSPsvc service from task manager, then take Group Policy Backups again following the above steps.
## 5. Steps to Configure Group Policy Comparison and Generate a Report
Follow these steps to perform a Group Policy comparison and generate the report:
- Log in to the Lepide Web Console
Web Console Login
- Click on the Auditor tile
Web Console Homepage
- In the left-hand navigation pane:
- Expand the Group Policy node
- Click on Group Policy Comparison Report
Group Policy Comparison Report
- Click on Start Comparison
Group Policy Comparison Screen
- Select the Source Domain
- Choose the Source Domain
- Select the Group Policy Name
- Click Next
Source and Domain Selection
- Expand and select the Target Group Policy to compare
- Choose the group policy on which the comparison should be performed
Target Selection
- Define the Comparison Criteria
- Similar Settings
- Different Settings
- Present in the source but missing in the destination
- Present in the destination but missing in the source
- Click Finish .
Define What to Compare
- The report will be displayed
## 6. Export the Report to a CSV File
- Click Export to save the report as a .CSV file.
Exporting the Report
- Now open the .CSV file to view the report.
CSV File is Exported
CSV View of the Report
## 7. Excluded Group Policy Objects Nodes
The following Group Policy Object (GPO) nodes are excluded from comparison because they contain forcefully created settings or configurations that are unique to each environment .
- No nodes will be shown,
- Name Resolution Policy
- Scripts Startup/Shutdown
- Deployed Printers
- Restricted Groups
- Registry
- File System
- Wired Network (IEEE 802.3) Policies
- Windows Firewall with Advanced Security
- Network List Manager Policies
- Wireless Network (IEEE 802.11) Policies
- User Configuration → Preferences
- Software Settings
- Windows Settings
- Software Restriction Policies
- Application Control Policies
These exclusions ensure that comparison reports focus only on relevant, configurable GPO settings that have meaningful differences or similarities across environments.
## More in Using the Platform
- Web Console User Guide
- Lepide AI User Guide
- e Discovery User Guide
- Using Lepide Reports
- Upgrading and Reinstalling the Lepide Data Security Platform
- How to Configure Threat Detection Workflows
- How to Report on Stale Data
- How to Secure Copilot using Lepide

---

PAGE: How to Configure SharePoint Online Auditing in Lepide
FILE: kb-how-to-configure-sharepoint-online-auditing-in-lepide.html

# How to Configure SharePoint Online Auditing in Lepide
## On this page
- 1. Overview
- 2. What Lepide Can Audit in SharePoint Online
- 3. Prerequisites
- 4. Configuration Steps
- 5. Resolution
- 6. Best Practices & Prevention
Product | Lepide Auditor
Category | SharePoint Online
Affected Area | Lepide Auditor – SharePoint Online Component
Version | 26.1
## 1. Overview
This article explains how to configure SharePoint Online auditing in Lepide Auditor by creating an Azure App Registration in the Entra Admin Portal. This setup allows Lepide to collect and report on all SharePoint Online activity including file access, modifications, deletions, permission changes, and site-level changes.
## 2. What Lepide Can Audit in SharePoint Online
Once configured, Lepide audits the following SharePoint Online activities:
- Files created, modified, deleted, downloaded, or uploaded
- Document library changes
- Permission changes on sites, folders, or files
- Site-level modifications and settings changes
- User access and activity across all SharePoint sites in the organization
## 3. Prerequisites
- Access to Azure Entra Admin Portal (Global Admin or App Registration permissions required)
- SharePoint Online active in the Microsoft 365 tenant
## 4. Configuration Steps
Step 1: Open Entra Admin Portal
Log in to the Entra Admin Portal (entra.microsoft.com) using a Global Admin account or an account with App Registration permissions.
Step 2: Create a New App Registration
Navigate to: App Registrations > New Registration
- Enter a descriptive name for the app (e.g., 'Lepide SharePoint Audit')
- Leave the Redirect URI blank
- Click Register
Step 3: Assign API Permissions
After the app is created, go to: API Permissions > Add a Permission Add the following permissions as required by Lepide:
After adding the permissions, click Grant Admin Consent to apply them across the entire tenant.
Step 4: Generate a Client Secret
Navigate to: Certificates & Secrets > Client Secrets > New Client Secret
- Enter a description (e.g., 'Lepide SharePoint Secret')
- Set an appropriate expiry period (e.g., 12 or 24 months)
- Click Add
Copy and securely save the Client Secret Value immediately after creation — it will NOT be shown again once you navigate away from the page.
Note: The Client Secret has an expiry date. Set a calendar reminder before it expires to regenerate and update it in Lepide, otherwise auditing will stop.
Step 5: Note the App Credentials
From the app's Overview page, note and securely save the following three values — all are required for the Lepide configuration:
- Application (Client) ID
- Directory (Tenant) ID
- Client Secret Value (from Step 4)
Save these credentials in a secure location on the Lepide server for future reference.
Step 6: Configure SharePoint Online in Lepide
Open the Lepide Auditor console and navigate to the SharePoint Online component configuration:
- Select SharePoint Online as the component type
- Enter the Client ID, Tenant ID, and Client Secret from the app registration
- Set the audit scope to All Objects (recommended for initial setup — exclusions can be added later)
- Enter the SQL Server name and create a new dedicated database (e.g., LepideSPOnline)
- Click Save / Finish to apply the configuration
Step 7: Verify Connection and Data Ingestion
After saving, Lepide will attempt to connect to SharePoint Online via the app registration. Check the Lepide console status panel to confirm:
- Successful connection to SharePoint Online
- Successful data insertion
Note: The first data pull typically may take upto 15 minutes. After the initial sync, Lepide collects logs on a 5-minute interval.
Step 8: Generate a Report to Verify
Navigate to the following path in the Lepide console to verify data is flowing:
User Entity Behavior > SharePoint Online > All Modifications
Click Generate Report. SharePoint activity should appear showing the user, operation type (e.g., file downloaded, modified), file path, and timestamp.
Tip: If no data appears immediately, wait 15 minutes after configuration and try generating the report again. If data still does not appear, verify the API permissions have Admin Consent granted in Azure Entra.
## 5. Resolution
Creating an App Registration in Azure Entra with the correct API permissions and entering the credentials into Lepide's SharePoint Online configuration allows Lepide to successfully collect and report on all SharePoint Online activity. Reports are available within 15 minutes of completing the configuration.
## 6. Best Practices & Prevention
- Document the App Registration credentials (Client ID, Tenant ID, Client Secret, expiry date) and store them securely on the Lepide server.
- Set a calendar reminder before the Client Secret expires to regenerate and update it in Lepide — failure to do so will cause auditing to stop silently.
- After any tenant-level changes in Azure (e.g., admin consent revoked, policy changes), re-verify that the app registration permissions are still intact.
- Create a dedicated SQL database for SharePoint Online data to keep it separate from AD and file server audit data.
- Monitor the SharePoint database size regularly, especially if using SQL Express (10GB limit).
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: How to Configure Threat Detection Workflows
FILE: kb-how-to-configure-threat-detection-workflows.html

# How to Configure Threat Detection Workflows
## On this page
- 1. Introduction
- 2. What are Threat Detection Workflows?
- 3. To Create a Threat Detection Workflow
- 4. To Modify a Threat Detection Workflow
## 1. Introduction
Threat Detection Workflows allow you to create real time alerts and responses based on a sequence of events. This provides an essential tool to enable organizations to quickly detect and respond to potential attacks. Once the sequence of events is detected by the Lepide Data Security Platform, an alert will be triggered, and immediate action can then be taken to reduce risk and mitigate damage.
## 2. What are Threat Detection Workflows?
Threat Detection Workflows are a user-specified sequence of events for which you want to create alerts and responses. The administrators, or selected recipients, specify the contents of the sequence and will then receive alerts as email notifications, LiveFeed updates and as push-notifications on our mobile-based application.
Alert sequences can comprise several factors. These could include:
- particular events (eg file copying)
- pre-defined criteria (such as time and date)
- threshold-based criteria
### 2.1 Threshold Alerting
Typical security breaches display characteristics which can be picked up by the Lepide threshold alerting capability. This ability to detect and alert on file activity which may be suspicious means that potential data breaches can be identified in motion and immediate action taken. So, within the workflow, threshold alerting can be included to provide real time safeguards against repeated events happening over a specified time period, which will reduce the risk of an attack.
### 2.2 Automated Response
The Lepide Data Security Platform can be configured to execute a customized script whenever a selected change is detected. Scripts can be of the following types:
- VB Script
- PowerShell Script
- Batch File
Using custom script execution, you can shut down users, servers and take other actions to mitigate the effects of a security breach.
## 3. To Create a Threat Detection Workflow
- Click on the Alerts icon
The Alerts screen is displayed.
At the top of the screen are four different tabs. Click on the Threat Detection Workflows Tab:
Threat Detection Workflows Screen
The screen will show any Workflows which have already been set up. They can be enabled or disabled from this screen.
- Click the icon to add a new Workflow
A Wizard will start, and the Select Actions dialog box is displayed:
Select Actions
- Click the icon to select a new action
- The Threat Actions dialog box is displayed:
Threat Actions
- Select the Threat Action required and click OK
- Repeat these steps for all the actions required for the workflow
- You will return to the Select Actions dialog box each time
- The actions will be evaluated by the Solution in the order you specify so if you need to change the order, click the Up and Down arrow icons from the Select Actions dialog box
- Send alert only when actions are performed in above sequence – this means that the alert will only be triggered if the actions are carried out in exactly the sequence specified. If this option is left unchecked, the alert will be triggered if all the actions are carried out but in any sequence
- Send alert when all changes made by same user – the alert will only be triggered if all actions are carried out by one user. If left unchecked, the alert will be triggered when the actions are carried out by any combination of users
- Delay between First Action and Last Action - this sets a time frame for when the actions are carried out. In this example, 5 minutes is specified so here all the actions would have to be carried out within 5 minutes for the alert to be triggered.
- Click Next
The Select Response dialog box is displayed:
Select Response
- Click the icon to select a response to the Workflow
The Add Alert Action dialog box will be displayed:
Add Alert Action
- Click the Select Action drop down arrow to see a list of actions available:
Add Alert Action Options
The Alert Actions are as follows:
- Send Email Alert
- Show in LiveFeed
- Send Alert to App
- Execute Script
The configuration of each of these actions is explained below:
Add Alert Action – Send Email Alert
This option allows you to send an email once an alert has been triggered. The elements of the dialog box are as follows:
Sender’s Email Account: The Sender’s email account will be displayed here if it has been selected. Click Add New Email Account to enter a new Sender’s Email Account
Recipient Email(s): Add recipient emails by typing the email addresses into the box. If there are multiple email addresses. separate them with a ‘,’
Send Email to user: Check this box to send an email to the user. The content of the email can be typed into the text box. To include the username within the content, use the variable %USERNAME%.
Note that this option is only applicable to File Server alerts.
Send Actions for past xx days: This option allows you to see everything that this user has done over the last number of specified days. For example, if an alert is triggered because they have been copying files, then you may want to see what else they have been doing. Check this box and specify the number of days and an email will be sent with an attachment listing everything that the user has done over the specified number of days. The attachment will contain a report and the format(s) can be specified by checking the relevant box. The formats are CSV, MHT and PDF.
- Click OK to return to the Select Response dialog box
Add Alert Action - Show in LiveFeed
Show in LiveFeed means that the alert will be sent to the Lepide dashboard.
- Click OK to switch the LiveFeed alert on and return to the Select Response dialog box
Add Alert Action - Send Alert to App
The Send Alert to App option sends the alert to a mobile device.
- Click Add App Account to add a new mobile account. The following dialog box is displayed:
Add App Account
- Enter the User ID and Password
- Enter the Mobile App ID which is generated by using the mobile device to scan the QR code displayed at the bottom of the dialog box.
The last action from the drop-down menu is Execute Script
This sets up the option to execute one of the predefined PowerShell scripts when an alert is triggered.
The elements of the dialog box are as follows:
Choose either:
Run with SYSTEM account or
Run with selected account .
If you choose Run with selected account , you can use the drop-down to select the account or click Add Account to specify the account to be used.
Choose Notify me when a script is executed to send an email on script execution.
When this option is checked, the Configure button becomes available. Choose Configure to set up the sender’s account and recipient’s email address.
Choose Parameterized input file contains to specify a variable to include in the script. When this option is checked, a drop-down menu becomes available to choose a variable:
List of Variables
- Click Test Script to test that the specified script runs with no errors.
- Click OK to return to the Select Response dialog box.
Finalize
- Add a Workflow Name
- Select whether to process the alert remotely
- Selecting this option will then allow you to Select Agent Machine
- Check the Enable workflow box to set the workflow to run
- Click Finish
## 4. To Modify a Threat Detection Workflow
- Click the icon to display the Threat Models screen
- Click on the Tab at the top of the screen called Threat Detection Workflows
- Select the Workflow you want to modify
- Click the icon
The Wizard will start and display the Select Actions dialog box:
- Add a new action
- Filter a selected action
- Remove an action
- Change the order of the actions
The Select Responses dialog box is displayed:
- Add a new response
- Remove a response
- Change the order of the responses
- The Finalize dialog box is displayed:
## More in Using the Platform
- Web Console User Guide
- Lepide AI User Guide
- e Discovery User Guide
- Using Lepide Reports
- Upgrading and Reinstalling the Lepide Data Security Platform
- How to Report on Stale Data
- How to Secure Copilot using Lepide
- How to Compare Group Policies

---

PAGE: How to Identify Open Shares
FILE: kb-how-to-identify-open-shares.html

# How to Identify Open Shares
## On this page
- 1. Introduction
- 2. What is an Open Share?
- 3. The Effect of Open Shares on Data Security
- 4. Access Governance
- 5. The Lepide Solution
## 1. Introduction
The misuse of user privileges is one of the main sources of a data breach within an organization and so appropriate action must be taken to keep the risk of these threats to a minimum. One such threat is being unaware of the files and folders that users have access to via open shares.
Organizations allow open shares on their systems to make it easy for end-users to have easy access to a given resource. However, if these open shares are not managed correctly, they can create security risks with potentially catastrophic consequences.
The focus at Lepide is to provide visibility over what’s happening with your network and through visibility you can take the necessary steps to mitigate risk and stay compliant. Once you have visibility over open shares within your network it is a straightforward process to take action to manage the access to them.
## 2. What is an Open Share?
An open share is a resource where access is unrestricted to most end users and is achieved using Open Access Groups. These types of groups can include:
Everyone – all users and accounts that have authenticated to the system.
Authenticated Users – everyone except build-in, non-password protected groups.
Anonymous Logon – a built-in group that enables users to access resources from an anonymous account.
Domain Users – a default group within Active Directory to which users accounts are automatically added.
## 3. The Effect of Open Shares on Data Security
Open shares are especially problematic when dealing with resources that contain sensitive data, such as Personally Identifiable Information (PII), Protected Health Information (PHI) and Payment Card Information (PCI), as it makes it a lot easier for hackers to gain access to this data.
There are times when it is necessary to have resources that are accessible to all users on a network for example calendars, press releases, job descriptions and marketing materials and so on, but it only takes one employee who has been wrongly granted write-access to a resource to result in a serious security incident.
A lot of malware and viruses are designed to spread using open shares. A hacker may obtain a legitimate set of credentials and if they have been granted full write-access to the resource in question, they could use those credentials to infect the resource with malware.
## 4. Access Governance
Access Governance is the process of monitoring and controlling who within an organization has access rights and ensuring that users only have access to those functions that are essential to do their job. The need for access governance has become more evident as organizations seek to remain compliant and to manage risk with a more strategic approach.
Within the process of monitoring all network user privileges, it is essential that open shares are reported on regularly as if they are not managed correctly, they can become a significant threat to network security within an organization. Without Access Governance processes in place, access to files and folders via an open share could be used by an attacker to gain access to the network and cause a data breach.
However, while the constant monitoring of open shares is achievable, it can be complex and time consuming without the right solution in place.
## 5. The Lepide Solution
The Lepide Data Security Platform provides a complete solution that scans and reports on all open shares within an organization.
By first running a scan and then running the All Shares Report, it is possible to identify all open shares and then to take action to manage how they are being used.
### 5.1 Running a Scan
The Find All Shares scan needs to be run before the report can be generated and the steps to do this are from the Legacy Console and are as follows:
- From the Legacy Console main screen, click on the Settings icon
- From the tree structure on the left-hand side, click on Current Permission Scan Settings
The following screen will be displayed:
Current Permission Scan Settings
Find All Shares
- Click the Find All Shares button and a wizard will start. The Domain Credentials dialog box will be displayed:
Domain Credentials
- Add the Domain Credentials and click Next to continue
The Map the Computer IP address dialog box is displayed:
Review and Map the Computer IP Address
- All Computer names will be selected. De-select any that you do not want to be included in the scan
- You can also schedule the scan to happen weekly by choosing a day and time for the scan in the Schedule section of the dialog box
- Click Finish
### 5.2 Running the Open Shares Report
Once a scan has run, the Open Shares Report can be generated from the Lepide Web Console as follows:
- From the Web Console Home screen, choose Lepide Trust
- The Lepide Trust reports are displayed:
Lepide Trust Reports
- From the tree structure to the left side of the screen, expand Risk Analysis to see the Open Shares Report:
Tree Structure showing Risk Analysis Reports
- Click on the Open Shares Report from the tree structure
The empty Open Shares report is displayed:
- Click Generate Report
The Open Shares Report is displayed:
Generated Open Shares Report
## More in Using the Platform
- Web Console User Guide
- Lepide AI User Guide
- e Discovery User Guide
- Using Lepide Reports
- Upgrading and Reinstalling the Lepide Data Security Platform
- How to Configure Threat Detection Workflows
- How to Report on Stale Data
- How to Secure Copilot using Lepide

---

PAGE: How to Install the On-Premises Platform - Lepide Data Security Platform
FILE: kb-how-to-install-the-on-premises-platform-lepide-data-security-platform.html

# How to Install the On-Premises Platform - Lepide Data Security Platform
## 1. Installation
- Run the setup file setup_26_1.exe from the LDSP Setup folder to start the installation
The User Account Control dialog box will be displayed:
Confirmation Required if Folder Exists
- Select Yes to proceed with the installation
The installation steps are listed below:
- From the Welcome Screen, click Next to install the Lepide Data Security Platform
The Welcome Screen
- Choose I accept the agreement and click Next
Accept the Licence Agreement
- Click Next to continue the installation into the suggested folder
- Click Browse and select the location path if you would like to select a different folder. Click Next to continue
Select Destination Location
- If the Folder Already Exists it will ask for confirmation Click Yes to continue
APIs Hosting:
- Select the method as Automatic or Manual . Automatic is the default option
- Click Browse to select the SSL Certificate
- Enter the Password for the Certificate
- Select the LDSP Machine IP address using the drop-down arrow
- Add the Required Ports for: API Security and Lepide AI
Note that these ports must be 1024 or higher and must be different to each other
- Click Next to continue
API’s Hosting
Select Start Menu Folder:
- Click Next to continue with the suggested folder
Select Start Menu Folder
Select Additional Tasks:
- Check the box to Create a desktop icon during installation if required
- Check the box to Create a Quick Launch icon during installation if required
Select Additional Tasks
Ready to Install:
- Click Install to continue with installing the Solution or click Back to review or change your settings
Ready to Install
- Installation will start. Wait until the installation Process is complete
Installation
- When the installation process is complete, a message for successful installation appears in the wizard:
Installation Successful
- Click Finish to complete the process
- If you have checked Launch Lepide Data Security Platform , it will close the installation wizard and launch the Solution
Launch of the Lepide Data Security Platform
The Welcome Screen appears once the solution is launched for the first time with the Credentials dialog box displayed:
Service Credentials
- The Service Credentials need to be configured and this needs to be with an Administrator account. This setting only appears on the Welcome Screen when you are running the solution for the first time
- To select the User Name, click Browse and select the user account from your Active Directory
- Enter the Password and click OK to configure the Service Account
- A message will be displayed saying that service credentials have been updated successfully:
Successful Update of Service Credentials
- Click OK
### 1.2. SQL Server Settings
- From the settings options, select default SQL Server settings • The Default SQL Server Settings window is displayed:
- The Default SQL Server Settings window is displayed:
Default SQL Server Settings
Enter your SQL Server settings:
- SQL Authentication is the recommended option
- Add the User Name and Password and click Test Connection
### 1.2. Configure the Web Console
- From the settings options, select LDSP Web Console
- The LDSP Web Console window is displayed:
LDSP Web Console
- Add the Web Admin User name , Password and Domain Controller IP
- Click Apply
- Sign into the Lepide Web Console to check that the account has been configured correctly
### 1.3. Add Group Policy Management
If an Active Directory component is to be installed, you will need to add Group Policy Management to your server:
- From Server Manager select Add roles and features
Server Manager
The Add Roles and Features Wizard is displayed:
Add Roles and Features Wizard – Before you begin
- Click Next until you get to Features
Add Roles and Features Wizard - Select Features
Select Group Policy Management
- Click Next
- Click Install
- Click Close when finished
## More in Getting Started
- Prerequisites - Lepide Data Security Platform
- System Requirements - Lepide Data Security Platform
- How to Install the Web Console - Lepide Data Security Platform
- Least Privilege Configuration for Auditing
- Virtual Appliance Deployment Guide - Lepide Data Security Platform
- License Activation Process - Lepide Data Security Platform

---

PAGE: How to Install the Web Console - Lepide Data Security Platform
FILE: kb-how-to-install-the-web-console-lepide-data-security-platform.html

# How to Install the Web Console - Lepide Data Security Platform
## On this page
- 1. Installation
- 2. Creating the Web Console Admin User
## 1. Installation
- Open the Lepide DSP 26.1 folder to see the LDSP Web Console Application file
- Right click the LDSP Web Console installation file and choose Run as administrator
- If you are installing the web console on a virtual appliance, the .exe file will be located on the C Drive of the virtual appliance.
Note: If you already have the old version of web console installed, then you will need to do the following:
- Create a backup of the Web Console
- Uninstall the Web Console
- Delete the LDSP Web Console folder from the installation directory
- After installing latest version, you can restore the backup to find all old configurations
Respond to the security warning if it appears:
Security Warning
The LDSP Web Console Setup Wizard should automatically start. The first setup screen is shown below:
- Click Accept to accept the License Agreement
Accept License Agreement
The Web Server Information dialog box is displayed:
Web Server Information
- Add the web server port number. The port number 7779 is the default used by the Lepide Web Console, but you can use any free port you have available.
- Check the Create a desktop shortcut box if required
- Check the Create a quick launch shortcut box if required
- Click Apply to continue
- The Install dialog box is displayed:
Install
- Check the Launch when it is ready box to start the Lepide Web Console once installation is complete
- Click Install to start the installation
Installing the Lepide Web Console
- Click the Finish button to complete the installation
Complete the Installation
## 2. Creating the Web Console Admin User
To use the Web Console, the first thing you need to do is to specify a Web Console Admin User. Once this user has been set up, they can create all other Web Console users from within the Web Console interface.
From the Lepide Data Security Platform:
- Click the Settings icon
- Select LDSP Web Console (last option on the tree structure)
The LDSP Web Console screen will be displayed
LDSP Web Console Admin User Setup
Enter the user logon details in the dialog box as follows:
- Enter the Username or click the icon to select a username. It should be in the format username@domain.com
- Enter the Password (this is the Active Directory logon password)
- This user will be responsible for assigning web interface access to other users. Login with these credentials to manage roles for other users.
- Click Apply
- Login to the Web Console with this user. Please use the same format for the username ( Username@domain.com ).
- After logging in, the following screen will be displayed. In this dialog box enter the MySQL details:
If you have pre-installed MySQL enter the details shown below, otherwise go to the following link and download and install MySQL.
https://dev.mysql.com/downloads/installer/
MySQL Credentials
- The Web Console Home Screen will be displayed:
Web Console Home Screen
## More in Getting Started
- Prerequisites - Lepide Data Security Platform
- System Requirements - Lepide Data Security Platform
- How to Install the On-Premises Platform - Lepide Data Security Platform
- Least Privilege Configuration for Auditing
- Virtual Appliance Deployment Guide - Lepide Data Security Platform
- License Activation Process - Lepide Data Security Platform

---

PAGE: How to Monitor Non-Owner Mailbox Access
FILE: kb-how-to-monitor-non-owner-mailbox-access.html

# How to Monitor Non-Owner Mailbox Access
## On this page
- 1. Introduction
- 2. Mailbox Access Auditing
- 3. The Lepide Solution
## 1. Introduction
Shared mailboxes are a great way for a specific group of people to perform certain tasks from a common account. However, having shared mailboxes introduces a high risk of security incidents. With non-owners having privileged rights to access shared mailboxes, there’s always a chance that they might wrongly handle emails with sensitive information.
Whether it is done accidentally or maliciously, a message could be deleted, sent to a wrong recipient, or moved to another location and any of these situations may result in data loss or leaks. To avoid any security incidents, it is highly recommended that users regularly monitor non-owner access to shared mailboxes.
## 2. Mailbox Access Auditing
There are many situations where employees may need to give other people access to their mailboxes, examples include the case of an employee with a personal assistant or teams of people that might use shared mailboxes to communicate better. Whatever the reason, it’s important that proper auditing is maintained on shared mailboxes to avoid unwanted changes going unnoticed. This, however, can be a complex and time-consuming task without a proper solution in place.
## 3. The Lepide Solution
Using the Lepide Data Security Platform, you can audit mailboxes based on specific user access and instantly get alerts and receive regular reports showing you who, what, when and where a specific mailbox was accessed and what actions were taken.
### 3.1 The Mailbox Accessed by Non-Owners Report
The Mailbox Accessed by Non Owners Report identifies mailboxes that have been accessed by somebody other than the mailbox owner, and the actions that were taken.
This report is available for both Exchange Server and Exchange Online.
### 3.2 Prerequisites
You will need to have installed the following components:
- For Exchange Server, you will need an Active Directory component. For information on how to install and configure this, please refer to the following section: https://lepide.atlassian.net/wiki/spaces/LEPKB/folder/3829596166?atlOrigin=eyJpIjoiYjllMzI1MWExNWIwNDFiMjhlMDBhNGIyZTA1YWEwNGQiLCJwIjoiYyJ9
- For Exchange Online, you will need an Exchange Online component. For information on how to install and configure this, please refer to the following section: https://lepide.atlassian.net/wiki/spaces/LEPKB/folder/3854499852?atlOrigin=eyJpIjoiNzdiMWQ5NDI4ZGEzNGMyMDkxNGMxYzQ2ZmI0YjVmNTYiLCJwIjoiYyJ9
For Exchange Online, Non-Owner mailbox auditing is enabled automatically when the component is installed.
For Exchange Server, Non-Owner mailbox auditing can be enabled either during installation of the component or after installation via Properties, Advanced Domain Configuration. For more information, please refer to the following guide: Configure Mailbox Access Auditing
### 3.3 Running the Report
The report is found in the tree structure on the left-hand side:
For Exchange Server :
- Expand the Active Directory name
- Expand Exchange Modification Reports
- Expand Auditing
- Expand All Mailbox Access Reports
- Click on Mailbox Accessed by Non Owners
Exchange Server Folder Structure
For Exchange Online:
- Expand Exchange Online
Exchange Online File Structure
The Mailbox Accessed by Non Owners screen is displayed:
Mailbox Accessed by Non Owners Report
The example above is an Exchange Online Report but the Exchange Server Report works in the same way.
- From the top of the screen, click Today
The following dialog box is displayed:
When Filter
- Select a date range and click OK You will return to the Mailbox Accessed by Non Owners screen
- Click on Operation The following dialog box is displayed:
Operation Filter
- Change the Filter Criteria to Not EqualTo
- Check FolderBind
- FolderBind will show every time the mailbox is accessed so it is better to filter this out to reduce unnecessary data being retrieved by the report.
- Click OK
- Click Generate Report
The Generated Report
The Report is displayed and shows who performed the action, the owner of the mailbox the action was performed on, what was done, when it was done and more detail what the activity was.
### 3.4 Creating an Alert
You may want to create an alert for non owner mailbox access so you are notified as soon as a particular event occurs. For example you may want to be notified if a message is moved to deleted items by a particular user.
An alert can be created from the Exchange Server Non Owner Mailbox Report within the Lepide Data Security Platform as follows:
- Right click on the Mailbox Accessed by Non Owners Report
A menu is displayed:
Report Menu
- Choose Set Alert
A Wizard will start, and the Select Reports dialog box is displayed:
Select Report(s)
Ensure that the report on which you want to set an alert is checked. In this case, it is the Mailbox Accessed by Non Owners report.
- Click Next
The Set Filter(s) dialog box is displayed:
Set Filter(s)
On the left of the dialog box, you can see the report you are working on which in this case is Mailbox Accessed by Non Owner .
There are options to change the settings for Action Performed by, Action Performed on and Operation. The default setting for all these options is All .
The threshold alert options can be customized as follows:
Threshold Alert: | Check this box to switch threshold alerting on
Send alert only if event occurs : | Change the number of times the event occurs, the time value and time-period here
The Alert Settings dialog box is displayed:
Alert Settings
This dialog box allows you to set up responses to occur when an alert has been triggered and displays any existing responses which have been set up. You can also change the Alert Type .
- To create a new response to an alert, click the Add button.
Add Alert Action
The Add Alert Action dialog box is displayed:
- Click the Select Action drop down arrow to see a list of actions available:
Add Alert Action Options
The Alert Actions are as follows:
- Send Email Alert
- Show in LiveFeed
- Send Alert to App
- Execute Script
The configuration of each of these actions is explained in the following section: Configuring Threat Models and Real Time Alerts
## More in Using the Platform
- Web Console User Guide
- Lepide AI User Guide
- e Discovery User Guide
- Using Lepide Reports
- Upgrading and Reinstalling the Lepide Data Security Platform
- How to Configure Threat Detection Workflows
- How to Report on Stale Data
- How to Secure Copilot using Lepide

---

PAGE: How to Perform an Investigation on a Privileged User
FILE: kb-how-to-perform-an-investigation-on-a-privileged-user.html

# How to Perform an Investigation on a Privileged User
## On this page
- 1. Introduction
- 2. Privilege Abuse
- 3. Why Investigate a Privileged User?
- 4. The Lepide Solution
- 5. How to Track the Actions of a Privileged User
## 1. Introduction
Users who have administrative privileges are the most important users within your organization, but they also represent the biggest risk to your data security.
Administrative rights are essential to the efficient running of any IT system as they enable trusted users to perform essential tasks like installing software, adding new accounts, creating passwords and the many other system modifications needed to do their job.
The flip side of this, however, is that admin rights provide the user with the ‘keys to the kingdom’ and therefore present a huge risk to the security of an organization’s data.
## 2. Privilege Abuse
When a user, either intentionally or accidentally, misuses legitimate privileges they have been granted it is known as privilege abuse. Despite these privileges being legitimately granted, users may access resources or perform actions that compromise data security.
Whether privilege abuse occurs through users purposefully mishandling data, or through employee carelessness, it is a security threat that must be taken seriously.
To be able to monitor any potential threat, it is essential for an organization to have complete visibility over the actions of their privileged users. But without a solution in place, tracking user activity can be a complex and time-consuming task.
## 3. Why Investigate a Privileged User?
The following scenario of a disgruntled employee is an example of why you might want to track a specific privileged user:
Jill is an administrator of a company and has worked there for just over 15 years. She has always been a very loyal and diligent employee and there has never been any cause to doubt her integrity.
Recently a new managerial job has been created within the company which Jill thinks she is perfect for. Because of her loyalty and hard work, she assumes she will get this position. She goes through the interview process thinking it’s just a formality and has her heart set on this new job with more responsibility but with a higher salary and other additional financial benefits.
But Jill does not get the job. A candidate from outside the company is selected and Jill is devastated.
Jill feels angry and resentful of her employers and decides she will resign rather than work for this new manager.
As Jill has admin privileges, she could potentially cause a lot of damage to the company and put their IT systems at a high level of risk. Without a solution in place, it would be almost impossible to track everything that Jill has done and so any malicious activity would go unnoticed until it caused a problem.
## 4. The Lepide Solution
The Lepide Data Security Platform offers a solution to this scenario. It has functionality to enable you to report on all activities for a particular user over a specified time-period and across all installed components.
In the scenario described in Section 3 above, the company can track all activity for Jill in the weeks leading up to her resignation. If there is any suspicious activity, it can be investigated, and then remedial action taken to mitigate risk and reduce any damage.
## 5. How to Track the Actions of a Privileged User
All user actions are tracked using the All Environment Changes Report
This is a holistic approach whereby all changes are reported across the different components including File Server, Active Directory and Microsoft 365.
### 5.1 Running the Report
Follow the steps below to run the All Environment Changes Report :
From the Web Console Home Page select Auditor:
Home Page
- The Lepide Auditor reports are displayed:
Auditor Reports
- From the tree structure on the left-hand side, click on All Environment Changes to display the All Environment Changes Report:
The All Environment Changes Report
#### 5.1.1 Specify a Date Range
- From the top of the screen, click the drop-down arrow next to the date to choose a date range for the report
The following dialog box is displayed:
Date Range Filter
- Select a date range from the list and you will return to the All Environment Changes screen
#### 5.1.2 Specify the User
- To add a filter, click the Filter icon:
- The Modify Filters dialog box is displayed. Click the drop-down arrow next to Select and select which option to filter by:
Figure 5: Filter Options
- From the list of filter options, select Who
The following is displayed:
'Who' Filter Selected
- Click the Edit Filter icon:
Editing ‘Who’ Filter
The Who Filter dialog box is displayed:
Add a Name to the 'Who' Filter
- Type the name you want to filter by
- Click Apply
- Click Generate Report
In the example below, the report has been filtered on Lee.Russell :
All Environment Changes Report with Filters
The report shows all system activity for Lee between 6 – 12 June and includes some actions that require further investigation.
- A user has been deleted
- Users have been enabled/disabled
- A file has been read
- File permission changes have been made
Now that there is visibility over the actions of this user, further investigation can take place.
## More in Using the Platform
- Web Console User Guide
- Lepide AI User Guide
- e Discovery User Guide
- Using Lepide Reports
- Upgrading and Reinstalling the Lepide Data Security Platform
- How to Configure Threat Detection Workflows
- How to Report on Stale Data
- How to Secure Copilot using Lepide

---

PAGE: How to Replace the Lepide Logo in Email Notifications
FILE: kb-how-to-replace-the-lepide-logo-in-email-notifications.html

# How to Replace the Lepide Logo in Email Notifications
### Overview
This article provides the steps to replace the default Lepide logo displayed in notification emails with a custom logo.
### Prerequisites
- Administrator access to the Lepide server.
- Access to the Lepide Data Security Platform installation directory.
- A custom logo in PNG format with dimensions of 204 × 63 pixels .
### Procedure
Please follow the steps below to replace the Lepide logo in notifications:
- On the Lepide server, open Services .
- Locate LepideDSPSvc and stop the service.
- Navigate to:
C:\Program Files (x86)\Lepide Data Security Platform\LUPER
- Create a new folder named:
RemoveLogo
- Place your custom logo in the Lepide installation directory:
C:\Program Files (x86)\Lepide Data Security Platform
- Rename the image file to:
ReplaceLepideLogo.png
- Ensure the image dimensions are exactly 204 × 63 pixels .
- Return to Services .
- Locate LepideDSPSvc and start the service.
- Generate or test a notification from the Lepide Data Security Platform.
- Check the notification email and confirm that the custom logo is displayed as expected.
### Expected Result
The custom ReplaceLepideLogo.png image should replace the default Lepide logo in the notification emails.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: How to Report and Alert on Files being Copied
FILE: kb-how-to-report-and-alert-on-files-being-copied.html

# How to Report and Alert on Files being Copied
## On this page
- 1. Introduction
- 2. Why Monitor the Copying of Files?
- 3. The Solution
- 4. Configuring File Copy Reporting and Alerting
## 1. Introduction
Data breaches are a serious threat to any organization and so appropriate action must to be taken to keep the risk of these threats to a minimum. The focus at Lepide is to provide visibility over what’s happening with your data and through visibility you can take the necessary steps to mitigate risk and stay compliant.
This guide is in two parts. The first explains the ways in which you can use Lepide Data Security Platform to reduce the chance of a data breach in the case of files being copied. The second section gives step-by-step instructions on how to configure the solution to meet your requirements.
## 2. Why Monitor the Copying of Files?
The ability to copy files is an essential requirement to many job roles within an organization.
However, when this functionality is misused and file copying activity is done for the wrong reasons, data security is compromised, and appropriate remedial action needs to be taken. To combat this ever-increasing insider threat of a data breach, it is essential to monitor all file activities, especially file copy actions, to spot malicious activity at the initial stages. While the constant monitoring of user behavior is achievable, it can be complex and time consuming without the right solution in place.
## 3. The Solution
The Lepide Data Security Platform provides a solution to this. It works in real time and allows you to view a summary of employee activity within a given timeframe to see which files have been copied.
It also provides the ability to set up real-time alerts so that immediate action can be taken. For example, if a certain number of files are copied in quick succession, this could indicate the start of a data breach. In this case, an alert would be triggered, and an immediate response implemented.
Once there is visibility is in place to warn of potential threats, action can be taken to reduce risk and remain compliant.
### 3.1 The File Copy Report
The summary of user file copy activity is provided using the File Copy Report . This report will show file copying activity within a given time scale and can be further filtered to focus on whatever data is required.
### 3.2 The Mass Data Copy Threat Model
This Threat Model can be activated and then customized to meet specific requirements. As well as providing an alert to suspicious activity, it can also be configured to respond to an event which could be, for example, to shut down a file server or revoke a user’s permissions.
## 4. Configuring File Copy Reporting and Alerting
### 4.1 Prerequisites
Before reporting and alerting on files being copied, you will need to have added and configured https://lepide.atlassian.net/wiki/spaces/LEPKB/folder/3829497867?atlOrigin=eyJpIjoiYTE1OGJiYzdlNTM5NDYxMTgxOTgzMDM3YTU0MTlhZDQiLCJwIjoiYyJ9 to enable auditing.
Once this has been configured, you will immediately see all file copy events as the Lepide Data Security Platform provides alerting and reporting in real time.
### 4.2 Running the File Copied Report
- From the Lepide Web Console home page select Lepide Auditor
- From the list of Auditor Reports, expand File Server and select Files Copied
- The Files Copied report is displayed:
Files Copied Report
#### 4.2.1 Specify a Date Range
- From the top of the screen, click on the date to choose a date range for the report
The following dialog box is displayed:
Date Range Filter
- Select a date range from the list
- Click Generate Report
The Generated Files Copy Report
The report runs and shows information including who copied the file, what was copied and the location of the file.
#### 4.2.2 Filtering the Report
To add filters to the data, click on the filter area above the relevant column and type in the information you want to see.
For example, you may want to see data for a particular user - so click at the top of the Who column and type in the username:
Filter Area
In the example below, the report has been filtered to show both data for Neal and where the file type is txt.
File Copy Report with Filtered Data
The report can be scheduled, saved, and exported.
### 4.3 Threat Models
Real time alerts can be generated whenever a potential threat is detected by enabling one of many pre-defined Threat Models within the Lepide Data Security Platform.
To see all the threat models available, select Lepide Detect:
Threat Models
The Threat Models can be enabled as needed. They can then be configured to generate an alert and respond to a threat.
#### 4.3.1 Responding to a Threat
Once an alert has been received, automated scripts can be executed to speed up the response time and address any threats immediately. Using custom script execution, user accounts and/or file servers can be shut down and other actions taken to prevent a potential data breach.
### 4.4 How to Enable and Configure the Mass Data Copy Threat Model
- From the Alert Configuration window, click the Edit icon next to the Mass Data Copy Threat Model
The Edit Alert dialog box will be displayed:
Edit Alert
- Slide the Status button to the right to enable the threat model
Threat Model Status
- This is the start of a wizard. Click Next to continue
Set Filters for the Threat Model
The Set Filter(s) dialog box enables you to set up an alert.
On the left of the dialog box, you can see the Threat Model you are working on which is Mass data copy (FS) .
There are options to change the settings for Server, User, Object Name, Object Path, Operation, Process and From using the drop down menu. The default setting for all these options is All .
Filter Settings
The threshold alert options can be customized as follows:
Threshold Alert: | Check this box to switch threshold alerting on
Send alert when all changes made by same user: | Check this if you want an alert to be sent when all changes have been made by a single user
Send alert only if event occurs : | Change the number of times the event occurs, the time value and time-period here
- Click Next
The Alert Settings dialog box is displayed:
Alert Settings
This dialog box allows you to set up responses to occur when an alert has been triggered and it displays any existing responses which have been set up. You can also change the Alert Type .
To create a new response to an alert, click the Add Action button.
The Add Alert Action dialog box will be displayed:
Add Alert Action
Click the Select Action drop down arrow to see a list of actions available:
Add Alert Action Options
The configuration of each of these actions is explained below:
- Send Email Alert
Add Alert Action – Send Email Alert
This option allows you to send an email once an alert has been triggered. The elements of the dialog box are as follows:
Sender’s Email Account: The Sender’s email account will be displayed here if it has been selected. Click Add New Email Account to enter a new Sender’s Email Account. Further information on how to add a new email accounts is shown in Section 3.2.1 of this guide.
Recipient Email(s): Add recipient emails by typing the email addresses into the box. If there are multiple email addresses. separate them with a ‘,’
Send Email to user: Check this box to send an email to the user. The content of the email can be typed into the text box. To include the username within the content, use the variable %USERNAME%. Note that this option is only applicable to File Server alerts.
Send Actions for past xx days: This option allows you to see everything that this user has done over the last number of specified days. For example, if an alert is triggered because they have been copying files, then you may want to see what else they have been doing. Check this box and specify the number of days and an email will be sent with an attachment listing everything that the user has done over the specified number of days.
The attachment will contain a report and the format(s) can be specified by checking the relevant box. The formats are CSV, MHT and PDF.
- Click Done to save the alert action.
#### 4.4.1 Add an Email Account
- Select the Add New Email Account button
Configure New Email Account
- Display Name
- Sender’s Email Id
- Check the Requires authentication box if required
- Logon Name
- Password
- Server Name/IP
- Port
- Check the Requires a secure connection (SSL) if required
- Select Send Test Email to check that all the settings have been added correctly
- Click Done when finished
- You will return to the Configure Report Delivery Action dialog box
- Select the Sender Email Account
- Send on Lepide AI (LiveFeed)
Add Alert Action – Send on Lepide AI (LiveFeed)
Send on Lepide AI (LiveFeed) means that the alert will be sent to Lepide AI. An example of this is shown below:
Lepide AI Alerts
- Click Done to switch the LiveFeed alert on.
- Send Alert to App
Add Alert Action – Send Alert to App
The Send Alert to App option sends the alert to a mobile device.
#### 4.4.2 Add an App Account
- Click the Add App Account button to add a new mobile account. The following dialog box is displayed:
Add App Account
- Enter the User ID and Password
- Enter the Mobile App ID which is generated by using the mobile device to scan the QR code displayed at the bottom of the dialog box.
- Click Done when you have finished adding the account. You will return to the Configure Report Delivery Action screen
- Select the newly added account from the list
- Execute Script
Add Alert Action – Execute Script
Execute Script gives the option to execute one of the predefined PowerShell scripts when an alert is triggered.
The elements of the dialog box are as follows:
- Choose either: Run with SYSTEM account or Run with selected account . If you choose Run with selected account , you can use the drop-down to select the account or click Add Account to specify the account to be used.
- Choose Notify me when a script is executed to send an email on script execution.
When this option is checked, the Configure button becomes available. Choose Configure to set up the sender’s account and recipient’s email address.
- Choose Parameterized input file contains to specify a variable to include in the script. When this option is checked, a drop-down menu becomes available to choose a variable:
List of Variables
- Click Done to return to Edit Alert dialog box and details of the alert will be displayed
- Click Done when finished and the alert will be created
- Send Alert to SIEM
Add Alert Action - Send Alert to SIEM
- The Send Alert to SIEM option allows you to add a SIEM account and send an alert to the SIEM
#### 4.4.3 Add a SIEM Account:
- Click the Add SIEM Account button to add details of your SIEM account
Add SIEM Account
- Add the Name, IP Address and Port Number for the SIEM account
- Check the CEF Format box if required
- Click Submit
This will take you back to the Configure Report Delivery Action screen.
- Select the SIEM account and click Done when finished
- Click Done to return to Add Alert dialog box and details of the alert will be displayed
Alert Listed
- Click Done when finished to return to the Alert Configuration screen

---

PAGE: How to Report on Stale Data
FILE: kb-how-to-report-on-stale-data.html

# How to Report on Stale Data
## On this page
- 1. Introduction
- 2. Why is there a Need to Monitor Stale Data?
- 3. How to Configure Lepide to Run the Stale Data Report
## 1. Introduction
Understanding and securing your organization’s unstructured data can become difficult and overwhelming without an appropriate data centric and audit protection strategy in place. One of the first challenges many organizations face is understanding how much of their unstructured data is still being accessed and if it is safe to archive this data without disrupting business continuity.
The Lepide Data Security Platform Stale Data Report gives you an overview as to how much data within your organization is deemed as stale which is based upon a variable timeframe you can specify within the Lepide Platform.
## 2. Why is there a Need to Monitor Stale Data?
Holding a large amount of stale data increases security risk and increases costs.
Cybercriminals are always on the lookout for stale data as soon as they land on a network. This stale data could include sensitive information about former or current employees, customers and so on and so needs to be managed appropriately. To reduce this risk, it's important to identify stale data and determine what can be moved, archived, or deleted. Once stale data has been identified, it is important to establish a consistent policy to manage it moving forward.
Another example of the need to manage stale data is as part of a migration process, Migration projects require a clear and accurate understanding of the type of data held—the size, relevance, sensitivity, and risk profile. Stale data can be expensive to store and manage and so only essential data should be migrated and anything else moved, archived, or deleted.
## 3. How to Configure Lepide to Run the Stale Data Report
### 3.1 Prerequisites
To configure and run the Stale Data Report, you need to have added a File Server component. For details on how to do this please refer to the following section: Configuration Steps - Windows File Server
### 3.2 Configure the Solution to Run a Scan
The Lepide Data Security Platform needs to be configured to run a File Server scan before the report can be run and the steps to do this are as follows:
- Click on the Settings icon
- Click on Current Permission Scan Settings
The following screen will be displayed:
Current Permission Scan Settings
The Primary Database needs to be configured to store the information retrieved from the scans:
- Click on the icon next to Primary Database
- The Database Settings dialog box is displayed:
Database Settings
Configure the database settings as follows:
- SQL Server: Type in a SQL server name or click to select the name and path
- Choose SQL Authentication and add a User Name and Password
- Click Test Connection
- Select Database: Add a database name or select an existing, blank database from the drop-down list
- Click Apply
The Primary Database information will now be displayed in the top part of the screen:
Primary Database Settings
Adding a Dataset
To add a data set:
- From the Current Permission Scan Settings screen, click the button (from the middle section of the screen)
The Data Set Information dialog box is displayed:
Data Set Information
- Type in a Data Set Name and a Description
- Click Next
The Component and Server Information dialog box will be displayed:
Component and Server Information
- From the Component Name drop down, select File Server
- Click the icon to select a folder
The Select Folders dialog box is displayed:
Select Folders
- Select the File Server Name from the drop-down menu
- The folders are listed in the left hand column
- You can expand the nodes to see more folders
- Select a folder and click the button to add it to the list on the right
- Check Include files to monitor the permissions of sub-folders and files in the selected folder as well
- To remove an added folder from the Data Set, select the folder in the right column and click the button.
- Click OK
- You are taken back to the previous wizard, which shows the added folder. The current permissions of the added folders will be monitored
Folder Selected
- The Database Mapping dialog box is displayed :
Database Mapping
- Here you can specify a Secondary Database if required. If you want to use a Secondary Database, type the Secondary Database name into the Select Database box
- If you want to use only a Primary Database, type the Primary Database Name into the Select Database Box.
The Permission Scanning Options dialog box is displayed:
Permission Scanning Options
- Select to Scan Permissions Now and/or Schedule Permission Scan
- Click the Change Schedule button to change the frequency and times of the schedule if required:
Define Schedule
- Click OK once the schedule settings are updated and you will return to the Permission Scanning Options dialog box
- Check the Scan on Remote Agent box if you want to run a permissions scan from a remote machine. Then add the details of this remote agent.
- List Folder/Read Data
- Traverse Folder/Execute File
- Read Permissions
- Click Finish
The Data Set information is now displayed in the middle part of the screen:
Data Set Settings
### 3.3 Run the Stale Data Report
Once a scan has run, you can generate the Stale Data Report and the best way to do this is from within the Lepide Web Console. For information about how to configure and use the Web Console, please refer to the following section: Web Console User Guide
To view the Stale Data Report:
- From the Lepide Web Console Home Screen, select Lepide Trust
Web Console Home Screen
- The Lepide Trust reports are displayed:
Lepide Trust Reports
- From the tree structure to the left of the screen, expand Risk Analysis
- Select Stale Data Report and the Stale Data Report is displayed:
Stale Data Report
- Click Generate Report
Report with Data
#### 3.3.1 Add a Filter to Change the Number of Stale Days
- Use the Stale Days filter to specify the number of days which you want to define as stale data. The default is 30 days but you can choose any number of days
Modify Filters
- Click the Filter icon and the Modify Filters dialog box will be displayed:
- From here, click the Edit Filter icon next to Stale Days
Enter Number of Days
- Type in the number of days required and click Apply
- The report can be sorted, filtered, and exported.
### 3.4 To Export the Report
- The report can be exported by clicking the Export button to the top right of the screen
- Reports can be exported to CSV and PDF formats:
Report Exported to CSV Format
Report Exported to PDF Format
## More in Using the Platform
- Web Console User Guide
- Lepide AI User Guide
- e Discovery User Guide
- Using Lepide Reports
- Upgrading and Reinstalling the Lepide Data Security Platform
- How to Configure Threat Detection Workflows
- How to Secure Copilot using Lepide
- How to Compare Group Policies

---

PAGE: How to Secure Copilot using Lepide
FILE: kb-how-to-secure-copilot-using-lepide.html

# How to Secure Copilot using Lepide
## On this page
- 1. Introduction
- 2. Why is there a Need to Monitor Copilot?
- 3. The Lepide Copilot Reports
- 4. How to Configure Lepide to Run the Copilot Reports
- 5. Copilot Dashboard
- 6. High Risk Query Alert
## 1. Introduction
Microsoft Copilot is an advanced AI tool that can help with a variety of tasks to increase productivity. One of these tasks is its ability to assist in generating content. While this can be a major advantage, Copilot may amplify existing data governance issues if not deployed correctly. It is crucial, therefore, that there is a clear understanding of what the drawbacks are for any potential users and organizations before, during and after the implementation of Copilot. This will ensure that informed decisions can be made to minimize the threat surface and avoid the unintentional exposing of sensitive information, therefore keeping organizational data secure while using Copilot.
## 2. Why is there a Need to Monitor Copilot?
Microsoft 365 Copilot processes organizational data based on existing user permissions and Microsoft 365 security controls to generate insights and responses. Because Copilot can surface information that users already have access to, it is important for organizations to review and validate user permissions, data classification, and sensitivity labels before and during implementation. Applying the principle of least privilege helps ensure that users only have access to the information required to perform their roles, reducing the risk of unintended data exposure.
The Lepide Data Security Platform provides a comprehensive yet straightforward way to monitor Copilot usage using a range of pre-defined reports. These reports provide information including who has access to Copilot, any changes to Copilot access, inactive users with Copilot access, searches made using Copilot, sensitive data accessed by Copilot and changes to sensitivity labels.
These reports are explained in detail in Section 4 below.
## 3. The Lepide Copilot Reports
The Copilot reports within the Lepide Solution are in the Lepide Trust and Lepide Auditor sections and are as follows: The Lepide Trust Copilot Reports:
- Copilot Access
- Copilot Access Changed
- Inactive Users with Copilot Access
- All Copilot Searches
The Lepide Auditor Copilot Reports:
- Sensitive Data Accessed by Copilot
- Sensitivity Label Changes
- Copilot Usage Comparison Report
The steps on how to run these reports are given below.
## 4. How to Configure Lepide to Run the Copilot Reports
### 4.1 Prerequisites
To configure and run the Copilot Reports, you need to have the Lepide Web Console installed and Copilot component configured which is found within the Microsoft 365 component. For details on how to add this please refer to the Web Console User Guide .
### 4.2 The Lepide Trust Copilot Reports
Once the Copilot component has been configured, you can generate the Copilot reports and the steps to do this are as follows:
The Copilot reports available within Lepide Trust are:
Copilot Reports within Lepide Trust
- From the web console home screen, choose Lepide Trust
- The Lepide Trust Reports screen is displayed:
Lepide Trust Reports
- From the tree structure to the left side of the screen, expand Copilot to see the Copilot reports:
Tree Structure showing Lepide Trust Copilot Reports
#### 4.2.1 Generating the Copilot Access Report
This report shows users who have accessed Copilot within the last specified number of days. It includes information about the user name, license type, when the license was granted, the date it was last accessed and how many times the user accessed Copilot. The default number of days is 30 but this can be changed by adding a filter.
To generate the report:
- Click on the Copilot Access Report from the tree structure
- The empty Copilot Access Report is displayed:
Copilot Access Report
The number of days can be changed by adding a filter:
- Click the Filter icon
The Modify Filters dialog box is displayed:
Modify Filters
- Click the Edit icon
- Enter the number of days required in the Filter by Accessed Count in Days dialog box
Filter by Accessed Count in Days
- Click Apply
- Click Generate Report to generate the report
- The report is generated and can be filtered, sorted and exported to CSV and PDF formats using the Export button
#### 4.2.2 Copilot Access Changed Report
This report shows users for which Copilot access has been changed. It is important to have visibility over these changes to ensure that they are authorized. The report includes the username, the current and previous license type and the date when the access was changed.
- To show the Lepide Trust Copilot reports, follow the steps in this section: How to Secure Copilot using Lepide
- From here, select the Copilot Access Changed Report
- The empty Copilot Access Changed Report will be displayed
- Click on the Date drop-down menu to add a time frame if required:
- Add a filter if required (see the following section How to Secure Copilot using Lepide for the steps on how to add a filter)
- Click Generate Report
The Copilot Access Changed Report
- The Copilot Access Changed Report will generate
#### 4.2.3 Inactive Users with Copilot Access
Inactive users who have Copilot access are a significant security threat as these accounts could have their credentials compromised and Copilot could then be used to gain access to sensitive information without anyone being aware that this is happening.
An example of this report is shown below:
Inactive Users with Copilot Access
- Once the report is generated, it can be filtered, sorted and exported to CSV and PDF formats using the Export button
#### 4.2.4 All Copilot Searches
This report will show all Copilot searches which have been carried out within a specified time frame providing organizations with visibility over what their users are using Copilot for. Information includes the user name, email id, the search query and the date of the search.
All Copilot Searches
- This report is generated in a similar way to the Copilot Access Changed Report in the following section How to Secure Copilot using Lepide so please follow these steps to generate the report.
- Once the report is generated, it can be filtered, sorted and exported to CSV and PDF formats using the Export button.
### 4.3 The Lepide Audit Copilot Reports
The Copilot reports available within Lepide Auditor are:
Copilot Reports within Lepide Auditor
- From the web console home screen, choose Lepide Auditor
- The Lepide Audit Reports screen is displayed:
Lepide Auditor Reports
#### 4.3.1 Sensitive Data Accessed by Copilot
This report gives detailed information on who is searching and what types of sensitive information are being searched for using Copilot.
All sensitive data accessed by Copilot is shown and the report includes the user name, file name, URL, the sensitivity label, the search query and the date of the search.
Sensitive Data Accessed by Copilot
- This report is run in a similar way to the Copilot Access Changed Report in the following section: How to Secure Copilot using Lepide so please follow these steps to generate the report.
#### 4.3.2 Chat View for Sensitive Data Access Reports
A chat window is available in this report that opens when a record is selected. This view displays the complete chat history, including both user queries and Copilot responses, providing full visibility into the interaction associated with the selected record.
Chat Window-Sensitive Data Accessed by Copilot
#### 4.3.3 Sensitivity Label Changes
This report provides visibility over all changes to sensitive data labels. It shows information including the user name, the current and previous sensitivity labels, the operation which was carried out, file name, URL and the date that the change was made.
Sensitivity Label Changes
An example of this report is shown above:
#### 4.3.4 Copilot Usage Comparison Report
The Copilot User Comparison Report provides insights into Copilot usage across users. This report enables customers to compare usage patterns and better understand how Copilot is being utilized within the organization.
Copilot Usage Comparison Report
## 5. Copilot Dashboard
The Copilot Dashboard summarizes the predefined Copilot reports to provide an operational overview of Copilot activities featuring intuitive data visualizations for enhanced governance and insight.
To display the dashboard:
- Select Dashboards from the menu on the left of the screen or from the home screen
- The list of Dashboards will be displayed:
Dashboards
- Click on Copilot and the Copilot Dashboard will be displayed:
Copilot Dashboard
- Click the Refresh button to refresh the data
## 6. High Risk Query Alert
High Risk Query Alert
This Copilot Alert is included in the list of Threat Models. This capability enables users to monitor and identify potentially high-risk search queries by configuring alerts and defining custom high-risk keywords, providing greater oversight and control over query activity within Copilot.
## More in Using the Platform
- Web Console User Guide
- Lepide AI User Guide
- e Discovery User Guide
- Using Lepide Reports
- Upgrading and Reinstalling the Lepide Data Security Platform
- How to Configure Threat Detection Workflows
- How to Report on Stale Data
- How to Compare Group Policies

---

PAGE: How to Trial and Deploy our DDC
FILE: kb-how-to-trial-and-deploy-our-ddc.html

# How to Trial and Deploy our DDC
## 1. Trial
The goal of this trial is to validate the platform’s ability to identify and classify a few key types of sensitive data , demonstrate the resulting reports, and confirm that the insights are meaningful to the client’s compliance and risk-management needs.
- Define what “compliance” means to the client
- Clarify which framework(s) are most relevant — e.g., GDPR , PCI DSS , HIPAA , or internal data-handling policies.
- Emphasize that compliance extends beyond identifying data types; it involves how that data is governed, accessed, and protected across the environment.
- Limit the test to 2–3 high-value data patterns
- Select a small number of sensitive data types that would be most damaging if exposed (e.g., Social Security numbers , passport numbers , or credit card information ).
- Keep the focus narrow to ensure the findings are easy to interpret and validate.
- Target specific, manageable data locations
- Choose one or two data sources that are likely to contain the selected data types. For example:
- HR file shares for SSNs or passport numbers (≤ 100 GB total).
- Finance folders for credit-card data. Ask the client where their most sensitive information resides; they usually know or have strong assumptions.
- Demonstrate discovery and reporting capabilities
- Success means the DDC scan runs smoothly, identifies the selected data types in expected locations, and generates clear, actionable reports.
- The client should leave the trial with an understanding of:
- How the platform classifies and presents sensitive data findings.
- What insights and reports they can use for compliance and governance.
- Set realistic expectations
- Reinforce that this is a proof of concept , not a full implementation.
- The aim is not to perfect every classification rule or tune false positives, but to show the visibility, reporting, and control the DDC provides at a small scale.
### 1.2 Scope the Full Project
Once you’ve completed the trial and decided to proceed, more formal scoping is needed.
- Identify all data stores you want to include: file servers, NAS, cloud storage (OneDrive, SharePoint Online, Dropbox, Exchange Online etc.).
- Define components: on-premises servers, cloud tenants, hybrid shares.
- Estimate data volume, number of files, number of users, data growth rate.
- Define what “sensitive data” means for your organisation (PII, PCI DSS, GDPR etc.).
- Create or refine classification patterns, templates, profiles.
Patterns - individual scanning criteria (SSN, UK passport number etc.) - this will be crucial, we must think of what actually is sensitive vs “what could be PII” for example, nobody cares about UK license plate numbers (individually)
Templates - a collection of patterns (custom, or pre-defined) - suggesting to use only custom ones to be sure to know what patterns to scan for
Profiles - this is the actual scanning profile per dataset
- Define required resources: servers, CPU, RAM, storage (for logs, database)
- Define database backend (SQL server) and network connectivity (agents to SQL, firewall ports)
- AS PER CURRENT RESOURCE RECOMMENDATIONS PROCESS
- Prioritise which data stores to include first (e.g., high-risk file share used by finance).
- Use the information gathered earlier, but dive deeper:
- What data sources are in scope? (File servers, SharePoint Online, Exchange Online, OneDrive, NAS, cloud storage, etc.)
- How many servers / repositories are there, and where are they located?
- What is the estimated total data volume (TB)?
- How is data distributed — evenly or concentrated in a few large shares?
Priority list:
Patterns, locations (perhaps there is a company directive, or they’re particularly concerned about sharing sensitive data, or perhaps they’re after a particular compliance (like PCI DSS) for an upcoming audit)
- Server capacity and scalability — you need enough compute for concurrent scanning.
- Network throughput — scanning across slow links can bottleneck jobs.
- Logical grouping of data sources into manageable “scan sets.”
### Tips and Best Practices
- Start small: pick a representative segment as a pilot rather than trying to roll out everywhere at once.
- Engage business stakeholders early: they understand the data context and can help validate classification results.
- Don’t over-classify initially: use high-priority sensitive data types first, then expand.
- Monitor system performance: scanning large file volumes can impact servers; schedule scan windows accordingly.
- Review false positives: classification rules will need tuning for your environment.
- Use classification results to drive action: detection without remediation yields little benefit.
- Document processes: classification policy, remediation workflows.
- Train users/administrators: make sure staff know what classification results mean and what actions to take.
- Integrate with overall security/compliance program: classification alone doesn’t achieve protection unless tied into governance, access control, and monitoring.
## More in Step 2 - Lepide Identify (Discovery & Classification)
- Pre-Requisites and Requirements - Lepide Identify
- Configuration Steps - Lepide Identify
- Configuration for Preview
- Creating a New Profile for Windows File Server - Lepide Identify
- Creating a New Profile for Other Platforms - Lepide Identify
- Data Discovery and Classification Reports
- Files Skipped Due to Size Report

---

PAGE: How to Upgrade SQL Server to a Newer Version (2022) (In-Place Upgrade)
FILE: kb-how-to-upgrade-sql-server-to-a-newer-version-2022-in-place-upgrade.html

# How to Upgrade SQL Server to a Newer Version (2022) (In-Place Upgrade)
## On this page
- Overview
- Supported Upgrade Paths
- Step 1 — Check the Current SQL Server Version
- Step 3 — Download the Correct Installer
- Step 4 — Run the Installer and Upgrade
- Step 5 — Verify the Upgrade
- Status
## Overview
This article explains how to perform an in-place upgrade of SQL Server to a newer version on a server hosting Lepide databases. An in-place upgrade replaces the existing SQL Server installation with the newer version while keeping all databases, logins, and configuration intact — no manual data migration is needed. Please take Snapshot/Backup of the SQL server before proceeding.
## Supported Upgrade Paths
- SQL Server 2012, 2014, 2016, 2017, or 2019 can be upgraded directly to SQL Server 2022.
- SQL Server 2008 / 2008 R2 cannot be upgraded directly — these require a side-by-side migration instead
SQL Server Express can only be upgraded to another Express edition in-place (e.g. Express 2019 → Express 2022). Moving from Express to Standard or Enterprise is a separate edition upgrade, not a version upgrade.
## Step 1 — Check the Current SQL Server Version
Open SSMS, connect to the instance, open a New Query window, and run:
SELECT @@VERSION;
Note down the version shown — you will check this again after the upgrade to confirm it
changed correctly.
### Step 2 — Take a Backup of All Databases
Before upgrading, back up every database on the instance. Run the following query. It generates a backup command for each database:
SELECT 'BACKUP DATABASE [' + name + '] TO DISK = ''D:\SQLBackups\' + name + '.bak'' WITH INIT, CHECKSUM;' FROM sys.databases WHERE name NOT IN ('tempdb');
Change the path 'D:\SQLBackups\' in the query to a folder that actually exists on your server, and confirm there is enough free disk space available to hold backups for every database before running it.
This query does not run the backup directly. It generates the backup command as text, one row per database. Copy the generated text from the results grid, paste it into a new query window , and execute it to run all the backups.
## Step 3 — Download the Correct Installer
Download the installer that matches both the SQL Server version and the edition you currently have. The edition must stay the same — only the version changes.
- Currently on SQL Server Express → download the Express installer for the new version
- Currently on SQL Server Standard → download the Standard installer for the new version
- Currently on SQL Server Enterprise → download the Enterprise installer for the new version
Downloading the wrong edition's installer (e.g. Standard installer when you are currently on Express) can cause the setup to not recognize the existing instance for an in-place upgrade.
## Step 4 — Run the Installer and Upgrade
- Take Snapshot/Backup of the SQL server if not done previously.
- Stop Lepide services.
- Run the installer on the server and download the offline ISO of it.
- RUN the OFFLINE installer and run it and follow the steps below.
- On the setup screen, choose 'Upgrade from a previous version of SQL Server'
- Select the existing instance that hosts the Lepide databases
- Let setup run its validation checks
- If asked about Full-Text Upgrade Options, choose 'Import' to keep existing full-text catalogs
- Review the summary screen and click Upgrade
- Wait for the upgrade to finish — this can take a while depending on the number of databases
## Step 5 — Verify the Upgrade
Once setup completes, run the same query from Step 1 again:
Confirm the version now shows the new SQL Server release.
- Restart Lepide services
- Open Lepide and pull a test report to confirm data is still flowing correctly
Databases, logins, and configuration carry over automatically during an in-place upgrade.
## Status
Following the version check, backup, correct installer download, and upgrade steps in this article ensures a smooth, traceable SQL Server upgrade for any instance hosting Lepide data.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: Installing the Lepide Agent Only on Specific Domain Controllers
FILE: kb-installing-the-lepide-agent-only-on-specific-domain-controllers.html

# Installing the Lepide Agent Only on Specific Domain Controllers
### Issue
The customer is using the Without Agent auditing method but is experiencing connection issues with two newly added Domain Controllers (DCs). The requirement is to install the Lepide Agent only on these two DCs , while keeping the Without Agent option selected in the application.
### Resolution
Follow the steps below to install the Agent only on the required Domain Controllers.
Steps
- Create a new TXT file and name it: AgentAgentlessIP.txt
- Add each IP address on a separate line .
- Ensure that the IP addresses are entered correctly.
- Copy the AgentAgentlessIP.txt file and paste it into the Lepide Data Security Platform installation directory:
C:\Program Files (x86)\Lepide Data Security Platform
- Restart the LepideDSPSvc service.
- Keep the Without Agent audit method selected in the Lepide application.
### How It Works
When the Without Agent option is selected, Lepide will check the AgentAgentlessIP.txt file and install the Lepide Agent on the Domain Controllers whose IP addresses are listed in the file .
This allows the Agent to be installed only on the specified DCs without changing the overall auditing method from Without Agent .
### Expected Result
The Lepide Agent will be installed on the two specified Domain Controllers. The installation may take some time after restarting the LepideDSPSvc service.
Once the Agent installation is completed, verify the connection and auditing status for the respective Domain Controllers.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: Issue with Co-pilot reports not generating in the Web console.
FILE: kb-issue-with-co-pilot-reports-not-generating-in-the-web-console.html

# Issue with Co-pilot reports not generating in the Web console.
The Customer informed us that the reports are not generating for Co-pilot in the Web Console. Only the reports for Inactive Users in Co-Pilot report in the Trust Module is showing data.
The steps to troubleshoot the issue are as follows:
- We checked the License for Co-pilot is available with the customer by checking the License Page in the main console.
- From the Web console, we added the Co-pilot module from Manage Component.
- We entered the credentials and added the API permissions from the Azure Portal.
- We entered the username in the Microsoft Purview page for e-Discovery Manager.
- We demonstrated to the Customer that there are 7 reports that can generate data for Co-pilot module.
- Customer informed later on that they checked in the Web Console and there is only one report that is generating updated data for Inactive users with Co-pilot access.
- We checked in the web console that other modules are generating updated records in the reports.
- We escalated the case and there was a patch being created for this issue, the path of the patch is as below:
\\192.168.20.143\Lepide Support\FROM DEVELOPMENT TEAM\2026\JUNE\25 June\NishantM\Copilot Patch LE-2852
- We scheduled a session with the escalation team; we implemented the patch and restarted the services of Apache and LDSP.
- We logged back into the Web console and then generated the reports again for Co-pilot.
- We observed that All Co-pilot searches are now also showing reports.
- We checked inside the Installation folder for O365 tenant in Lepide. There were some logs presents but after refreshing those logs are also getting processed.
- The Customer did some changes as well; we waited for some time and after that generate the reports.
The changes are now showing what the end user did during the session.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: Issue with File Copy Operation Data not Showing in Reports
FILE: kb-issue-with-file-copy-operation-data-not-showing-in-reports.html

# Issue with File Copy Operation Data not Showing in Reports
Issues:
- The Customer informed us that they cannot see the File copy operation in the File server reports.
- The Customer wants to change the Super Admin user in the Web console.
The steps performed to address and troubleshoot these Customer issues are as follows:
- Login to the Lepide Main Console and then go to the File server reports.
- As mentioned by the customer, there are no file copy activity records when the customer performs any File copy operation.
- Suggested to the customer and also provided a demo to the customer that after taking access of the Shared Folder that is being audited in the File server, from Lepide server or any other machine the File copy operation will be displayed in the reports.
- Accessed the Shared Folder from the Lepide server and did some file copy changes to the one of the shared file and folder.
- Checked the Logs folder in the agent machine and found that there were updated logs of the recent changes done.
- Checked the file server reports and showed the Customer that the records are showing recent File Copy changes.
The second issue was that the Customer had a query that they want to change the Super Admin user in the Web console.
- The steps to do this are as follows:
- Go to the Settings option in the Main Console and select the LDSP Web Console option.
- In the “ Define Web Admin user “ text box enter the username that the customer wants to change
- Enter the corresponding password of that user and click on Apply .
After that login to the web console with that user successfully.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: Issue with the Lepide Active Directory License count
FILE: kb-issue-with-the-lepide-active-directory-license-count.html

# Issue with the Lepide Active Directory License count
The Customer was having an issue with the Active Directory License count. The Customer informed us that in the License page AD (Active Directory) the user count is showing 676 Licenses Acquired and 5 Licenses Available.
But after the CPA scan the All-User count is showing 668.
Steps to troubleshoot the issue are as follows:
- We checked that the Version of Lepide is 26.1 latest version.
- We updated the License page a couple of times but the status was showing same.
- The case was escalated to the team concerned and we implemented a patch, the detailed path of the patch is shown below:
\\192.168.20.143\Lepide Support\FROM DEVELOPMENT TEAM\2026\JUNE\18 June\Hemant\LE-2890New
A session was scheduled with the escalation team and the following steps were performed to troubleshoot the issue:
- The patch was implemented and the Lepide Data Security Platform services were restarted.
- We looked at the Registry and observed that the value for the key Domain_enableuser has changed.
- The LDSP console was started and we went to the License page.
- The License count was now showing 676 License Acquired and 14 License available.
- Also, the All User Report was generated and the count was showing correctly as reported by the customer.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: Launch Lepide AI Icon is not allowing the user to click Next in the Lepide Protect Module
FILE: kb-launch-lepide-ai-icon-is-not-allowing-the-user-to-click-next-in-the-lepide-protect-module.html

# Launch Lepide AI Icon is not allowing the user to click Next in the Lepide Protect Module
The Customer informed us that they were trying to create a policy in Lepide Protect module in Web console but they were not able click the Next button as the Launch Lepide AI icon is displayed in the middle of the Next button.
The steps shared with the Customer to troubleshoot the issue are as below:
- Hover your mouse over the corner of the Launch Lepide AI icon. The cursor changes to a smaller hand icon.
- Click and hold the mouse button, then drag the icon upward to the preferred location.
- Once the icon has been moved, you should be able to see and click the Next button.
The Customer followed the steps and implemented the same. They shared an email with us that the issue has been resolved and that they managed to click on the Next button to create a policy in the Lepide Protect module.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: Least Privilege Configuration for Auditing
FILE: kb-least-privilege-configuration-for-auditing.html

# Least Privilege Configuration for Auditing
## On this page
- 1. Active Directory, Group Policy and Exchange On-Premises
- 2. Windows File Server Auditing
- 3. NetApp Cluster Mode
- 4. Exchange Online
- 5. SharePoint Online
- 6. Microsoft 365 Components
- 7. App used some "most privileged permissions" for the following reasons:
This section details the minimum rights and privileges required for configuring the specific components for auditing and the steps which are needed to complete the configuration for a successful setup.
## 1. Active Directory, Group Policy and Exchange On-Premises
### 1.1 What’s Available with the Least Privilege Model?
- All AD/GPO/Exchange Modification reports, i.e. States and Changes.
- Real time alerts and Schedules.
- Full reporting under Web Console.
- AD and GPO Backups.
- AD and GPO State Reports.
- Lepide Active Directory Cleaner.
- Lepide User Password Expiration Reminder.
- All AD/GPO Risk Analysis Reports.
- Agent-Less Auditing
### 1.2 What’s Not Available with the Least Privilege Model?
- AD and GPO Restore.
- Non-Owner Mailbox Auditing under Exchange.
- Health Monitoring.
- Automatic Enabling of the Native Auditing from the DCs. (This is a one time process and can be done manually)
- Automatic Event Log Management of the DCs.
- Data Discovery and Classification of Exchange Mailboxes.
- Agent Based Auditing.
### 1.3 Minimum Rights Required
- A Domain User Account.
- This account should have Db_owner/Db_creator rights over the SQL databases. An SQL account with the mentioned privileges can also be used.
- This account should be a member of the Event Log Readers group inside AD.
- This account should be a member of the Administrators Group on the Lepide Server.
- This account should be a member of Organization Management group inside AD for Exchange Auditing.
### 1.4 Setting up the Account Privileges
- Create a user account in Active Directory and add it under the Event Log Readers group.
Add User Account in Active Directory
- In the Run window, type mmc and press Enter .
Microsoft Management Console
- From the File Menu, choose Add/Remove Snap-IN
Add or Remove Snap-ins
- Choose Local Users and Groups
- Click Add
Choose Target Machine
- The Choose Target Machine dialog box is displayed
- Click Finish
- Click OK
- When the Choose Target Machine wizard is closed, the Local Users and Group node is added to the console:
- The Administrators Properties dialog box is displayed:
Administrators Properties
- From the Administrators Properties window, add the newly created user with default access rights.
- Log in to the Lepide Server using the newly created user credentials.
- Open ADSIEdit and provide access rights to the newly created user using the different naming context of Active Directory.
- To do this, follow these steps:
- From the Run window, type ADSIEDIT . msc and press Enter :
- Right click on the ADSI Edit node and Select Connect to….
Connect To.. Menu
- From the Connection Settings dialog box, select Default naming context and click OK
Connection Settings
- The Default Naming context node will be added to the console.
- Expand Default naming context node and right click on the domain name node as shown below:
Select Properties
- From the Properties window, add the newly created user with default access rights:
Properties
- Repeat the steps above to add another naming context.
- Please do not give any permissions to RootDSE , as the rights will not be accepted.
- From the Properties dialog box, select Organization Management :
- Give Full Control access rights to this account on the installation folder (C:\Program Files (x86)\LepideAuditor Suite).
- Configure the Lepide service with the newly created user.
- In SQL, create a login by adding the newly created user and selecting DB Creator as the role.
- For Active Directory Cleaner, select Delegation Control for this user account:
Delegate Control
The Delegation of Control Wizard will start:
Delegation of Control Wizard
Users or Groups
- Click Next
- Click Add to add a user
Added User
Tasks to Delegate
- Select Create a custom task to delegate
- Select User Objects and Computer Objects from the list
Active Directory Object Type
Permissions
- Select the Permissions to delegate
The last step of the Wizard will appear with a summary of delegation of control you have set up:
Summary of Delegation of Control
NOTE : A new account must be created for using Active Directory Cleaner and then the Lepide server should be logged on with the same account.
## 2. Windows File Server Auditing
### 2.1 What’s Available?
- All File Server Modification reports i.e. States and Changes.
- Permission Analysis.
- Alerting and Scheduling.
### 2.2. What’s Not Available?
All the features that are available on a Full Privileged Model are also available with the Least Privileged Model. The only difference is the specific rights and configuration that is required to be done.
### 2.3. Minimum Rights Required
- This account should have db_owner and db_creator rights over the SQL databases. An SQL account with the mentioned privileges can also be used.
- This account should be a member of the Local Administrators Group on the File Server.
- This account should be a member of the Local Administrators Group on the Lepide Server.
- This account should have List Folder/Read Data, Traverse Folder/Execute File and Read Permissions rights on the Shares which are to be audited.
- This account should be used to Logon to the Lepide Server to Configure the File Server for Auditing.
- The SYSTEM account should have Modify rights on the folder where the agent is installed.
### 2.4. Adding the Windows File Server with Least Privileges
Follow the steps below to add a File Server with the Least Privileges:
- Create a Shared Folder on the File Server and assign Modify rights to the Domain User account.
- Add the file server with the Name or IP and provide the path to the Shared folder in the column Share Path instead of selecting Use Admin$ for Agent . Also, provide the user account created in the fields given at the bottom of the window.
Add File Server
- The next steps are similar to the Full Privilege Model installation.
- Permission Analysis can also be done in the same way once the rights are adjusted according to the section https://lepide.atlassian.net/wiki/spaces/LEPKB/pages/edit-v2/3837722625#2.2.-What%E2%80%99s-Not-Available%3F above.
## 3. NetApp Cluster Mode
Everything, except the Permission Analysis Module is available for NetApp Filers in the Least Privilege Model.
### 3.1 Minimum Rights Required
- This account should have Change Permission on the C$ in NetApp.
- This account should have Modify Rights on the Audit Log Volume.
### 3.2 Adding the NetApp Cluster Mode with Least Privileges
To add the NetApp Filer Cluster Mode for auditing, the native auditing should be enabled manually, and it should meet the following pre-requisites:
- The minimum Log File Size (rotate-size) should be 1 MB.
- The format of auditing should be XML.
- The size of selected audit log volume should be at least 2 GB.
- The rotate limit should be applied to the auditing configuration.
On the first page, provide the IP address and the domain user account. Please ensure to Uncheck the I have Management Access option.
NetApp Filer Information
In the Least Privilege Model, the ShareInfo.txt file is not created itself by the solution. The users will have to create this file manually in a txt format and should have the entries like this for every Share:
SharePath#JunctionPath#ShareName
Share Path: This can be taken from the OnTap Manager in the Share section.
Junction Path: This can be taken from the OnTap Manager in the Volume section
On the next page, please provide the audit log volume details along with the version of the NetApp and the location of the ShareInfo.txt file.
Audit Log Configuration Settings
All the other steps are the same as the Full Privilege Model where the next step is to put in the SQL server details where the audit logs will be stored.
## 4. Exchange Online
### 4.1 Prerequisites
The following are prerequisites to add an Exchange Online component to the Lepide Data Security Platform:
- The Lepide Server and Agent's Machine need to be logged in with Admin User
- The Lepide Server and Agent's Machine are required to be Remote signed
- Dot Net Framework 4.6.2 Developer Pack is required on the Lepide Server and Agent's Machine.
- Tls 1.2 is required for the Lepide Server and Agent's Machine
### 4.2 Configure the Exchange Online Component
#### 4.2.1 Register an App and Generate the Client ID, Secret Key and ThumbPrint for Exchange Online Auditing
For information on this please use the following link and follow the steps described:
https://learn.microsoft.com/en-us/powershell/exchange/app-only-auth-powershell-v2?view=exchange-ps
Note : The user should copy Client ID and Thumbprint as needed for Login Information.
#### 4.2.2 Permissions for Auditing Exchange Online
API Name | Claim Value | Type | Permissions | Role
Microsoft Graph | MailboxSettings.Read | Application | Allows the app to read user's mailbox settings without a signed-in user. Does not include permission to send mail.
Microsoft Graph | User.Read.All | Application | Allows the app to read user profiles without a signed in user. | Exchange Administrator
Microsoft Graph | AuditLog.Read.All | Application | Allows the app to read and query your audit log activities, without a signed-in user.
Office 365 Exchange Online | Exchange.ManageAsApp | Application | Allows the app to manage the organization's Exchange environment without any user interaction. This includes mailboxes, groups, and other configuration objects. To enable management actions, an admin must assign the appropriate roles directly to the app.
Office 365 Exchange Online | MailboxSettings.ReadWrite | Delegated | Allows the app to read, update, create, and delete your mailbox settings.
Office 365 Management APIs | ActivityFeed.Read | Delegated | Read activity data for your organization
Office 365 Management APIs | ActivityFeed.ReadDlp | Application | Read activity data for your organization
#### 4.2.3 Assigning the Role to the Application
- Log into the Entra ID Portal (https://portal.Entra ID.com) through Global Admin
- Select view button below Manage Microsoft Entra ID
- Under Roles and Administrators select Global Reader and double click on it to Add assignments
- In Add Assignments go to Select Member(s) then click add and select the newly created Application then click Next
- Then the Assignment Type will be eligible. Unlock permanently eligible and selection assignment duration and click Assign
- Under Roles and Administrators assign Exchange Administrator by following above steps.
NOTE : Global Reader: This is required for providing permission to the Application so that it can read different audit log events by using different technologies
#### 4.2.4 How to Generate the Client ID, Secret Key and Thumbprint for Exchange Online Data Discovery & Classification
#### 4.2.5 Permissions for Data Discovery & Classification of Exchange Online
Microsoft Graph | Calendars.ReadWrite | Application | Allows the app to create, read, update, and delete events of all calendars without a signed-in user. | Global Reader
Microsoft Graph | Contacts.ReadWrite | Application | Allows the app to create, read, update, and delete all contacts in all mailboxes without a signed-in user.
Microsoft Graph | Directory.ReadWrite.All | Application | Allows the app to read and write data in your organization's directory, such as users, and groups, without a signed-in user. Does not allow user or group deletion.
Microsoft Graph | Mail.ReadWrite | Application | Allows the app to create, read, update, and delete mail in all mailboxes without a signed-in user. Does not include permission to send mail.
Microsoft Graph | MailboxSettings.ReadWrite | Application | Allows the app to create, read, update, and delete user's mailbox settings without a signed-in user. Does not include permission to send mail.
Microsoft Graph | Tasks.ReadWrite.All | Application | Allows the app to create, read, update and delete all users’ tasks and task lists in your organization, without a signed-in user
Microsoft Graph | User.ReadWrite.All | Application | Allows the app to read and update user profiles without a signed in user.
Office 365 Exchange Online | MailboxSettings.ReadWrite | Application | Allows the app to read, update, create, and delete your mailbox settings.
#### 4.2.6 Assigning the Role to the Application
- Under Roles and Administrators assign Exchange Administrator by following the above steps.
#### 4.2.7 How to Generate Client ID, Secret Key and Thumbprint for Exchange Online Current Permission Analysis
#### 4.2.8 Steps to Grant Permissions
- Login to the Entra ID Portal (https://portal.Entra ID.com) through Global Admin
- Open Microsoft Entra ID
- Click on App Registration from the right panel
- Click on view all application in the directory
- Search and then click the newly created application
- Click on API Permission from the right panel
- Click on Add a Permission
- Then grant below mentioned Permissions for Exchange online Auditing, DDC or CPA
#### 4.2.9 Permissions for Current Permissions Analysis of Exchange Online
Office 365 Exchange Online | Exchange.ManageAsApp | Application | Allows the app to manage the organization's Exchange environment without any user interaction. This includes mailboxes, groups, and other configuration objects. To enable management actions, an admin must assign the appropriate roles directly to the app. | Global Reader
#### 4.2.10 Assigning the Role to the Application
## 5. SharePoint Online
### 5.1 Prerequisites
- To add SharePoint Online to the Lepide Data Security Platform for Auditing, an app must be registered on the Microsoft 365 portal.
- Login to the Microsoft 365 Tenant needs to be done by a User with a Global Administrator account. This is because if the user does not have global admin rights, then they will not be able to grant admin consent permissions to the Tenant.
- Without Global Admin rights, the Grant permission option in Microsoft will be grayed out.
### 5.2 Configure the SharePoint Online Component
#### 5.2.1 Register an App and Generate the Client ID and Secret Key for SharePoint Online Auditing
- For information on this please use the following link and follow the steps described: Create or Update Client IDs and Secrets
#### 5.2.2 Steps to Grant Permissions
#### 5.2.3 Permissions for Auditing SharePoint Online
Least Privileges Permissions
Microsoft Graph API’s | Sites.Read.All | Delegated | Read items in all site collections
Office 365 Management APIs | ActivityFeed.Read | Application | Read activity data for your organization
Office 365 Management APIs | ActivityFeed.ReadDlp | Delegated | Read DLP policy events | NONE
Office 365 Management APIs | ActivityFeed.ReadDlp | Application | Read DLP policy events
- Now add the components with Client ID and Secret Key
#### 5.2.4 How to Generate Client ID, Secret Key and Thumbprint for SharePoint Online Data Discovery & Classification
#### 5.2.5 Steps to Grant Permissions
#### 5.2.6 Permissions for Data Discovery and Classification of SharePoint Online
Office 365 SharePoint Online | Sites.FullControl.All | Application | Allows the app to have full control of all site collections without a signed in user. | NONE
Office 365 SharePoint Online | User.Read.All | Application | Allows the app to read user profiles without a signed in user.
#### 5.2.7 How to Generate the Client ID, Secret Key and Thumbprint for SharePoint Online Current Permission Analysis
#### 5.2.8 Steps to Grant Permissions
#### 5.2.9 Permissions for Current Permission Analysis (CPA) of SharePoint Online
## 6. Microsoft 365 Components
The Microsoft 365 (M365) Component in the Lepide Data Security Platform covers the following four components of M365:
- OneDrive
- Entra ID
- Teams
- Copilot
All the reports and functionalities available for M365 auditing with the Least Privilege model are the same as with the Full Privilege model.
### 6.1 Prerequisites
- To add OneDrive, Entra ID, Teams or Copilot components to the Lepide Data Security Platform for Auditing, an app must be registered on the Microsoft 365 portal.
### 6.2 OneDrive
#### 6.2.1 Register an App and Generate the Client ID and Secret Key for OneDrive Auditing
- Click on the API permission tab for the given Client ID and select Add a Permission
#### 6.2.2 Steps to Grant Permissions
- Open Microsoft Extra ID
#### 6.2.3 Permissions for Auditing of OneDrive
Office 365 Management APIs | ActivityFeed.ReadDlp | Application | Read DLP policy events | NONE
NOTE : Every permission change required must be granted admin consent
Now add the components with Client ID and Secret Key
#### 6.2.4 How to Generate the Client ID, Secret Key and Thumbprint for OneDrive Data Discovery and Classification
#### 6.2.5 Steps to Grant Permissions
#### 6.2.6 Permissions for Data Discovery & Classification for OneDrive
Microsoft Graph | Files.Read.All | Application | Allow app to read files
Microsoft Graph | Sites.Read.All | Application | Allow app to read sites info
Microsoft Graph | User.Read.All | Application | Allow app to read user info
6.2.7 Register an App and Generate the Client ID and Secret Key for OneDrive Current Permission Analysis
#### 6.2.7 Steps to Grant Permissions
- Then grant the Permissions mentioned below for Exchange online Auditing, DDC or CPA
#### 6.2.8 Permissions for Current Permission Analysis for OneDrive
### 6.3 Entra ID
#### 6.3.1 Register an App and Generate the Client ID and Secret Key for Entra ID Auditing
#### 6.3.2 Steps to Grant Permissions
#### 6.3.3 Permissions for Entra ID Auditing
Microsoft Graph | Directory.Read.All | Application | Allows the app to read and query your audit log activities, without a signed-in user.
#### 6.3.4 How to Generate the Client ID, Secret Key and Thumbprint for Entra ID Current Permission Analysis
#### 6.3.5 Steps to Grant Permissions
Then grant the permissions listed below for Exchange Online Auditing, DDC or CPA
#### 6.3.6 Permissions for Current Permission Analysis for Entra ID
#### 6.3.7 Assigning the Role to the Application
### 6.4 Microsoft Teams
#### 6.4.1 Register an App and Generate the Client ID and Secret Key for Microsoft Teams Auditing
#### 6.4.2 Steps to Grant Permissions
#### 6.4.3 Permissions for the Auditing of Teams
Microsoft 365 Management API’s
ActivityFeed.Read | Delegated
ActivityFeed.ReadDlp | Delegated
ActivityFeed.Read | Application
ActivityFeed.ReadDlp | Application
Microsoft Graph API’s
AuditLog.Read.All | Application
### 6.5 Microsoft Copilot
#### 6.5.1 Register an App and Generate the Client ID and Secret Key for Microsoft Copilot Auditing
NOTE: The user should copy Client ID and Secret Key as needed for Login Information
- Click on the API Permission Tab for the given Client ID, click on Request API Permissions
#### 6.5.2 Steps to Grant Permissions
#### 6.5.3 Permissions for Copilot Auditing
The permissions required for running Copilot Reports are:
Microsoft 365 Management APIs
Microsoft Graph Permissions
AuditLog.Read.All | Delegated
AuditLogsQuery-OneDrive.Read.All | Application
AuditLogsQuery-SharePoint.Read.All | Application
AuditLogsQuery.Read.All | Application
Directory.Read.All | Application
Files.Read.All | Application
InformationProtectionPolicy.Read.All | Application
Organization.Read.All | Application
User.Read.All | Application
## 7. App used some "most privileged permissions" for the following reasons:
- In Data Discovery and Classification, you may encounter many privileges with write permissions.
### 7.1 Why do apps need these?
Initially, The Tool identify sensitive data using provided patterns or regexes. For this step, no write permissions are required. However, for classification and incremental scanning, the tool needs to add tags to the identified patterns within the metadata of the objects.
For example, in SharePoint Online or OneDrive, a hidden column is created in the list where your data is stored, and information about sensitive data is added for each relevant file. Similarly, for DDC (Data Discovery and Classification) in Exchange online, permissions are required to update metadata or labels associated with the data.
- In SharePoint Online and OneDrive, to access data permissions, App require the permission:
Sites.FullControl.All
### 7.2 Why does the app need this permission?
Because it is necessary to access role assignments and permission details. In SharePoint Online and OneDrive architecture, permissions are stored in a way that only admins or owners can access them. These are secure objects, and to interact with them, the app needs Sites.FullControl.All permission.
For more information, please refer to the following Microsoft documentation:
https://learn.microsoft.com/en-us/sharepoint/dev/solution-guidance/security-apponly-azuread
https://learn.microsoft.com/en-us/graph/api/site-get-permission?view=graph-rest-1.0&tabs=http
- In Exchange Online (for Audit, Get Permission, and DDC) the app needs Exchange.ManageAsApp permissions.
### 7.3 Why does the app need this permission?
Because it is necessary to access resources in Exchange. An application object has the Delegated API permission Microsoft Graph > User. Read by default. However, for the application object to access resources in Exchange, it requires the Application API permission Office 365 Exchange Online > Exchange.ManageAsApp.
https://learn.microsoft.com/en-us/powershell/exchange/app-only-auth-powershell-v2?view=exchange-ps#step-5-assign-azure-ad-roles-to-the-application
- In Exchange auditing, the app requires the MailboxSettings.ReadWrite permission and the Exchange Administrator role to retrieve non-owner mailbox audit events, since these events involve accessing sensitive mailbox data that only admins can view.
If non-owner events are not needed, these permissions can be skipped.
However, for accessing Exchange Admin Center (EAC) audit logs, the Global Reader role is sufficient, as it allows viewing admin activity logs without providing full administrative privileges.
For security purposes, we use Certificate-based Authentication. To set this up, you need to create a certificate following the steps below:
$mycert = New-SelfSignedCertificate -DnsName " YourDomain.onmicrosoft.com " -CertStoreLocation "cert:\LocalMachine\My" -NotAfter (Get-Date).AddYears(4) -KeySpec KeyExchange -FriendlyName "scriptfile"
$mycert | Select-Object -Property Subject, Thumbprint, NotBefore, NotAfter
$mycert | Export-Certificate -FilePath "C:\temp\scriptfile.cer"
$mycert | Export-PfxCertificate -FilePath "C:\temp\scriptfile.pfx" -Password $(ConvertTo-SecureString -String "Password value" -AsPlainText -Force)
Important notes:
- Replace " YourDomain.onmicrosoft.com " with your actual domain.
- Use a strong password for the PFX file.
- After creating the certificate, upload the .cer file into Azure.
- Install the certificate on your local machine as a "Local Machine" certificate.
- Once the certificate is installed, you can safely delete the local certificate files from your machine for security reasons.
Security Tip:
These certificates are created with the "Not exportable" option, meaning the private key cannot be exported, copied, or transferred out of the system where it was created, enhancing security.
## More in Getting Started
- Prerequisites - Lepide Data Security Platform
- System Requirements - Lepide Data Security Platform
- How to Install the On-Premises Platform - Lepide Data Security Platform
- How to Install the Web Console - Lepide Data Security Platform
- Virtual Appliance Deployment Guide - Lepide Data Security Platform
- License Activation Process - Lepide Data Security Platform

---

PAGE: Lepide Active Directory Cleaner Behavior in Hybrid Environments
FILE: kb-lepide-active-directory-cleaner-behavior-in-hybrid-environments.html

# Lepide Active Directory Cleaner Behavior in Hybrid Environments
### Overview:
Lepide AD Cleaner is designed to identify inactive users and computers based on activity within an on-premises Active Directory (AD) environment. It does not integrate with or analyze activity from Microsoft Entra ID (Azure AD).
### Limitation in Hybrid Environments:
In hybrid environments where both on-prem AD and Microsoft Entra ID are in use, AD Cleaner evaluates inactivity solely based on on-prem AD logon data. It does not consider:
Entra ID (Azure AD) sign-in activity or Cloud-based authentication or usage Any user activity outside the domain network
- Users who are actively working in cloud services (e.g., Microsoft 365) but not logging into the on-prem domain will be marked as inactive
- This can lead to incorrect identification of active users as stale or unused accounts
- Due to this limitation, the following risks may occur:
- Active cloud-only users may be flagged for cleanup
- Automated actions (such as disablement or deletion) may affect valid accounts
- Administrative overhead may increase due to false positives
- Based on this behaviour, it is recommended to:
- Disable AD Cleaner in hybrid environments where users primarily authenticate via Entra ID
- Avoid relying on AD Cleaner for inactivity detection in environments with significant cloud-only usage
- This ensures that no unintended actions are taken against users who are active outside the on-premises domain.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: Lepide AI User Guide
FILE: kb-lepide-ai-user-guide.html

# Lepide AI User Guide
## On this page
- 1. Introduction
- 2. Use Case Example
- 3. How to Use Lepide AI for Alerts Live feed
## 1. Introduction
This guide is an introduction to Lepide AI which forms part of the Lepide Web Console. Lepide AI is an AI tool which offers quick, concise summaries of security reports so you can extract key insights in seconds. Investigating and responding to security threats can then be done in an efficient and timely way to mitigate risk and meet compliance regulations.
Lepide AI uses the Azure AI model. Versions gpt-turbo-35 and gpt-4o are supported but we recommend using gpt-4o as it will have more updates applied.
It is important to note that data from SQL is not shared with the Azure Model and we just provide a schema and get the query from the model. Our console runs the query in our database and produces a summarized output.
## 2. Use Case Example
The following is an example use case to illustrate how Lepide AI can be used.
As a user I want to see all changes done by Neal Gamby in all added file servers with deletions and permission changes events for the last 30 days.
### 2.1 Without Using Lepide AI
Without using Lepide AI, the user can go to a File Server predefined report or the All Environment Changes Report, apply the necessary filters and generate the report. They can then check the records and export the report into CSV format.
### 2.2 How Lepide AI helps with this Use Case
The user can input a statement using natural human language for example:
‘What are the changes done by BA in file server last month’.
The following dialog box will be displayed:
Lepide AI Query
- The View Report button will redirect the user to the All Environment Changes Report and apply all respective filters and auto generate the report as well.
- The Download button will download all the records in CSV format directly from here. There is no need to go to the report and generate it to export the records.
NOTE: All users will have different writing skills and different expectations as to the result they will receive when using Lepide AI. So, there could be the possibility that some statements don’t work, and this is to be expected. However, as the tool is used more, users will become more familiar with it will gain a better understanding about the best ways to work with it.
## 3. How to Use Lepide AI for Alerts Live feed
This example illustrates how users can leverage Lepide AI to perform actions on Livefeed alerts.
As a user, I want to act on any alert in the Livefeed, such as disabling the alert.
### 3.1 Without Using Lepide AI
Without using Lepide AI, users can navigate to the alert’s edit section, where they can disable the alert or modify its settings.
### 3.2 How Lepide AI helps with this Use Case
Users can view alerts in the Lepide AI feed. Each alert provides three available actions:
- Disable Alert
- View Report
- Tune Alert Settings
Alert Feed
- Selecting Disable Alert prompts the user for confirmation. Once confirmed, the alert is disabled.
Disable Alert
- View Report redirects the user to the AllEnvironment Cha nges report, automatically applying the relevant filters and generating the report.
View Report
- Tune Alert Settings prompts the user for confirmation and once confirmed, redirects the user to the alert edit section.
Tune Alert Settings
## More in Using the Platform
- Web Console User Guide
- e Discovery User Guide
- Using Lepide Reports
- Upgrading and Reinstalling the Lepide Data Security Platform
- How to Configure Threat Detection Workflows
- How to Report on Stale Data
- How to Secure Copilot using Lepide
- How to Compare Group Policies

---

PAGE: Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
FILE: kb-lepide-alert-emails-not-sending-due-to-sender-email-misconfiguration.html

# Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
## On this page
- 1. Issue Summary
- 2. Observations
- 3. Root Cause
- 4. Steps Followed
- 5. Resolution
- 6. Prevention
Category | Email Alerts / SMTP Configuration
Affected Area | Change Alerts / Scheduled Reports
## 1. Issue Summary
Lepide alerts and scheduled reports were configured in the system, but emails were not being delivered to the intended recipients. The alerts appeared to be set up correctly in the Lepide console, but no emails were arriving in the mailbox.
## 2. Observations
- Alerts are visible in the Lepide console under Change Alerts.
- Scheduled reports show as configured, but recipients report never receiving them.
- No error messages visible to the end user at first glance.
## 3. Root Cause
The sender email address configured in the Lepide alert settings was a placeholder or nonexistent email address (e.g., lepide@domain.com or noreply@domain.com). This address had no actual send permissions in the mail environment, causing all outbound alert emails to silently fail.
Note: In many organizations, no-reply or placeholder addresses are created as aliases without mailbox send permissions. Lepide requires a real, functional sender account to successfully relay alert emails.
## 4. Steps Followed
### Step 1 – Identify the Faulty Email Configuration
- Settings > Message Delivery Settings
- Review the sender email address configured in the existing profile(s).
### Step 2 – Run a Test Email
- Click the Test Email button within the message delivery profile to confirm whether the current configuration can send emails.
- If the test email is not received or an error is shown, the sender account is the likely cause.
### Step 3 – Remove the Faulty Profile
- Delete the old broken email delivery profile to avoid confusion and ensure only working profile is in use.
### Step 4 – Add a New Working Email Account
- Enter the correct SMTP server address.
- Enter the correct SMTP port (typically 25, 587, or 465).
- Enter the real sender email address with send permissions.
- Enter the recipient email address or distribution group.
Add Email Account
### Step 5 – Send a Test Email
- Click Test Email to verify the new configuration is working. Confirm the test email is received in the recipient inbox.
### Step 6 – Update All Existing Alerts to Use the New Profile
- Go to the Alerting section in the Lepide console and review each existing alert. Ensure all alerts are using the correct, working email delivery profile. Some alerts may still reference the old broken profile.
### Step 7 – Verify via Failed Reports Log
- Change Alerts > Failed Reports
- The Subject column will show exactly which report failed and when. Cross-check with the alert configuration to ensure the correct email profile is now assigned.
## 5. Resolution
- Replacing the non-functional placeholder sender email with a real, permissioned sender account resolved the issue. All test emails were confirmed delivered. Alerts began sending successfully after the configuration update.
## 6. Prevention
- Always use a real, functional email account as the sender in Lepide email delivery settings.
- Periodically check the Failed Reports section to catch any silently failing alerts early.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module
- File Server Auditing – Data Flow to Lepide

---

PAGE: Lepide Alerts Sending Inconsistently
FILE: kb-lepide-alerts-sending-inconsistently.html

# Lepide Alerts Sending Inconsistently
## On this page
- Lepide Alerts Sending Inconsistently - Thresholds Set Too High
- Issue Summary
- Observation
- Root Cause
- How to Troubleshoot
- Resolution - Correct the Alert Thresholds
- Status
## Lepide Alerts Sending Inconsistently - Thresholds Set Too High
## Issue Summary
Lepide alerts are sending inconsistently — sometimes alert emails arrive as expected, and other times they do not, even when the relevant activity is happening in the environment. The alert configuration appears correct and the email delivery profile is working. Restarting services does not resolve the issue. An occasional server reboot may temporarily restore alerts, but they stop again shortly after.
## Observation
Customer reported that alerts were arriving sometimes but not consistently — for example, a few brute force or mass copy alerts would come in during the morning but then stop for the rest of the day despite continued activity in the environment. This pattern is the key indicator that the issue is threshold-related and not an email delivery or connectivity failure.
If alerts were completely broken, no emails would arrive at all. The inconsistent pattern, where some were arriving but most not, almost always points to alert thresholds being set too high for the actual activity volume in the environment.
## Root Cause
Each Lepide alert has a configured threshold — for example, 'trigger alert if X events happen within Y minutes'. If this threshold is set too high, the alert will only fire on rare occasions when that exact volume of events occurs in the defined time window. For most normal activity periods, the threshold is never reached, so no alert is sent.
In this case, the Mass Delete Behavior alert threshold had been changed to 2000 events in 3 minutes which is an extremely high value that would almost never be reached in normal usage. This meant the alert was technically working but only firing in rare circumstances, giving the impression that alerts were unreliable or broken.
## How to Troubleshoot
- In the Lepide console, go to Change Alerts
- Click the pencil/edit icon on the affected alert
- Check the threshold values — note the number of events and the time window configured
- Compare the threshold against realistic activity levels in the environment. For example, a Mass Delete threshold of 2000 events in 3 minutes would require 2000 files to be deleted in 3 minutes which is unlikely in most environments
- If the threshold is unrealistically high, this is the root cause
As a quick test: set the threshold temporarily to a very low value (e.g. 2 events in 5 minutes) and trigger the activity manually. If an alert email is received, the threshold was the issue and needs to be set to a realistic operational value.
## Resolution - Correct the Alert Thresholds
After correcting the thresholds, alerts fire consistently whenever the configured activity threshold is genuinely reached.
## Status
Resolved - Correcting the alert thresholds to realistic values restored consistent alert delivery. Test alerts confirmed received immediately after the fix.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: Lepide Auditor for Microsoft 365 Copilot vs Microsoft Purview Detailed Feature Comparison
FILE: kb-lepide-auditor-for-microsoft-365-copilot-vs-microsoft-purview-detailed-feature-comparison.html

# Lepide Auditor for Microsoft 365 Copilot vs Microsoft Purview Detailed Feature Comparison
## On this page
- 1. Executive summary
- 2. Feature-by-feature comparison
- 3. Copilot-specific Lepide reports
- 4. Microsoft Purview capabilities beyond basic auditing
- 5. Comparative security scenarios
- 6. Collection architecture and operational implications
- 7. Retention and licensing comparison
- 8. Where Lepide offers differentiated customer value
- 9. Product strategy / verification points
- 10. Overall assessment
- Primary references
Detailed feature comparison | Customer and technical evaluation | 19 November 2026
Scope: Lepide Auditor together with relevant Lepide Trust / Identify functionality, versus Microsoft Purview capabilities for Microsoft 365 Copilot. Product capabilities and entitlements can vary by release, license and configuration.
## 1. Executive summary
Lepide provides dedicated Copilot activity and sensitive-data access reporting, with a broader data security context through its permission, classification, identity and hybrid-workload capabilities. Microsoft Purview provides native Microsoft compliance and security controls, including Copilot auditing, AI interaction investigation, Data Loss Prevention (DLP), eDiscovery, retention and insider risk workflows.
The products overlap in visibility and investigation, but are not interchangeable. Lepide is best positioned as a complementary security intelligence layer across supported environments rather than as a replacement for every Purview enforcement or compliance component.
## 2. Feature-by-feature comparison
Capability | Lepide Auditor / Trust | Microsoft Purview
Copilot user activity | Dedicated activity and usage reports | Native Copilot audit events
User and timestamps | Available in supported reports | Available in audit records
Prompt/query visibility | All Copilot Searches; conversation-linked data | DSPM for AI and eDiscovery; audit metadata
Copilot response visibility | Chat View for supported captured interactions | DSPM for AI / eDiscovery for supported content
Files referenced by Copilot | Sensitive Data Accessed by Copilot report | Referenced resources in audit and DSPM
Sensitive data discovery | Classification and sensitive-data reporting | Sensitive information types, classifiers, labels
Sensitivity label change tracking | Dedicated report | Native label and audit monitoring
Copilot licenses and access | Copilot Access and Copilot Access Changed reports | Native administration and audit information
Inactive Copilot users | Dedicated Trust report | Can require combined native reporting
High-risk query alerts | Keyword-based Copilot alert documented | Policy-based alerting / risk workflows
DLP enforcement for Copilot | Not established in Copilot audit documentation | Native supported controls subject to policy and license
Block processing of protected content | Not established as a native audit function | Supported for eligible Copilot DLP configurations
eDiscovery and legal hold | Equivalent Copilot-native feature not established | Native eDiscovery / preservation tools
Insider risk management | Related security monitoring across Lepide platform | Dedicated Insider Risk Management
Cross-platform auditing | Supported on-premises and cloud workloads | Strong native Microsoft integration
Audit retention | Depends on Lepide deployment settings | Standard and Premium retention tiers
Important: A Copilot audit event is not inherently a full transcript. For Purview, prompt and response content is viewed through supported AI investigation or eDiscovery capabilities; in Lepide, availability depends on collected interactions and Chat View coverage.
## 3. Copilot-specific Lepide reports
Module | Report | Information offered
Auditor | Sensitive Data Accessed by Copilot | User, file/URL, sensitivity label, query and time for supported interaction records
Auditor | Sensitivity Label Changes | Previous/current labels, file, user, operation and time
Auditor | Copilot Usage Comparison | Comparison of users’ Copilot activity
Trust | Copilot Access | Users, licenses/access and relevant activity
Trust | Copilot Access Changed | Changes in access or license information
Trust | Inactive Users with Copilot Access | Inactivity combined with ongoing Copilot access
Trust | All Copilot Searches | User, email, search query and timestamp
Associated experiences include Copilot dashboard reporting, Chat View for supported records, and configurable high-risk Copilot query alerts. Coverage needs to be verified in the customer’s deployed Lepide version.
## 4. Microsoft Purview capabilities beyond basic auditing
Purview Audit: Records AI and Copilot activity metadata, including users, operation details and referenced resources.
DSPM for AI: Provides AI-related data security posture insights and investigation workflows.
Data Loss Prevention: Can restrict eligible Copilot processing of protected labeled content and certain prompts containing sensitive information types.
eDiscovery and retention: Supports compliance search, preservation and investigation of supported Copilot interaction content.
Insider Risk Management: Offers dedicated policy-driven insider-risk detection and investigation.
Licensing matters: availability of the listed Purview components differs by Microsoft subscription, add-on and feature rollout stage.
## 5. Comparative security scenarios
### Scenario A — Executive salary spreadsheet
An employee asks Copilot to summarize confidential compensation records. Lepide can help investigate the query, associated sensitive files, labels and user activity where captured, then assess related permissions through the wider platform. Purview can investigate supported activity and can also enforce eligible DLP restrictions to stop Copilot from processing protected content.
### Scenario B — SSN entered in a Copilot prompt
Lepide supports high-risk keyword alerting and query investigation for supported records. Purview supports sensitive-information matching and native Copilot DLP enforcement in eligible configurations, including features whose availability may be preview or rollout-dependent. Do not claim equivalent inline blocking for Lepide Copilot auditing without independent product verification.
### Scenario C — Excessive SharePoint permissions
Lepide can correlate Copilot concerns with data classification and wider effective-permission investigation. Purview can apply native protection and AI posture controls. Neither platform should be assumed to revoke all excessive permissions automatically in every configuration.
## 6. Collection architecture and operational implications
Lepide has documented Microsoft Graph enterprise Copilot interaction history collection, including use of a /beta/copilot/users/{userId}/interactionHistory/getAllEnterpriseInteractions endpoint in an October 2026 knowledge-base article, together with applicable Microsoft 365 Copilot service-plan prerequisites. Confirm which API version is in the actual installed release.
Microsoft Purview collects and exposes Copilot events through Microsoft-native auditing and AI security/compliance services. Differences in API availability, licensing, collection windows and service coverage may produce differences between the two systems’ results.
## 7. Retention and licensing comparison
Area | Lepide | Microsoft Purview
Collection entitlements | Lepide configuration and applicable Microsoft API licensing | Eligible Microsoft licenses and audit settings
Retention | Depends on Lepide storage/policy configuration | Audit Standard generally 180 days; eligible Premium longer
Extended audit retention | Must validate Lepide operational configuration | Eligible one-year and add-on ten-year options
Advanced protection | Separate products / workflows may apply | Purview DLP / advanced compliance entitlements may apply
Caution: Audit-record retention, Copilot prompt/response-content retention, and legal-hold preservation are different controls and should not be conflated.
## 8. Where Lepide offers differentiated customer value
- Dedicated Copilot reports for security operations and recurring investigation.
- Sensitive-data and label-change context alongside user actions.
- Permission and identity risk analysis across supported workloads.
- Unified investigation possibilities across hybrid Microsoft and non-Microsoft data environments supported by Lepide.
- Ability to complement existing Purview investments rather than duplicate every compliance feature.
## 9. Product strategy / verification points
- Validate interaction coverage across Copilot surfaces, agents, prompts, responses, attachments and referenced files.
- Confirm retention, delayed-event handling, API permissions, health monitoring, and required license plans.
- Compare supported conversation-content availability against Purview DSPM for AI / eDiscovery.
- Verify what Lepide protection and remediation actions are available in the proposed release.
- Do not imply that Copilot auditing alone provides native DLP enforcement, legal hold or Purview-equivalent insider risk controls.
## 10. Overall assessment
Lepide and Purview both contribute to Copilot oversight. Purview is strongest where native Microsoft policy enforcement, compliance investigation and retention are required. Lepide creates value through its purpose-built Copilot reports and the broader context of sensitive data, user access, permissions and hybrid security events. In customer discussions, present the two as complementary controls with independently verified implementation scope.
## Primary references
Lepide — How to Secure Copilot — https://www.lepide.com/knowledgebase/?page_id=4065460226&slug=how-to-secure-copilot-using-lepide
Lepide — Microsoft 365 Copilot activities not visible — https://www.lepide.com/knowledgebase/?page_id=4228382739&slug=microsoft-365-copilot-activities-not-visible-in-lepide
Microsoft — Purview for Microsoft 365 Copilot — https://learn.microsoft.com/en-us/purview/ai-m365-copilot
Microsoft — Audit for Copilot — https://learn.microsoft.com/en-us/purview/audit-copilot
Microsoft — DLP for Copilot — https://learn.microsoft.com/en-us/purview/dlp-microsoft365-copilot-location-learn-about
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: Lepide Data Security Platform Freezing Frequently
FILE: kb-lepide-data-security-platform-freezing-frequently.html

# Lepide Data Security Platform Freezing Frequently
Issue:
The Lepide Data Security Platform is getting frozen repeatedly or becoming unresponsive during usage.
Cause:
This issue may occur due to continuous generation of Lepide AI alert logs , which can accumulate over time and impact application performance, leading to freezing.
Resolution:
Please follow the steps below to resolve the issue:
Step 1: Delete Existing Alert Data Logs
- Delete all files in the Data folder permanently.
- Delete all files in the LepideAIData folder permanently.
Step 2: Disable Alerts from Web Console
- Open the Lepide Web Console using the Super Admin account.
- Navigate to the Detects section.
- Click on the Edit icon from the Actions column.
- Change the Status to Disabled .
- Repeat the above step for all alerts.
- Log out of the Web Console.
Step 3: Restart the Application
- Restart the Lepide Data Security Platform .
Result:
After completing the above steps, the application performance should improve, and the freezing issue should be resolved.
Additional Notes:
- These steps help in clearing excessive Lepide AI logs that may cause the application to freeze.
- Disabling alerts prevents unnecessary log generation in the future.
- You may enable only the Failed Logon alert to monitor specific users generating high failed login attempts.
Recommendation:
Please monitor the application performance for 1–2 days after completing the steps.
If the issue persists, kindly reach out to support for further investigation.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module
- File Server Auditing – Data Flow to Lepide

---

PAGE: Lepide Protect
FILE: kb-lepide-protect.html

# Lepide Protect
## On this page
- Contents
- 1. Installing Lepide Protect
- 2 Team Management
- 3. Policy Management
- 4. Protect Dashboard
- 5. Additional Features that Enhance Permission Management
## Contents
## 1. Installing Lepide Protect
### 1.1 Requirements and Prerequisites
Before you start using Lepide Protect, you need to ensure that you meet the following requirements:
- File Server Configuration: Ensure the file servers are properly configured within the system. This is essential for managing permissions effectively in the domain you are setting up for permission management.
NOTE: Lepide Protect works for Windows File Server only. WinRM service should be running on both Lepide Server and File Server. This service needs to be started manually if not already running. This command must be executed in PowerShell or Command Prompt (Run as Administrator) on LDSP Host (Server Machine).
Option1 - To establish trust with all servers in the domain:
winrm set winrm/config/client @{TrustedHosts="*"}
Option2 - To establish trust with a specific server only (recommended for security):
winrm set winrm/config/client @{TrustedHosts="192.168.1X.1XX"}
Note : If TrustedHosts is not configured correctly, WinRM-based operations may fail during policy execution or remote scanning
This policy must be enabled via Group Policy Editor on the target machine.
Navigate to:- Computer Configuration > Administrative Templates > Windows Components > Windows Remote Shell > Allow Remote Shell Access
Set the policy to:- Enabled
Note : Ensure the target server is configured to accept a PowerShell connection from the Lepide server. If this is not configured, the policy execution will fail.
- Successfully Scanned Dataset under CPA: Run a comprehensive scan using the Current Permission Analysis (CPA) feature to identify excessive permissions and populate the dataset with actionable insights.
- CPA User Privilege: The user running policies in CPA must be a Domain Administrator OR should have privileges to read and change permissions of folders included in policy . This user will be responsible for applying the denial of excessive permissions.
- Domain : The domain which is used to set up the CPA Dataset Scan should be the same as the one used to configure Lepide Protect to get the scanned folders.
### 1.2 Super Admin Privileges
Lepide Protect requires that a single administrator with Super Admin Privileges is assigned to oversee and manage permissions for each domain.
This approach ensures:
- Clear Accountability : One designated admin is responsible for all permissions management
- Streamlined Operations : This simplifies the process by avoiding overlapping roles and duplication
- Consistent Policy Application : It ensures all policies are uniformly implemented across the domain
To assign this user:
- From the Web Console Home screen, choose the Settings icon
- The Admin Console screen is displayed:
Admin Console
- Scroll down the Categories section and click on Lepide Protect
The Configure Super Admin Privilege screen will be displayed:
Configure Super Admin Privilege
- Select Super Admin Privileges. This will display a list of all Super Admins configured in the main console.
- Select the single user who will have sole responsibility for setting permissions for a domain. This designated admin user will have the authority to oversee and control domain permissions.
- Click Apply
This feature eliminates confusion, enhances operational efficiency, and ensures effective permission management.
NOTE: The single user with responsibility for setting permissions for a domain can delegate permissions to specified managers and this will be explained in Section 3.2 of this document
### 1.3 Email Configuration
The Email Id needs to be configured to provide sender email details. Emails will be sent to notify users of changes to permissions.
Email Configuration
- Check the Multi-Factor Authentication box if required
- Display Name
- Sender’s Email Id
- Server Name/IP
- Port
- Check the Requires authentication box if required
- Logon Name
- Password
- Check the Requires a secure connection (SSL) if required
- Select Send a Test Email to check that all the settings have been added correctly
- Click Save when finished
### 1.4 Configuration Capabilities
Lepide Protect is designed to meet the needs of modern businesses by offering three easy-to-use configuration methods for integrating users into the system:
- HRMS (Human Resource Management System) Integration: Lepide Protect supports HRMS platforms like Zoho and Workable which will fetch hierarchical user data directly from these systems. This data is then compared with records in Active Directory (AD) to create an accurate hierarchy, from super admins to employees. Once synchronized, the user data is uploaded into team management automatically.
HRMS integration is fully customizable. To add an HRMS platform that isn’t currently supported, please refer to the Lepide Support Team for assistance.
- Active Directory Integration: By validating domain credentials, Lepide Protect accesses and syncs user hierarchies from Active Directory. This ensures that your organizational structure in AD is accurately reflected within the Lepide Protect Team Management Module.
- CSV-Based Customization: For organizations that need more flexibility, Lepide Protect allows importing customized user data through CSV files. This feature enables you to define fields like managers, departments, and job titles, ensuring the system adapts to your unique team structure.
#### 1.4.1 Steps to Configure Capabilities for HRMS
- Select Lepide Protect
- Select HRMS
- Select the HRMS system required and follow the steps for setup
NOTE: Only one configuration method can be used at a time. This ensures smooth operation and avoids any conflicts or data overlap during synchronization.
Configure Team Members: HRMS
HRMS with Help Instructions
#### 1.4.2 Steps to Configure Capabilities for CSV
- Select CSV
- Select the CSV file and follow the steps for setup. The steps will be similar to the Active Directory setup shown in the following section.
Configure Team Members: CSV
#### 1.4.3 Steps to Configure Capabilities for Active Directory
- Select Active Directory
- The Active Directory screen will be displayed:
Add Active Directory
- Click the Add Active Directory button
Adding Active Directory will integrate the Active Directory users with Lepide Protect to allow us to allocate the permissions for the files and folders
Active Directory Details
- Domain Name/IP address
- User Name – note: this should be the SAM account name
- Click Next
All the AD users will now be integrated into Lepide Protect and displayed in the integration page:
Integration Page
- The Integration Page displays the Display Name, sAMAccount Name, Email and Manager for each user.
- The Email address and Manager name can be edited on this page if required. When editing the Manager name, it is better to use their sAMAccount Name rather than the Display Name as this will always be unique.
NOTE: If either the email address or Manager name are changed within Lepide Protect, this will not be updated in Active Directory. It is only used for Lepide Protect.
The following dialog box will be displayed if duplicate emails are found:
Duplicate Emails Found
- Click either Proceed Anyway or Go Back and Edit to continue
The following dialog box will be displayed:
Ready to Sync Users Message
- This gives you the option to download user details to a CSV file. With a large number of users, this can make it much easier to filter, sort and edit the user details.
- If this option is selected, the changes can be made in the CSV file and then this CSV file can be uploaded here with the updated details using the Upload button:
- Clicking the Upload button will display a list of CSV files. Select the required file and click Open
- Click Download User details (CSV) if required or check the Continue without uploading CSV file
- Click OK
Scan Settings
The Scan Settings page is displayed:
- This page allows you to sync the configuration setup for team management which means it will retrieve information from AD and display the users and managers as a hierarchical structure to make it easier to see who manages who.
Select Sync Now to start scanning now
Select Schedule Sync to specify a schedule to regularly sync this information
NOTE: Note that any changes in Active Directory will be highlighted during the scan and you can choose whether to accept these changes or ignore them
- Once any changes are verified, click Finish to update Lepide Protect
#### 1.4.4 Updating Details Manually
If a change needs to be made to Lepide Protect before the next scheduled scan, the changes can be made in the Integration Page and then the Sync Now option can be selected to update Lepide Protect.
## 2 Team Management
The Team Management Wizard simplifies the process for Super Admins to manage user hierarchies configured through the Permission Management Module. It provides a clear view of the organizational structure and supports the following key activities:
User Enrolment:
- User enrolment allows the Super Admin to delegate responsibility for permissions management to the specified manager of their team. This means that the manager, who will know the roles and requirements of their team, can allocate permissions accordingly.
- Enabling access in this way to managers affects Lepide Protect features only , without affecting console-wide privileges
Action Management: Allow managers to execute assigned policies and receive email notifications for updates and actions.
User Un-enrolment: Unassigned roles and remove users from the ability to run policies
This streamlined approach ensures managers and team members have the tools they need to maintain proper access control efficiently.
- Hover over Lepide Protect and the following menu options are displayed:
Lepide Protect Menu Options
- Select Team Management
The team management screen is displayed:
Team Management
This screen shows the single Super User responsible for all permissions management at the top of the hierarchy. Below this are the managers of the different teams and individual users. Click the ‘+’ icon next to the manager to expand the team and view the team members. There could be further managers within these groups which can be expanded and viewed in a similar way.
The Team Management screen has the following options:
The icons next to the Manager name represent the following:
### 2.1 Action
The Apply Least Privilege action will be applied when a scan is run
### 2.2 Enroll
Enrolling a Team Manager means that permissions management has been delegated to them for their particular team. Once enrolment has been selected, the relevant manager will receive an email to inform them that they now have authority to log into Lepide Protect and manage permissions for their team members.
- To enroll a Team Manager, check the Enroll box
To see the managers who have been enrolled, select Role Management and the Role column will show their user role and their Lepide Protect role will be shown next to this:
Role Management
- In the example above, Arjun has a Role of Data Viewer which can be switched to Admin if required. The other role is Protect Manager for Lepide Protect which cannot be changed here and so is disabled.
### 2.3 Exclude a Team or a User
To exclude a Team or a User from having a policy applied to them, check the Exclude box next to the Team or User. This provides an easy way to specify any teams or users that you want to exclude from a particular policy. Once the policy has been configured, the Exclude box can be unchecked.
To exclude a team or user:
- Check the box in the Exclude column for the relevant user or team
- The user or team will be excluded temporarily from Policy Management
- When a user or team has been excluded there will be a green icon showing this. Clicking the icon will display a list of those Excluded:
Team Management Showing Excluded Icon
- Check the box again to remove the Exclude option and the user or team will be included again
## 3. Policy Management
The Policy Management module in Lepide Protect provides a comprehensive set of tools to manage user permissions effectively. It enables you to create, execute, and manage policies across users while ensuring data integrity and compliance.
Note: Before Policy Management can be configured, the users need to have been configured as described previously in this document. Also a File Server scan needs to have been configured for auditing and a File Server scan needs to have been run.
- Select Policy Management The Policy Management screen is displayed:
Policy Management
Lepide Protect allows you to create customized policies for specific actions. The process includes:
- Selecting the target users enrolled in team management
- Defining the policy name, action type, and timeframe for capturing excessive permissions
- Choosing the file server and folder sections fetched from the CPA scan from the legacy console
### 3.1 To Create a New Policy
- Click Create Policy
The Create Policy screen is displayed:
Create Policy
- Enter a Policy Name and optional Description
- Select Criteria
Criteria
- Members are those directly reporting to the manager
- Managers are all designated managers
- Whole Hierarchy applies to everyone below the current manager
- Select the Period of Action This refers to the number of days of inactivity to decide whether permissions should be removed. The default and recommended number for this is 30 days.
The list of servers and folders is displayed:
Add Shares
- Select the shares as required by checking the relevant box(es)
- Policies can be executed manually via the Start Scan feature or scheduled for automatic execution (weekly or monthly).
Scan Options
- Click Finish
The Policy will be displayed in the Policy Management page:
Policy Scan in Progress
Policy Scan Complete
- Here the Policy Status shows that the scan is complete.
### 3.2 Failed Reports
- If a policy fails or partially executes for specific users, a detailed report is generated. This includes:
- The reason for the failure.
- The exact file path or action that caused the issue
Notification of Action Failed
- The failed report is available by clicking the icon and choosing Failed Report from the menu.
Failed Report Option
### 3.3 Edit Policy
Easily modify the options selected during the policy creation process, allowing you to update user lists, actions, or schedules as required.
- Click the and select Edit from the menu:
Action Menu
### 3.4 Remove Policy
- To remove a policy that is no longer needed, select Remove from the Action menu.
Remove Policy
### 3.5 Restore Policy
Every successful policy execution generates a backup of the changes made by the policy automation. This ensures you can easily restore any changes using the backup.
- Minimum: 2 backups
- Default: 5 backups
- Maximum: 12 backups
To restore a Policy select Restore from the Action menu:
The following message will be displayed:
Restore a Previous Policy
- Select a backup by date and click Restore
- Please refer to the Policy Restoration Mechanism Section for full details on how this works.
## 4. Protect Dashboard
The Protect Dashboard serves as your central command center for permission management, offering real-time insights through six powerful graphs. Each visualization helps you make informed decisions about your organization's security posture.
- To view the Protect Dashboard, from the Dashboards page select Protect
### 4.1 Least Privileges by Shared Folder across File Server
This dynamic graph provides a comprehensive view of permission distribution:
- Upper Line: Shows total permissions before policy implementation
- Lower Line with Red Ticks: Displays permissions removed through automation
- Interactive Features: Click any file server to drill down into specific folders
- Use Case: Identify high-risk folders with excessive permissions to prioritize your security efforts
- Business Value: Target your permission cleanup efforts where they matter most
- Best Practice: Review weekly to track permission reduction progress
Least Privileges by Shared Folder across File Server
### 4.2 Top Users with Least Privileges on Each File Server
This crucial visualization highlights permission hotspots by user:
- Red Ticks: Indicate excessive permissions per user
- Interactive Elements: Click data points to see detailed user permission breakdowns
- Sorting: Users ranked by number of excessive permissions
- Use Case: Identify users who need immediate permission review
- Action Items: Create targeted policies for users with high red tick counts
- Risk Mitigation: Focus on users with the most significant security impact
Top Users with Least Privileges on Each File Server
### 4.3 Comprehensive Policy Overview
Track your policy implementation success with this detailed graph:
- Policy Status: View created, pending, and executed policies
- Execution Tracking: Monitor policy completion rates
- Success Metrics: Track policy effectiveness over time
- Resource Planning: Optimize policy creation and execution schedules
Comprehensive Policy Overview
### 4.4 Folder Risk Reduction by Policy Action
Monitor the impact of your security measures over time:
- Three-Month Timeline: Track risk reduction trends
- User Impact: See how many users are affected by each policy
- Action Types: Break down different types of permission changes
- Progress Tracking: Measure risk reduction effectiveness
- ROI Visualization: Demonstrate security improvement value
- Compliance Monitoring: Track progress toward security goals
Folder Risk Reduction by Policy Action
### 4.5 Stale Users across File Server
Identify and manage inactive user accounts efficiently:
- Active Directory Status: Track user activity states
- Server Distribution: See stale user concentration by server
- Risk Assessment: Identify potential security vulnerabilities
- Clean-up Opportunities: Find quick wins for permission removal
- Trend Analysis: Monitor stale user accumulation over time
- Action Planning: Prioritize user account clean-up efforts
Stale Users across File Server
### 4.6 Team Management Insights
Get a clear picture of your team's permission management structure:
- User Status: Track configured, enrolled, and excluded users
- Team Structure: Visualize organizational hierarchy
- Enrolment Trends: Monitor team participation rates
- Coverage Analysis: Identify gaps in team enrolment
- Management Efficiency: Optimize team structure and roles
Team Management Insights
## 5. Additional Features that Enhance Permission Management
Lepide Protect offers several features to streamline and improve the efficiency of permission management:
In-App Notifications: Stay updated on all important actions and events directly within the app. Real-time notifications ensure you never miss critical updates or changes.
Lepide Protect Dashboard
- Email Notification: Receive detailed email alerts for important actions, policy executions, or failed reports. This feature keeps users informed, even when they are away from the app.
- Default Policy: The Default Policy is a pre-configured policy designed to simplify your initial setup. It provides a baseline for removing excessive permissions while still allowing customization to suit your specific needs.
### 5.1 Key Features
- Automated User Addition: When a scheduled configuration is run, newly added users from Active Directory (AD) or HRMS are automatically included in the default policy.
- One-Click Update: A single click on the Update button from the configuration page ensures that these new users are seamlessly added to the policy, streamlining the process and saving time.
The Default Policy ensures efficient permission management right from the start and adapts to changes in user data with minimal effort
Scheduling of Configurations: Automate configuration tasks by scheduling configurations. Set specific times for scans or policy executions to minimize manual intervention and ensure consistent results.
### 5.2 Policy Restoration Functionality
#### 5.2.1 Overview
Policy Restoration enables users to revert folder permission changes to a previously executed policy. Each time a policy is executed, a backup is created that records only the changes (users affected) on that specific run. Restoring to any previous backup removes all changes made on and after that backup, resetting the policy to its prior state.
#### 5.2.2 Restoration Behavior
- Each backup captures the delta — i.e., only the users whose permissions were modified in that execution.
- When restoring to a selected backup (e.g., Day N), the system removes all user permission changes applied on Day N and after.
- The result is a rollback to the exact state that existed before Day N.
Example:
Execution Day | Users Denied That Day
Day 1 | User1, User2
Day 2 | User3
Day 3 | User4
Day 4 | User5
Day 5 | User6
- Remove permissions for User3 (Day 2), User4 (Day 3), User5 (Day 4), and User6 (Day 5)
- Revert the policy state to only User1 and User2 as denied (from Day 1)
Key Functional Rules
- Delta-based execution: Each backup holds only the users affected during that specific execution
- Subtractive restoration: Restoration removes all users added in and after the selected backup day
- Non-cumulative: Backups are not merged or overlaid. Only the state prior to the selected backup is restored
- Restoration is final: Once restored, the current state is locked and shown as the active state until another backup is applied
Backup Management Policy
Parameter | Value
Maximum Backups | 12 backups per policy execution history
Default Backups | 5 backups retained by default
Minimum Backups | 2 backups retained at all times (system-enforced)
Retention Strategy | On exceeding 12, the oldest non-default backup is automatically removed
Backup Lifecycle | All backups are time-stamped and persist until pruned by retention rules
Restore Behavior | Restoring a backup does not delete it; the restored state becomes inactive for further restoration
Functional Capabilities
- Jump Restoration: Users can restore to any backup, regardless of order — including older or newer backups.
- Flexible Rollback: Supports both backward and forward restoration based on available backups.
- Audit Traceability: Each backup clearly shows which users were denied in that run for auditing and review.
- Backup Deactivation : Once restored, the same backup cannot be restored again unless re-executed.
Summary The Policy Restoration feature offers precise rollback control for permission states, maintaining operational integrity and compliance. It is designed to be predictable, traceable, and adaptable to administrative workflows that require accurate undoing of permission changes.

---

PAGE: Lepide Users Unable to Log In to the Web Console after Domain Change
FILE: kb-lepide-users-unable-to-log-in-to-the-web-console-after-domain-change.html

# Lepide Users Unable to Log In to the Web Console after Domain Change
## On this page
- Issue Summary
- Observations
- Root Cause
- Steps Followed:
- Recommended Long-Term Configuration
- Resolution
- Prevention
Version | 26.1
Product | Lepide – Web Console
Category | User Management / Domain Configuration
Affected Area | Web Console Login / Role Management
Status | Resolved
## Issue Summary
After a server migration or upgrade, users were unable to log in to the Lepide web console. When an admin attempted to remove and re-add the affected user accounts, the accounts could not be found using the user search function within Lepide. Only service accounts appeared in search results.
## Observations
- Users get an authentication error when trying to log in to the Lepide web console.
- Admin removes the affected user account from Lepide to re-add it, but cannot find it in the search.
- The user search in Lepide only returns service accounts, not regular user accounts.
- The issue affects multiple users, not just one individual account.
- The Lepide main console works fine; only web console login is affected.
## Root Cause
User accounts existed under a secondary or updated domain (for example cityofnorthport.onmicrosoft.com or an updated on-prem domain suffix) that had not been registered in Lepide's domain configuration. Lepide was only aware of the original domain and therefore could not resolve or display users from the new/additional domain in the user search.
Note: This commonly occurs after an organization migrates to a hybrid AD setup, renames a domain, or adds a new UPN suffix. If the new domain is not added to Lepide, users under that domain become invisible to the system.
## Steps Followed:
### Step 1 – Confirm the Affected User's Domain
Identify which domain the affected user accounts belong to. This can be done by checking Active Directory Users and Computers or the Azure Entra portal. Note the full domain name (for example cityofnorthport.onmicrosoft.com or northportfl.gov).
### Step 2 – Open Manage Domains in Web Cnsole
In the Lepide console, navigate to:
• Settings > Configuration > Manage Domains
Review the list of currently registered domains. Confirm the domain of the affected users is missing from this list.
### Step 3 – Add the Missing Domain
Click Add Domain and fill in the following details:
- Domain Name: Enter the full domain name (for example cityofnorthport.onmicrosoft.com)
- Domain Controller IP: Enter the IP address of the domain controller for this domain
- Service Account: Enter the Lepide service account credentials (for example SVC_Lepide@domain)
- Password: Enter the service account password
### Step 4 – Search for the Affected User
After successfully adding the new domain, go to:
• Settings > Role Management > Browse Users
Search for the affected user by name. The user should now appear in the search results under the newly added domain (Select Domain from Drop Down menu)
### Step 5 – Re-Add the User and Assign a Role
Select the user from the search results and assign the appropriate role (e.g., Administrator or Viewer). Click Save to apply the changes.
### Step 6 – Verify Login
Ask the affected user to attempt to log in to the Lepide web console again. Login should now succeed without errors.
### Step 7 – Re-Add Other Affected Users
If multiple users are affected, repeat Steps 4 and 5 for each user. All users whose accounts exist under the newly added domain will need to be re-added in Lepide.
## Recommended Long-Term Configuration
To simplify future user access management, Lepide supports an AD Group-based access model for the web console:
- An AD group (e.g - Lepide Web Access) can created in Active Directory during Lepide setup.
- Adding users to this AD group in Active Directory will automatically grant them web console access without needing to manage them individually in Lepide.
- This keeps access management centralized in Active Directory and reduces admin overhead.
## Resolution
Adding the missing domain to the Lepide domain configuration allowed the system to discover and display user accounts under that domain. Users were successfully re-added and were able to log in to the web console without errors.
## Prevention
- Whenever a new domain, UPN suffix, or hybrid domain is added to the organization's Active Directory environment, ensure it is also registered in Lepide under Manage Domains.
- After any server migration or upgrade, verify that all users can still log in to the Lepide web console.
- Document all domains registered in Lepide so they can be quickly restored after any reinstallation or migration.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: License Activation Process - Lepide Data Security Platform
FILE: kb-license-activation-process-lepide-data-security-platform.html

# License Activation Process - Lepide Data Security Platform
## On this page
- 1. Introduction
- 2. Activating Online
- 3. Activating Offline
## 1. Introduction
The license activation process has been simplified in the latest version of Lepide Data Security Platform. You will be provided with a License ID and a Password in an email as soon as the Sales Representative from Lepide registers you on the management portal. There are two methods of activating your licenses:
- Activating Online
- Activating Offline
## 2. Activating Online
Once you have the credentials, please follow the below steps:
- Go to the Licensing information page, click on Update License .
- Now select Activate Online and enter the Licensing ID and Password and hit Update License
Activate Online
- Once you click on Update License it will show up a pop-up saying, License information updated successfully . Click OK.
- Once you click OK , the solution will ask you to restart. Select Yes .
- Once you restart the software, you will see the column License Type is changed to the mode of license you have opted for. This shows your license is active now.
## 3. Activating Offline
This mode is helpful in activating the license when you don’t have an active internet connection on the machine where Lepide Data Security Platform is installed.
- Now select Activate Offline and enter the Licensing ID and Password and hit Generate Request .
Activate Offline
- You will get a pop-up saying License request file generated successfully at: Your Desktop . Just press OK .
- Now you have two options, either send the file to sales@lepide.com and wait for the activation file. Or, you can activate the licenses yourself. For that, please open the license request file in a notepad and copy the whole content.
- Go to a machine which has the internet access and open this url: https://secure.softwarekey.com/solo/customers/ManualRequest.aspx
- You will get the following page:
License Portal: Request
- Either paste the content of the license request file into the Copy and Paste Request Pane and click Submit . Or, you can simply upload the file in the Upload Request File pane.
- Once you click on Submit , you will be re-directed to the following page:
You have two options now:
License Portal: Response
- Copy the text from the Response pane of this page, or you can download this content in a file, which you can transport to the Lepide machine and copy the contents. Now paste these contents in the Response pane of the solution and hit Activate .
- You will be presented with the screen saying License Information updated Successfully .
- Once you click OK , you will be asked to restart the software. Please click Yes .
- Once you restart the software, you will see the column License Type has changed to the mode of license you have opted for. This shows your license is active now.
License Information
## More in Getting Started
- Prerequisites - Lepide Data Security Platform
- System Requirements - Lepide Data Security Platform
- How to Install the On-Premises Platform - Lepide Data Security Platform
- How to Install the Web Console - Lepide Data Security Platform
- Least Privilege Configuration for Auditing
- Virtual Appliance Deployment Guide - Lepide Data Security Platform

---

PAGE: LUPER Emails are not being Received in the Customer’s Environment
FILE: kb-luper-emails-are-not-being-received-in-the-customer-s-environment.html

# LUPER Emails are not being Received in the Customer’s Environment
The Customer informed us that they are not receiving LUPER emails. They have upgraded the solution to the latest version 26.1 but after the upgrade they are now not receiving any emails.
Troubleshooting steps taken to resolve the issue are as below:
- We checked that the customer was on 26.1 version.
- We checked that the emails are getting received by the user earlier. We checked the solution and in the AD properties the User Password expiration reminder option was selected and also configured.
- In the Advance Domain configuration wizard we click on rescan button but the DCs were not available and showing as per the below screenshot:
- Customer said that they have changed the password earlier so they are not able to update the password there.
- In the AD properties – Domain credentials page, they updated the latest password and service account as they were using same account as a service account.
- After updating the password, we restarted the services of Lepide. We then went to the Advance Domain Configuration and clicked on the rescan button as it was showing the list of the DCs.
- We also did some changes to the AD user and ensured that the report is generating updated records.
- In the LUPER section, we changed the time for the current time stamp. The Customer informed us that they have users whose password is going to expire as per the time period mentioned in the LUPER section.
- We checked that the Test email was working correctly in the Message delivery settings option.
- After some time, the Customer informed us that the LUPER email has been received in their inbox. We checked the Alert section and observed after a refresh that the email has been delivered as shown in the screenshot below:
- The Customer also informed us that the scheduled reports have not been working for some time.
- We checked whether the Lepidescheduler.exe was running in the details section of the task manager.
- We observed in the Customer’s environment that the Lepidescheduler.exe in the installation folder had been renamed.
- We renamed it to the original name and then checked the issue again by setting a test schedule.
- We observed that the Lepidescheduler.exe was still not running in the task manager.
- We replaced the Lepidescheduler.exe from our lab and then tried to reproduce the issue.
- Now the Lepidescheduler.exe is showing in the details section of the task manager and the scheduled report is working fine.
- We also ensured that the customer is now able to log in to the web console as they were reported that they had had issues with web console login.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: Manually Started Scans Terminate After Signing Out
FILE: kb-manually-started-scans-terminate-after-signing-out.html

# Manually Started Scans Terminate After Signing Out
### Overview
When a scan is started manually on the Lepide server, the scan runs under the currently logged-in user session . If the user signs out while the scan is in progress, the scan executable may be terminated, causing the scan to stop.
Scheduled scans behave differently because they run using the configured service account and can continue running even when no user is logged in.
### Cause
A manually initiated scan is associated with the Windows user account that started the scan.
Therefore:
- Manual Scan: Runs under the currently logged-in user session.
- User signs out: The scan process/executable may be terminated.
- Scheduled Scan: Runs using the configured service account.
- User signs out: The scheduled scan continues running because it is not dependent on the interactive user session.
### Recommended Solution
If the scan needs to continue running after the user signs out of the Lepide server, configure the scan as a scheduled scan instead of starting it manually.
Steps
- Configure the required scan in the Lepide Data Security Platform.
- Set the scan to run according to the required schedule.
- Ensure the configured service account has the necessary permissions to perform the scan.
- Start the scan through the configured schedule.
- Once the scan has started, the user can sign out of the server.
- The scheduled scan should continue running under the service account.
Important Note
Do not rely on a manually started scan if the user needs to sign out of the server while the scan is running. For scans that need to run independently of the logged-in user session, use the scheduled scan functionality.
### Expected Behavior
Scan Type | Runs Under | Continues After User Sign-Out
Manual Scan | Logged-in user account | No — may terminate
Scheduled Scan | Configured service account | Yes
### Summary
The termination of a manually started scan after signing out is expected because the scan is tied to the interactive user session. To allow the scan to continue after signing out, configure and run the scan as a scheduled scan using the appropriate service account.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: Microsoft 365 Connection Not Updating in Lepide Data Security Platform
FILE: kb-microsoft-365-connection-not-updating-in-lepide-data-security-platform.html

# Microsoft 365 Connection Not Updating in Lepide Data Security Platform
### Issue Description
The Microsoft 365 connection status/details are not updating in the Lepide Data Security Platform console. The console may continue showing outdated information even after changes or successful connection attempts.
### Cause
This issue can occur due to outdated or corrupted processed database files stored in the processedDb folder. These files may prevent the latest Microsoft 365 connection data from being refreshed properly in the Lepide console.
### Resolution
Follow the steps below to resolve the issue:
Step 1: Stop Lepide Services
- Open Services on the Lepide server.
- Stop all Lepide-related services.
(Refer to the screenshot below for the services to stop.)
Step 2: Clear processedDb Files
- Navigate to the following location:
C:\Program Files (x86)\Lepide Data Security Platform\processedDb
- Delete all the files present inside the processedDb folder.
Note: Do not delete the folder itself. Only remove the files inside it.
Step 3: Restart Lepide Services
- Restart all the previously stopped Lepide services.
- Open the Lepide Main Console .
Step 4: Verify the Issue
- Refresh the console.
- Check the Microsoft 365 connection status.
- Verify whether the connection details are now updating correctly.
### Result
After clearing the processedDb files and restarting Lepide services, the Microsoft 365 connection information should refresh and update correctly in the console.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: Microsoft 365 Copilot Activities Not Visible in Lepide
FILE: kb-microsoft-365-copilot-activities-not-visible-in-lepide.html

# Microsoft 365 Copilot Activities Not Visible in Lepide
## On this page
- Additional Note
- Resolution
Product | Lepide Auditor
Category | Microsoft 365 Copilot / Licensing
Affected Area | Copilot Interaction History — User Activity Reports
Severity | Medium — Copilot data missing from reports
Status | Resolved — Licensing requirement confirmed
LDSP Version | 26.1
### Issue Summary
Microsoft 365 Copilot user interaction activities are visible in Microsoft Purview but are not appearing in Lepide Auditor reports. Copilot activities such as prompts, responses, and resources accessed across Teams, Word, Outlook, and other M365 apps are not being captured in Lepide.
### Root Cause
Lepide retrieves Microsoft 365 Copilot interaction history using the following Microsoft Graph API:
graph.microsoft.com/beta/copilot/users/{strUserId}/interactionHistory/getAl lEnterpriseInteractions?$filter={encodedFilter}
This API captures the user's intent, resources accessed by Copilot, and the responses provided to the user across Microsoft 365 apps such as Teams and Outlook.
This API requires a valid Microsoft 365 Copilot license with the Microsoft Copilot with Graphgrounded chat service plan. Lepide will only audit the Copilot data of users who possess this valid license. If a user does not have the necessary license, the API returns the following error:
{ "error": { "code": "Forbidden", "message": "User '92b90ab7- 5d68-4ac9-8934-69d20904548d' does not have a valid Copilot license.", "innerError": { "date": "2026-06-09T11:48:55", "request-id": "0431d509-fbc6-48b8-b781-f3993c5fe436", "client-request-id": "0431d509-fbc6-48b8-b781-f3993c5fe436" } } }
This is NOT a Lepide configuration issue. The API access is controlled entirely by Microsoft's licensing layer.
Lepide currently uses the Beta version of this API. The next release will switch to the stable v1.0 version. Both versions have identical licensing requirements.
### License Requirement
Each user whose Copilot activity needs to be audited must have the following Microsoft license and service plan assigned:
License | Service Plan ID | Service Plan Name
Microsoft 365 Copilot | 3f30311c-6b1e-48a4-ab79- 725b469da960 | Microsoft Copilot with Graphgrounded chat
### Reference Links
API Documentation: aiInteractionHistory: getAllEnterpriseInteractions — Microsoft Learn
API Availability — Microsoft National Cloud Deployments: Microsoft Graph national cloud deployments — Microsoft Graph
License and Service Plan Reference: Product names and service plan identifiers for licensing — Microsoft Entra ID | Microsoft Learn
## Additional Note
Currently, the only API provided by Microsoft to retrieve a user's Copilot interaction history is the one listed above. Other available options such as eDiscovery are not stable and provide only partial data.
## Resolution
Copilot activity data appears in Lepide once the Microsoft 365 Copilot license with the Graph-grounded chat service plan is assigned to the relevant users. No Lepide configuration changes are required.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: Microsoft Sentinel Generates Kerberoasting Alerts for Lepide Monitoring
FILE: kb-microsoft-sentinel-generates-kerberoasting-alerts-for-lepide-monitoring.html

# Microsoft Sentinel Generates Kerberoasting Alerts for Lepide Monitoring
### Issue
Microsoft Sentinel/Defender XDR may generate alerts such as:
- Steal or Forge Kerberos Tickets (T1558)
- Kerberoasting (T1558.003)
when Lepide monitors multiple Windows machines using a domain service account.
### Cause
Lepide uses Windows/Kerberos authentication to remotely collect event logs and audit information from monitored machines.
When multiple machines are monitored simultaneously, the Lepide service account may request a large number of Kerberos service tickets within a short period. This activity can resemble Kerberoasting or domain reconnaissance to Microsoft Sentinel, resulting in a security alert.
Standard Windows SPNs such as HOST and RPCSS may appear in the alert as part of this legitimate communication.
The alert does not necessarily indicate malicious activity. The source server, service account, and requested SPNs should be verified to confirm that the activity is associated with Lepide.
### Resolution
- Verify the activity Confirm that the Kerberos requests originate from the authorized Lepide server and service account.
- Configure a security exception If the activity is confirmed as legitimate Lepide monitoring, the security team can create a narrowly scoped exclusion for the relevant Sentinel/Defender detection.
- Verify Kerberos encryption Ensure the Lepide service account is configured to use appropriate Kerberos encryption types, such as AES128/AES256, according to the organization's security policy.
- Consider local agents Where applicable, using Lepide local agents can reduce remote Kerberos authentication requests by collecting audit information locally on monitored machines.
### Verification
After applying the appropriate configuration, verify that:
- Lepide continues collecting audit data successfully.
- Reports continue receiving data.
- The expected Kerberos-related alerts no longer trigger for legitimate Lepide activity.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: Mobile App Configuration Guide
FILE: kb-mobile-app-configuration-guide.html

# Mobile App Configuration Guide
## On this page
- Contents
- 1. Install App Server
- 2. App Account and Settings
- 3. Install Lepide Data Security Platform App
- 4. Configure the Mobile App
- 5. App Operations
- 6. To Create an Alert
- 7. Manage App Server
- 8. Manage App Account
- 9. Manage App Profile in Lepide Data Security Platform App
- 10. Manage App Profile on Apple
- 11. Uninstall Lepide Data Security Platform App
le app.
The Lepide Mobile App is a great tool to add to your identity and data security arsenal. Once configured, it receive real time alerts, provide a live feed of all changes across your environment, and even be used to execute threat models and workflows.
Below is the complete guide to installing and configuring the Lepide Mobile App.
## Contents
## 1. Install App Server
It is necessary to install the Lepide Data Security Platform App Server on a computer in your network and provide its public IP Address in App Server Settings in Message Delivery Settings .
The installer file for this server will come with the main setup file of software that you can download from the Customer Portal here: https://www.lepide.com/customerportal/ . After you have downloaded the installer file, execute the following steps to install it.
- Double-click the downloaded installer file to start the installation.
- Click Next .
- It is recommended to read the license agreement carefully before installing the server module.
- If you agree to the license agreement and want to continue the installation, then check I accept the agreement and click Next .
- It displays a dialog box, which allows you to modify the destination. The default installation location is:
for 32-bit: %ProgramFiles%\Lepide App Server
for 64-bit Windows OS : %ProgramFiles(x86)%\Lepide App Server
- If you want to modify the installation location, then click Browse and select the desired location.
- Click Next to proceed to the next step, where you can customize the location of the shortcuts folder in the Start Menu.
- Click Browse and select a different location to modify the location of the shortcuts folder in the Start Menu.
- Click Next to use the default or customized shortcuts folder.
- Check the boxes titled Create a desktop icon and/or Create a Quick Launch icon if required.
- Click Next . The software is now ready to be installed.
- Click Install to begin the installation procedure.
- A message to confirm the successful installation appears in the wizard.
- Click Finish to complete the process. It is recommended to keep the option Launch Lepide App Server checked.
Server is Running
- You can click the cross icon on this dialog box to close it. However, the Lepide Data Security Platform App Server will keep running, and its icon will be visible in the system tray.
Icon and Options for App Server
After installation, allow Port 1051 for all incoming and outgoing connections in both Windows Firewall and other security software installed on this computer.
## 2. App Account and Settings
Before configuring the mobile application, you have to create a profile in Lepide Data Security Platform. This profile lets you provide a user ID and password to configure the mobile application. It will also give you an Application ID. The profile is created in the Lepide Web Console and the steps to do this are explained below.
### 2.1 Add App Account
To add an App Account:
- From the Lepide Web Console, select Detect
The Alert Configuration screen is displayed:
Alert Configuration Screen
- Select the Email Settings tab from the top of the screen
- Click the Add button icon and select Add App Account :
Add Button Menu Options
- The following dialog box is displayed:
Add App Account
- Enter the User ID and Password
- Enter the Mobile App ID which is generated by using the mobile device to scan the QR code displayed at the bottom of the dialog box.
- Click Done when you have finished adding the account. You will return to the Configure Report Delivery Action screen
- Select the newly added account from the list
- Click Done when finished
Showing the Added App Account
- Multiple app accounts can be added by following the above steps.
### 2.2 App Data Settings
Now, you have to provide the public IP Address of the computer, where Lepide App Server is installed. After configuring it, App Server will receive the alerts from Lepide Data Security Platform and send it Lepide Data Security Platform App. Perform the following steps:
- From the Lepide Data Security Platform Main Console. Go to Settings , Message Delivery Settings
- Click the icon to modify the selected account with the following dialog box.
Dialog box to modify data settings for Application
- Enter the public IP Address of the system, where you have installed Lepide App Server.
NOTE: Allow Port 1051 for all incoming and outgoing connections in Firewall, on the system where Lepide Data Security Platform App Server is installed.
- Click OK to apply this change. The following message is displayed:
Message after changing App Server
NOTE: After performing these steps, you have to change the Settings in Lepide Data Security Platform App and provide the public IP Address of the server, where you have installed Lepide Data Security Platform App Server. Refer to Section 5.1.1 of this guide for the steps to change the Server Settings in the Android App.
## 3. Install Lepide Data Security Platform App
After you have created an Account and configured the Alerts Settings in the application, you can go ahead and install the Lepide Data Security Platform App on your Android or Apple device to receive alerts.
### 3.1 Install App on Android
Follow the steps below to install the app on your Android device.
- Open the Google Play Store.
- Search for Lepide Data Security Platform App. You will notice it in search results.
Lepide Data Security Platform App in Search Results
- Tap the displayed result to open the App Page.
Lepide Data Security Platform App
- Click Install . It displays the message: “Allow Lepide Data Security Platform to take pictures and record Video?” .
App Asking Permission to Access Device Resources
- Click Allow to provide the above access to the Lepide Data Security Platform. It starts installing the Lepide Data Security Platform App on your device.
Installing the Lepide Data Security Platform App
- After installation, the following page appears:
Lepide Data Security Platform App Installed
- Click Open to launch the App.
After the App has been downloaded and installed, you can configure settings to make the App work as per your preference.
### 3.2 Install App on Apple
Follow the steps below to install Lepide Data Security Platform App on Apple devices.
- Open App Store .
- Click Search icon.
- Search for Lepide Data Security Platform App. You will notice it in the search results.
- Tap the icon of Lepide Data Security Platform App . It opens the App page.
- Click Get
- Enter the App Id password. After the App has been downloaded and installed, its icon is added at the Home Screen. You can now click its icon to access and configure the App.
## 4. Configure the Mobile App
You can configure the Settings of application and create a profile in it, modify or remove it.
### 4.1 Configure App on Android
In addition to configure settings, you can create, modify, and remove the profiles in Android App.
#### 4.1.1 Configure App Settings on Android
Once the app is launched then the server IP can be configured:
Settings
NOTE : It is required to install the Lepide Data Security Platform App Server on a system in your network and allow Port 1051 for all incoming and outgoing connections in the Firewall on it. In addition, provide the public IP Address of this system first in the App Server Settings in Message Delivery Settings in the software and then here.
- Enter the public IP Address of the system, where you have installed Lepide Data Security Platform App Server and click Apply button.
The following is a sample screenshot of getting data from your own customized server
Own Server Option for Getting Data
- After providing the server IP, click on Apply and the app server will be configured.
App Server Configuration
The next steps explain how to configure the App settings of the Mobile App:
- Click on the Menu icon and then select settings option and configure the server and display settings.
Modifying the Server and Display Settings
- Feed Count: Select the number of feeds (alerts) that you want to receive at a time.
Modifying the Feed Count Settings
- Date & Time Format: Select the Date & Time format as per requirement.
Modifying the Date and Time Format
It has the following options.
- Default
- [YYYY]-[MM]-[DD]
- [MM]-[DD]-[YYYY]
- [DD]-[MM]-[YYYY]
#### 4.1.2 Create App Profile on Android
After you have configured settings, you can create your profile in the App to receive the alerts. To create a profile in the Lepide Data Security Platform App, follow the steps below.
- Click to access the menu.
- Select Manage Profile option from the menu.
Select Manage Profile
- The Manage Profile screen appears. Click on the Add Profile icon to add a new profile.
- You have to provide the App ID first. There are two methods for it - type it manually or use QR Code technology.
- Click Get Application ID from QR Code . It launches the camera application.
- Open Lepide Data Security Platform console on your computer.
- In application, go to Settings, Delivery Message Settings , edit an existing app account or create a new one. You will notice a QR Code in Add App Account or Modify App Account dialog boxes.
- Place your camera in front of the screen on which this QR code is displayed.
- Keep the device camera at least 6-inches away from the screen.
Modify App Account
Scan QR Code
- Touch the screen to capture the QR Code. The App starts to scan and process the code.
- Either entered manually or with the steps above, the Application ID will be entered.
Add Profile Details
- Now, enter the User ID and password.
- Click on Apply after entering the details.
- Click on Back to go to the Main-Screen of the application. LiveFeed updates of the Alerts begins to appear if there are any:
LiveFeed of the Alerts
### 4.2 Configure the App on Apple
You can configure the app settings, create app profile, modify the profile, and delete the app profile.
#### 4.2.1 Configure App Settings on Apple
- Click to access the menu
Menu Options
- Click Settings
NOTE : It is required to install Lepide Data Security Platform App Server on a system in your network and allow Port 1051 for all incoming and outgoing connections in the Firewall on it. In addition, provide the public IP Address of this system first in App Server Settings in Message Delivery Settings in the software and then here.
- Enter the public IP Address of the system, where you have installed Lepide Data Security Platform App Server.
- The following is a sample screenshot of getting data from own customized server:
- Date & Time Format: Select the Date & Time format as required.
It has the following options:
#### 4.2.2 Create App Profile on Apple
After you have configured settings, you can create your profile in the App to receive the alerts. Follow the steps below to create a profile in App.
- Click the icon to access the menu.
- Click Manage Profile to access this section.
- Click the icon to add a new profile.
Adding a Profile
- You must provide the App ID first. There are two methods for it - type it manually or use QR Code technology.
- Go to Settings , Delivery Message Settings , edit an existing app account or create a new one. You will notice a QR Code displayed in the dialog box
- Take the Camera in front of the screen, on which this QR code is displayed.
- Keep the device camera, at least, 6-inches away from it.
Dialog box to Modify App Account
- Touch the screen to capture QR Code. The App starts to scan and process the code.
- Either manually or with the above steps, the Application ID will be entered into Lepide Data Security Platform App.
- Enter the User ID and password.
- Click Apply after entering the details.
- Click Back to go to the Main Screen of the application. LiveFeed updates of the Alerts begin to appear if there are any.
LiveFeed Updates of the Alerts
## 5. App Operations
### 5.1 Android App Operations
After the profile has been created, you can do the following operations with the received updates in Android App:
Search: Click on the Search icon at the top of the screen. Enter the search criteria in the space provided. Matching Feeds are displayed.
Live Feed of the Alerts
- Share and Copy: To Share or Copy the content of an alert, simply tap and hold the alert. Copy and Share options are displayed. To copy content select the Copy option. To share content, select the Share option from the live feed.
Alert Options
- Some of the sharing options available on Android device are displayed. Select where you want to share the content.
Sharing Options
- Execute Script: To execute the script select execute script option and then select the profile to execute the script.
Execute Script Profile
- Now select the P rofile and then click on the Go to Next button.
- Now select the pre-saved script and then click on execute button.
### 5.2 Apple App Operations
After the profile has been created, you can do the following operations with the received updates in Apple App:
- Search: Click on the Search icon at the top of the screen. Enter the search criteria in the space provided. Matching Feeds are displayed.
- Some of the sharing options available on your Apple device are displayed. Select where you want to share the content.
- Execute Script : To execute the script select execute script option and then select the profile to execute the script.
Select Profile for Script Execution
- Now select the profile and then click on the Go to Next button.
- Now select the pre-saved script and then click on the Execute button.
## 6. To Create an Alert
### 6.1 To Create an Alert on the File Copied Report
An alert is created in the same way for all the Lepide Data Security Platform reports. Here, the Files Copied report is used as an example.
- From the Web Console Home Page, select Detect
The Alert Configuration screen will be displayed:
Alert Configuration
- Click the Add Alert button
The Add Alert wizard starts:
Add Alert Wizard
- Type a name for the alert in the Alert Name box
- Add an optional Description
- Select the report to which you want to add an alert. In this example we will choose the Files Copied (File Server) Report
- Click Next
Add Alert showing Files Copied
- On the left of the dialog box, you can see the report you are working on which in this case is Files Copied
Add Filters
- Click the Add Filter button to add a filter if required. This will add filter options to the dialog box:
- Click the drop-down arrow next to Filter to select from the following options:
Select Filter
Alert Filters
- Click the drop-down arrow next to Include to select from the following options:
- Type a value into the Value box
The threshold alert options can be customized as follows:
Threshold Alert: | Check this box to switch threshold alerting on
Send alert when all changes made by same user: | Check this if you want an alert to be sent when all changes have been made by a single user
Send alert only if event occurs : | Enter the number of times the event occurs, the time value and time-period here. This option is only available if the Threshold Alert button has been checked.
The Delivery Settings dialog box is displayed:
Delivery Settings
This dialog box allows you to set up responses to occur when an alert has been triggered and displays any existing responses which have been set up.
You can also select the following:
Alert Type : alert types are Critical, Warning or Normal
Process alert remotely: check this box and select an Agent Server from the drop-down menu to use an agent for processing the alert
- To create a new response to an alert, click the Add Action button.
Configure Report Delivery Action
The Configure Report Delivery Action dialog box will be displayed:
- Click the Select Action drop down arrow to see a list of actions available:
Select Action
The Alert Actions are as follows:
- Send Email Alert
- Show in LiveFeed
- Send Alert to App
- Execute Script
- Send Alert to SIEM
Select Send Alert to App in the drop-down menu of Delivery Mechanism . It lists the available App Accounts in the box.
Send Alert to App
- Select the App account
### 6.2 To Delete or Edit an Alert
- All Alerts are listed within the Threat Models screen which can be found under Lepide Detect, Alert Configuration
- Scroll down the list of Threat Models to see the user-defined alerts as these will be listed after the predefined alerts
List of Alerts
- Next to each alert is a Delete and an Edit option. Note that only the user-defined alerts can be deleted or edited. The predefined alerts can only be edited.
To Delete an Alert:
- To delete an alert, click the icon
A confirmation message box will be displayed:
Confirmation to Delete an Alert
- Click Delete to confirm deletion of the alert
To edit an alert:
- To edit an alert, click the icon
- This will take you back to the Alert wizard. Work through the steps of the Wizard making changes as required and click Done when finished
## 7. Manage App Server
### 7.1 Stop App Server
You may have to stop the app server either to stop/disable to send the notifications to Mobile App or to uninstall the App Server. However, the notifications to the mobile app will not be sent if the App Server is stopped. Follow the steps below,
- Right click on the server icon in system tray, and click Exit .
Server Icon
Confirmation of Closing Lepide App Server
- After you click Exit , the following warning message appears on the screen.
- Click Yes to stop the server.
### 7.2 Uninstall App Server
You may have to uninstall App Server to install a new version. After uninstalling App Server, the notifications from the software console to Lepide Data Security Platform App will not be sent.
- Go to Start, All Programs , Lepide App Server , click Uninstall Lepide App Server .
- Click Start, Control Panel . Its window appears. Launch Add/Remove Programs or Programs . Select Lepide App Server and click Uninstall
- Following any of the above methods displays a warning message.
- Click Yes to uninstall the server.
- After uninstallation, the message for successful uninstallation appears onscreen
- Click OK to finish this process.
## 8. Manage App Account
### 8.1 Modify App Account
This option lets you edit the listing of an App Account in the software. Follow the steps below:
- Select an App Account from the list.
Select App Account
- You can change the password while modifying an App Account. However, you cannot change the App ID and Username.
- Click OK to save the modifications. It takes you back to the Message Delivery Settings.
### 8.2 Remove App Account
This option lets you delete the listing of an application account from the software. Follow the steps below,
- Select the App Account from the list.
Message Delivery Settings
Confirmation Required to Delete an Account
- Deleting an added App Account from the list of Lepide Data Security Platform affects those alerts in which this app account has been used. These alerts will not be sent until you edit them to use another app account.
- Ensure that you edit the associated auditing alerts and health monitoring alerts after deleting an App account.
- Click Yes button on the message box to remove the selected App account.
## 9. Manage App Profile in Lepide Data Security Platform App
### 9.1 Manage App Profile on Android
#### 9.1.1 Modify App Profile on Android
If required, you can modify the Profile created on the device. To modify the Profile, follow the steps below.
- Click the menu option in the top-right corner of the screen.
- On the Manage Profile page, tap and select the profile to be modified.
Manage Profile
Modify Profile
- Click the icon. The Modify screen is displayed, where you can only change the login password for the user.
- Change the password, if required, and click on Apply button.
#### 9.1.2 Delete App Profile on Android
You can also delete a profile from the Mobile application. Follow the steps below,
- Click on the menu option on the top-right corner of the screen. Select Manage Profile option from the menu.
- On the Manage Profile page, tap and select the desired profile that has to be removed.
- Click Remove
- A warning message will appear, click Yes .
Confirm whether to Remove this Profile
## 10. Manage App Profile on Apple
### 10.1 Modify App Profile on Apple
If you want, you can modify the Profile created on the device. To modify the Profile, follow the steps below.
- Select the profile to be modified and click the icon to edit the profile.
- The screen to modify the profile appears. Here, you can only change the login password of the user.
- Change the password and click Apply .
### 10.2 Delete App Profile on Apple
- Click icon to access the menu.
- Select a profile and click the icon to remove it.
- It shows a warning message that asks your confirmation to delete the profile.
Warning Message to delete the profile
- Click Yes to delete the profile. The selected profile will be deleted.
## 11. Uninstall Lepide Data Security Platform App
### 11.1 Uninstall Android App
Follow the steps below to uninstall Lepide Data Security Platform App from your Android device.
Start with any of the following methods to start this process.
- Launch Google Play Store . Go to My Apps , browse and open Lepide Data Security Platform App
- Go to Settings, Application and permissions, App Manger, open the Lepide Data Security Platform App
Lepide App Screen
- Click Uninstall . It displays the following warning message
Confirm whether to Uninstall the App
- Click OK . It starts uninstalling the App
- After uninstallation, the listing of the app will be removed from Google Play Store , My Apps and Settings , Apps
### 11.2 Uninstall Apple App
Follow the steps below to uninstall the Lepide Data Security Platform App on your Apple device.
- On the Home Screen (where all Apps are listed in icons), locate Lepide Data Security Platform App
- Tap and hold the icon of Lepide Data Security Platform App . Hold its icon until all icons start wiggling around.
- A cross (X) icon appears in the upper-left corner of the icon
Tap the cross (X) icon on Lepide Data Security Platform App . The following message appears on the screen: ‘Deleting Lepide Data Security Platform App will also delete all of its data’.
- Click Delete . It uninstalls Lepide Data Security Platform App
- Tap the Home icon to stop the icons from wiggling
- After following the above steps, The Lepide Data Security Platform App will be removed from your Apple device.

---

PAGE: NetApp Audit Logs Reaching Lepide with Significant Delay
FILE: kb-netapp-audit-logs-reaching-lepide-with-significant-delay.html

# NetApp Audit Logs Reaching Lepide with Significant Delay
Issue Description
NetApp audit logs are reaching the Lepide Data Security Platform with a significant delay. The audit events are not being processed in real-time, causing a delay in report updates and log availability.
Cause
During investigation, it was identified that a single user generated approximately 4 million audit records within a short period of time.
Due to the large volume of events:
- Audit logs accumulated in the processing queue.
- Log processing became slower.
- The delay occurred while Lepide was processing the excessive number of records.
Resolution
The following actions were performed to resolve the issue:
- Removed the problematic data that was causing delays in processing.
- The user generating a large number of unnecessary audit records was identified as a backup-related account.
- Added this user to the exclusion list to prevent similar excessive audit generation in the future.
Verification
After performing the cleanup and adding the exclusion:
- NetApp audit logs started reaching Lepide without significant delay.
- Log processing performance returned to normal.
Recommendation
Review high-volume service accounts (such as backup accounts, scanning accounts, or automated processes) and add appropriate exclusions if they generate large volumes of audit events that are not required for monitoring.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: NetApp Cluster Mode Configuration for Auditing Files and Folder Changes
FILE: kb-netapp-cluster-mode-configuration-for-auditing-files-and-folder-changes.html

# NetApp Cluster Mode Configuration for Auditing Files and Folder Changes
## On this page
- 1. Enable NetApp Auditing:
- 2. Enable NTFS Auditing:
Lepide can integrate with NetApp Cluster mode to provide audit on files and folder changes. The auditing is currently supported for CIFS shared.
Auditing for NetApp Cluster requires two things to be enabled: NetApp native auditing + NTFS Auditing and the steps to do this are as follows:
## 1. Enable NetApp Auditing:
- Create a volume for Lepide for 20GB in size under the same SVM that need to be audited
- We require dedicated user credentials for Lepide to do the configuration. This user must have Change Permission on the C$ of SVM
- Run the following command in Putty to enable the auditing. The Destination Volume is the same as created in the first point above
vserver audit create -vserver <Name_SVM> -destination "/<Name_Volume>" -format XML -rotate-size 1MB -rotate-limit 15000
and then run this command:
vserver audit enable -vserver <SVM_Name>
Note:
- The volume size must be 20GB
- The Lepide user should have change permission on C$
- The two parameters should be set as per the command: -rotate-size 1MB -rotate-limit 15000
- Name of the Share that are needed to audit.
- Volume name those shares belongs to.
- Junction path of each share.
We will need to create a txt file which includes the share information that is needed to audit and it needs to be in this format:
volume#junction#share
## 2. Enable NTFS Auditing:
Once the NetApp level auditing is enabled, it is then required to enable NTFS Auditing. This is required to be done only on those shares that are needed to audit.
Check the shares and make sure that the NTFS Auditing should be set as:

---

PAGE: NetApp File Server is not Showing in any Reports
FILE: kb-netapp-file-server-is-not-showing-in-any-reports.html

# NetApp File Server is not Showing in any Reports
The Customer informed us that they have setup NetApp file server but the reports are not generating.
Troubleshooting steps performed during the session are as follows:
- Checked that version of Lepide is 26.1 and checked that the customer has installed the NetApp file server cluster mode.
- Checked the ShareInfo.txt file there was no content inside that folder.
- From the Ontap manager we checked the Volumename#Junction path#Sharename and entered the same in the ShareInfo.txt file.
- Saved the file and pasted that file in the
\\Installation folder\FSA\FsaMonsettings\Netapplistner\NetApp file server.
- Created a new folder inside the shared folder and done some changes in that folder like creating a new text file and adding text inside that file.
- We checked the NTFS permissions are applied in the Shared folder.
- Checked the Audit logs folder and did find some xml files for the changes that were done during the session. The Audit logs were processing.
- From the File server reports, we checked the All modifications in file server and generated the reports.
- The reports are now showing updated records.
The Customer informed us that they have more shared folders and they will enter them in the ShareInfo.txt file later on.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: Office 365 SMTP Configuration
FILE: kb-office-365-smtp-configuration.html

# Office 365 SMTP Configuration
- Use the following server name: smtp.office365.com
- Port: 587
- The User provided in the configuration should have an Exchange Online license and should be an Exchange Administrator
- TLS 1.2 is required on Lepide server
- Login to the Exchange Admin Center and go to Admin roles.
- Click on Add Role Group
- Provide a Name for this group
- Click Next
- Search for applicationimpersonation and enable it
- Now select the same user which was provided in the SMTP configuration in Lepide. Continue and and finish the process.
Add Role Group
Add Permissions
- From the Exchange Admin Centre, select Settings, Mail Flow, Security Section, the option "Turn Off SMTP AUTH protocol for your organization" should be unchecked .
- Go to Office 365 Admin center, Active Users, Search for the same user and go to the Mail section and select Manage Email Apps:
Manage Email Apps
- Under Manage Email Apps, the Authenticated SMTP option should be checked.
Authenticated SMTP Option Checked

---

PAGE: Ports Required to be Open for LDSP
FILE: kb-ports-required-to-be-open-for-ldsp.html

# Ports Required to be Open for LDSP
Component Name | Port Number | Protocol | Direction | Source | Destination | Action
File Server | 3000 | TCP | Bidirectional | File Server, Application Server | File Server, Application Server | This is the default port used for communication between Agent and Lepide Console.
1433 | TCP | Unidirectional | File Server, Application Server | SQL Server | This port is used for data insertion from the file/application server to the SQL server.
137 | UDP | Bidirectional | File Server, Application Server | File Server, Application Server | This is used for Named Pipe Connection.
138 | UDP | Bidirectional | File Server, Application Server | File Server, Application Server | This is used for Named Pipe Connection.
139 | UDP | Bidirectional | File Server, Application Server | File Server, Application Server | This is used for Named Pipe Connection.
Active Directory/ Group Policy/ Exchange On-Premise | 389 | TCP, UDP | Bidirectional | Domain Controllers, Application Server | Domain Controllers, Application Server | For LDAP Queries
636 | TCP, UDP | Bidirectional | Domain Controllers, Application Server | Domain Controllers, Application Server | For LDAP Queries
5985 | TCP | Bidirectional | Domain Controllers, Application Server | Domain Controllers, Application Server | For Remote PowerShell Communication
5986 | TCP | Bidirectional | Domain Controllers, Application Server | Domain Controllers, Application Server | For Remote PowerShell Communication
445 | TCP | Bidirectional | Domain Controllers, Application Server | Domain Controllers, Application Server | For Remote Procedure Call Services & Named Pipe Connection
135 | TCP | Bidirectional | Domain Controllers, Application Server | Domain Controllers, Application Server | For Event Log Communication
1433 | TCP | Bidirectional | Application Server, SQL Server | SQL Server, Application Server | This port is used for SQL communication between the application server and SQL server.
137 | UDP | Bidirectional | Domain Controllers, Application Server | Domain Controllers, Application Server | This is used for Named Pipe Connection.
138 | UDP | Bidirectional | Domain Controllers, Application Server | Domain Controllers, Application Server | This is used for Named Pipe Connection.
139 | UDP | Bidirectional | Domain Controllers, Application Server | Domain Controllers, Application Server | This is used for Named Pipe Connection.
SharePoint On Premise | 1433 | TCP | Bidirectional | Application Server, SQL Server | SQL Server, Application Server | This port is used for SQL communication between the application server and SQL server.
1434 | UDP | Bidirectional | Application Server, SQL Server | SQL Server, Application Server | This port is used for SQL communication between the application server and SQL server.
445 | TCP | Bidirectional | SharePoint Server, Application Server | SharePoint Server, Application Server | For Remote Procedure Call Services & Named Pipe Connection
135 | TCP | Bidirectional | SharePoint Server, Application Server | SharePoint Server, Application Server | For remote connection.
137 | UDP | Bidirectional | SharePoint Server, Application Server | SharePoint Server, Application Server | This is used for Named Pipe Connection.
138 | UDP | Bidirectional | SharePoint Server, Application Server | SharePoint Server, Application Server | This is used for Named Pipe Connection.
139 | UDP | Bidirectional | SharePoint Server, Application Server | SharePoint Server, Application Server | This is used for Named Pipe Connection.
Microsoft 365 | 80 | TCP | Unidirectional | Application Server | M365 Portal (Internet) | For Remote PowerShell Communication
1433 | TCP | Bidirectional | Application Server, SQL Server | Application Server, SQL Server | This port is used for SQL communication between the application server and SQL server.
SQL Server | 1433 | TCP | Bidirectional | Application Server, SQL Server | Application Server, SQL Server | This port is used for SQL communication between the application server and SQL server.
Web Console | 7778 | TCP | Bidirectional | End Points, Application Server | End Points, Application Server | Default port for Apache service.
Session Recording | 1003 | TCP | Unidirectional | End Points | Application Server | Used for Image transer from the End points to the Application Server.
1005 | TCP | Unidirectional | End Points | Application Server | Used for Image transer from the End points to the Application Server.
Mobile App | 1051 | TCP | Bidirectional | Mobile App Server, Application Server | Mobile App Server, Application Server | Used for communication between the Mobile App Server and Application Server.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Addition of a File server in the File Server Module
- File Server Auditing – Data Flow to Lepide

---

PAGE: Pre-requisites and requirements - AWS S3
FILE: kb-pre-requisites-and-requirements-aws-s3.html

# Pre-requisites and requirements - AWS S3
## Prerequisites
The following are prerequisites to add an Amazon S3 component to the Lepide Data Security Platform:
An S3 bucket needs to be created and the steps to do this can be found here: https://docs.aws.amazon.com/AmazonS3/latest/userguide/creating-bucket.html
## More in AWS S3
- Configuration Steps - AWS S3
- Adding a Component - AWS S3

---

PAGE: Pre-Requisites and Requirements - Lepide Identify
FILE: kb-pre-requisites-and-requirements-lepide-identify.html

# Pre-Requisites and Requirements - Lepide Identify
## On this page
- 1. Prerequisites
- 2. Supported SQL Server Versions
- 3. Permissions and Authentication
- 4. System and Network Requirements
- 5. Before You Begin
Lepide Identify helps you locate and categorize sensitive information across your environment. Before configuration, ensure the following technical requirements are in place.
## 1. Prerequisites
- The .NET Framework 4.6.2 or above must be installed on the system where the DDC Agent is deployed.
- Ensure all the latest Windows Updates are installed.
- The SQL Server must be installed and accessible from the system hosting the DDC Agent.
- TCP/IP protocol should be enabled in SQL Server Configuration Manager.
- The SQL Server port (default: 1433) must be open in the firewall for inbound connections.
- The DDC Agent and SQL Server must be able to communicate over the network without interruption.
- You must have administrative rights to configure the SQL connection and deploy agents.
## 2. Supported SQL Server Versions
Lepide Identify supports all active versions of Microsoft SQL Server that are compatible with the Lepide Data Security Platform.
## 3. Permissions and Authentication
- The user account used for configuration must have read/write access to the SQL database.
- For connecting the SQL Server: - Use Windows Authentication or - Use SQL Server Authentication with valid credentials.
## 4. System and Network Requirements
- Ensure that firewall and antivirus settings allow communication between the Lepide Server, DDC Agent, and SQL instance.
- Ports used for agent installation and scanning must not be blocked.
## 5. Before You Begin
- Verify that all required system services (including WMI and SQL Browser, if applicable) are running.
- Confirm that sufficient disk space is available on the DDC Agent server for storing classification results.
- Review existing data classification patterns, tags, and templates before starting configuration, if upgrading from an older version.
Important Notes: 1. You can configure the SQL Server settings from within the Lepide Identify module using the Settings icon. 2. If using a remote SQL instance , ensure connectivity by testing the connection before proceeding with scans. 3. Classification results and logs are stored in the SQL database specified during configuration.
## More in Step 2 - Lepide Identify (Discovery & Classification)
- Configuration Steps - Lepide Identify
- Configuration for Preview
- Creating a New Profile for Windows File Server - Lepide Identify
- Creating a New Profile for Other Platforms - Lepide Identify
- Data Discovery and Classification Reports
- How to Trial and Deploy our DDC
- Files Skipped Due to Size Report

---

PAGE: Pre-requisites and Requirements - Windows File Server
FILE: kb-pre-requisites-and-requirements-windows-file-server.html

# Pre-requisites and Requirements - Windows File Server
## 1. System Requirements
### 1.1 Basic System Requirements
- Minimum 6 core processor
- Recommended 8 core processor
- Minimum 16 GB RAM
- Recommended 32 GB RAM
- Minimum 100 GB
- Recommended 200 GB
- Windows Server OS: 2016, 2019, 2022 and 2025 (latest)
- Any of the following SQL Server instances, either local or network hosted.
- Recommended: Network-hosted SQL Server.
- Any SQL Server above and including SQL Server 2016 (standard or enterprise)
- .NET Framework 4.6.2 developer pack and above
- We recommend the use of Giga switches and a Giga Lan adapter on your local network (on-premise) and you should have a Giga network plan supported on Azure as well. The internet speed is also recommended to be in Giga (the more the better).
- The network speed between on-premise machines and Azure virtual machines should be similar to what we normally have when transferring data between two machine within local network.
### 1.2 Supported Servers for Auditing
Supported Versions: All Windows Servers above Windows Server 2016
### 1.3 Required User Rights
To install and work with the Lepide Data Security Platform, you need to have appropriate rights to the system where it will be installed. Also, you need to have appropriate rights to access the file server. There are two approaches to configure Windows File Server with Lepide Data Security Platform:
- With Least Privileges
- With Full Privileges
NOTE: To understand the difference in the functionalities being offered with both these approaches please refer to The Principle of Least Privilege Document
#### Least Privileges
- To configure the Lepide Data Security Platform with least privileges the service account requires the following rights:
- A domain user account.
- This account should have Db owner/Db_creator rights over the SQL databases. An SQL account with the mentioned privileges can also be used.
- This account should be a member of the Local Administrators Group on the File Server.
- This account should be a member of the Local Administrators Group on the Lepide Server.
- This account should have List Folder/Read Data, Traverse Folder/Execute File and Read Permissions rights on the Shares which are to be audited.
- This account should be used to Logon to the Lepide Server to Configure the File Server for Auditing.
- The SYSTEM account should have Modify rights on the folder where the agent is installed.
#### Full Privileges
- To configure the Lepide Data Security Platform with full privileges the service account requires the following rights:
- Member of Domain Admins Group in Active Directory
- Should have access to the admin$ on the File Servers
### 1.4 Required SQL Server Rights
- For Windows Authentication: A login for the currently logged on Windows User should exist in SQL Server with the assigned role of dbcreator in SQL server.
- For SQL Authentication : A local SQL account with dbcreator permission.
NOTE: For using SQL authentication, the SQL server should be set to mixed authentication mode.
### 1.5 Required Ports
The software uses the following ports for different purposes.
Lepide Data Security Platform uses the following ports for communication:
- Port 389 and Port 636 for LDAP queries.
- Port 445 for RPCS (Remote Procedure Call Services)
- Default Port for SQL Server Communication. In most cases, the default port for SQL is 1433.
- Port 3000 is the default port used for communication between the Agent and the Lepide Console. This can be changed if required
Lepide Data Security Platform Web Console uses Port 7779 (HTTP). This is the default port and can be changed during or after installation.
Lepide Data Security Platform App uses Port 1051.
## More in Windows File Server
- Configuring with Least Privilege - Windows File Server
- Configuration Steps - Windows File Server

---

PAGE: Prerequisites and Requirements - Active Directory - Lepide Trust
FILE: kb-prerequisites-and-requirements-active-directory-lepide-trust.html

# Prerequisites and Requirements - Active Directory - Lepide Trust
Please refer to the following for Prerequisites and Requirements:
Prerequisites and Requirements - Active Directory
## More in Active Directory - Lepide Trust
- Adding a Component for Active Directory - Lepide Trust
- Configuration Steps for Active Directory - Lepide Trust
- Configuring with Least Privilege for Active Directory - Lepide Trust

---

PAGE: Prerequisites and Requirements - Active Directory
FILE: kb-prerequisites-and-requirements-active-directory.html

# Prerequisites and Requirements - Active Directory
## On this page
- 1. Prerequisites
- 2. Required User Rights
## 1. Prerequisites
### 1.1 Prerequisites to Audit Active Directory
- The Event Viewer for all domain controllers including the primary domain controller should be accessible from the application server. (Required for only Without Agent Auditing)
- The required user rights to add a domain should meet the requirements that are listed in section 2 .
### 1.2 Prerequisites to Audit Group Policy Objects
- Windows PowerShell 2.0 and .NET Framework 4.6.2 should be installed on both the server to be audited and the application server (the server where the Solution will be installed).
- GPMC (Group Policy Management Console) should be installed on the computer where the Solution is installed.
## 2. Required User Rights
To install and work with the Lepide Data Security Platform, you need to have appropriate rights to the system where it will be installed. Also, you need to have appropriate rights to access Active Directory.
There are two approaches to configure Active Directory with Lepide Data Security Platform:
- Least Privileges
- Full Privileges
Note: To understand the difference in the functionalities being offered with both these approaches please refer to the Configuring with Minimum Privileges section.
### 2.1 Least Privileges
To configure the Lepide Data Security Platform with least privileges, the service account requires the membership of the following groups:
- A Domain User Account.
- This account should be a member of the Event Log Readers group inside AD.
- This account should be a member of the Administrators Group on the Lepide Server.
- This account should be a member of Organization Management group inside AD for Exchange Auditing.
### 2.2 Full Privileges
To configure the Lepide Data Security Platform with full privileges the service account requires the membership from any of the following groups:
- Domain Admins
- Schema Admins
- Enterprise Admins
### 3. Required SQL Server Rights
- For Windows Authentication: A login for the currently logged on Windows User should exist in SQL Server with the assigned role of dbcreator in SQL server.
- For SQL Authentication : A local SQL account with dbcreator permission.
Note: For using SQL authentication, the SQL server should be set to mixed authentication mode.
### 4. Required Ports
The software uses the following ports for different purposes.
- Lepide Data Security Platform uses the following ports for communication:
a. Port 389 and Port 636 for LDAP queries.
b. Port 445 for RPCS (Remote Procedure Call Services)
c. Port 135 for communication to Event Logs
d. TCP/5985 (HTTP) and TCP/5986(HTTPS) for Remote PowerShell Communication
e. Default Port for SQL Server Communication. In most cases, the default port for SQL is 1433.
- The software also uses the following Microsoft functions, which use different ports:
a. OpenEventLog, which uses Port 445 and Port 135
b. ReadEventLog, which uses Port 445 and Port 135
c. AdsOpenObject, which uses Port 389 and Port 636
- Lepide Data Security Platform Web Console uses Port 7778 (HTTP).
- Lepide Data Security Platform App uses Port 1051.
## More in Active Directory
- Configuring with Least Privileges - Active Directory
- Configuration Steps - Active Directory

---

PAGE: Prerequisites and Requirements - Dell PowerScale (formerly EMC Server)
FILE: kb-prerequisites-and-requirements-dell-powerscale-formerly-emc-server.html

# Prerequisites and Requirements - Dell PowerScale (formerly EMC Server)
## On this page
- 1. Requirements
- 2. Pre-requisites
## 1. Requirements
Before you start installing the Lepide Data Security Platform for File Server, make sure that your computer meets the following requirements:
### 1.1 Basic System Requirements
- Minimum 6 core processor
- Recommended 8 core processor
- Minimum 16 GB RAM
- Recommended 32 GB RAM
- Minimum 100 GB
- Recommended 200 GB
- Windows Server OS: 2016, 2019, 2022 and 2025 (latest)
- Any of the following SQL Server instances, either local or network hosted.
- Recommended: Network-hosted SQL Server.
- Any SQL Server above and including SQL Server 2016 (standard or enterprise)
- .NET Framework 4.6.2 developer pack and above
### 1.2 Supported Servers for Auditing
Audited Servers | Supported Versions
EMC Server (Dell PowerScale) | 9.1.0.0 or above.
### 1.3 Supported Protocols
UDP - User Datagram Protocol
## 2. Pre-requisites
To enable auditing, the following PuTTY commands need to be run:
isi audit settings global modify --protocol-auditing-enabled yes --audited-zones system --protocol-syslog-servers 19x.xxx.xxx.xxx
isi audit settings modify --zone system --audit-success all
isi audit settings modify --zone system --audit-failure all
isi audit settings modify --zone system --syslog-audit-events all
isi audit settings modify --syslog-forwarding-enabled yes --zone system
### 2.1 Required User Rights
Dell PowerScale (EMC Server) users must have admin permissions for accessing EMC APIs and share access permission
#### 2.1.1 Service Rights
To run the service of Lepide after installation:
- For Auditing there is no need to be a member of the Domain Admins Group
- For running a DDC Scan you do need to be a Domain Admins Group member to enumerate Shares
#### 2.1.2 Local System Rights
To run the service of Lepide after installation, you can select any of the following:
- A local system administrator
- A member of Domain Admins Group
- Manage Service Account object
For Auditing there is no need to be a member of Domain Admins Group but for a DDC Scan, you do need to be a Domain Admins Group member to enumerate Shares.
## More in EMC Server (Dell PowerScale)
- Configuration Steps - Dell PowerScale (formerly Dell EMC Isilon)

---

PAGE: Prerequisites and Requirements - Entra ID (Azure AD) - Lepide Trust
FILE: kb-prerequisites-and-requirements-entra-id-azure-ad-lepide-trust.html

# Prerequisites and Requirements - Entra ID (Azure AD) - Lepide Trust
Please refer to the following for Prerequisites and Requirements:
Prerequisites and Requirements - Entra ID (Azure AD)
## More in Entra ID - Lepide Trust
- Adding a Component for Entra ID (Azure AD) - Lepide Trust
- Configuring with Least Privilege for Entra ID (Azure AD) - Lepide Trust
- Configuration Steps for Entra ID (Azure AD) - Lepide Trust

---

PAGE: Prerequisites and Requirements - Entra ID (Azure AD)
FILE: kb-prerequisites-and-requirements-entra-id-azure-ad.html

# Prerequisites and Requirements - Entra ID (Azure AD)
- To add an Entra ID (Azure AD) component to the Lepide Data Security Platform for Auditing, an app must be registered on the Microsoft 365 portal.
- The user logging into the Microsoft 365 Tenant needs to do so from a Global Administrator account. This is because if the user does not have global admin rights, then they will not be able to grant admin consent permissions to the Tenant.
- Without Global Admin rights, the Grant permission option in Microsoft will be unavailable.
## More in Entra ID (Azure AD)
- Configuration Steps - Entra ID (Azure AD)
- Configuring with Least Privilege for Entra ID
- Adding a Component - Entra ID (Azure AD)

---

PAGE: Prerequisites and Requirements - Exchange Online - Lepide Trust
FILE: kb-prerequisites-and-requirements-exchange-online-lepide-trust.html

# Prerequisites and Requirements - Exchange Online - Lepide Trust
Please refer to the following for Prerequisites and Requirements:
Prerequisites and Requirements - Exchange Online
## More in Exchange Online - Lepide Trust
- Configuration Steps for Exchange Online - Lepide Trust
- Configuring with Least Privilege for Exchange Online - Lepide Trust
- Adding a Component for Exchange Online - Lepide Trust

---

PAGE: Prerequisites and Requirements - Exchange Online
FILE: kb-prerequisites-and-requirements-exchange-online.html

# Prerequisites and Requirements - Exchange Online
The following are prerequisites to add an Exchange Online component to the Lepide Data Security Platform:
- The Lepide Server and Agent's Machine need to be logged in with Admin User
- The Lepide Server and Agent's Machine are required to be Remote signed
- Dot Net FrameWork 4.6.2 Developer Pack is required on the Lepide Server and Agent's Machine.
- Tls 1.2 is required for the Lepide Server and Agent's Machine
## More in Exchange Online
- Configuration Steps - Exchange Online
- Configuring with Least Privilege - Exchange Online
- Adding a Component - Exchange Online

---

PAGE: Prerequisites and Requirements - Lepide Active Directory Self Service (LADSS)
FILE: kb-prerequisites-and-requirements-lepide-active-directory-self-service-ladss.html

# Prerequisites and Requirements - Lepide Active Directory Self Service (LADSS)
## 1. System Requirements
Before you install Lepide Active Directory Self Service, make sure that your computer meets the following requirements:
### 1.1 Minimum System Requirements
- Intel Processors
- 8 GB RAM
- Disk Space: 500 MB
### 1.2 Supported Platforms
One of the following Windows operating systems (Recommended):
- Windows Server 2016
- Windows Server 2019
- Windows Server 2022
- Windows Server 2025
### 1.3 Supported Browsers for Software Access
- Firefox 126.0 and above
- Google Chrome 119.0 and above
- Edge 126.0 and above
## More in Lepide Active Directory Self Service
- Configuration Guide - Lepide Active Directory Self Service (LADSS)

---

PAGE: Prerequisites and Requirements - Microsoft Copilot
FILE: kb-prerequisites-and-requirements-microsoft-copilot.html

# Prerequisites and Requirements - Microsoft Copilot
- To add a Copilot component to the Lepide Data Security Platform for Auditing, an app must be registered on the Microsoft 365 portal.
- The user logging into the Microsoft 365 Tenant needs to do so from a Global Administrator account. This is because if the user does not have global admin rights, then they will not be able to grant admin consent permissions to the Tenant.
- Without Global Admin rights, the Grant permission option in Microsoft will be unavailable.
## More in Microsoft Copilot
- Configuration Steps - Microsoft Copilot
- Configuring with Least Privilege for Microsoft Copilot
- Adding a Component - Microsoft Copilot

---

PAGE: Prerequisites and Requirements - Microsoft Teams
FILE: kb-prerequisites-and-requirements-microsoft-teams.html

# Prerequisites and Requirements - Microsoft Teams
- To add a Teams component to the Lepide Data Security Platform for Auditing, an app must be registered on the Microsoft 365 portal.
- The user logging into the Microsoft 365 Tenant needs to do so from a Global Administrator account. This is because if the user does not have global admin rights, then they will not be able to grant admin consent permissions to the Tenant.
- Without Global Admin rights, the Grant permission option in Microsoft will be unavailable.
## More in Microsoft Teams
- Configuration Steps - Microsoft Teams
- Configuring with Least Privilege for Microsoft Teams
- Adding a Component - Microsoft Teams

---

PAGE: Prerequisites and Requirements - Nasuni
FILE: kb-prerequisites-and-requirements-nasuni.html

# Prerequisites and Requirements - Nasuni
## On this page
- 1. Requirements
- 2. Prerequisites
## 1. Requirements
Before you start installing the Lepide Data Security Platform for File Server, make sure that your computer meets the following requirements:
### 1.2 Basic System Requirements
- Minimum 6 core processor
- Recommended 8 core processor
- Minimum 16 GB RAM
- Recommended 32 GB RAM
- Minimum 100 GB
- Recommended 200 GB
- Windows Server OS: 2016, 2019, 2022, and 2025 (latest)
- Any of the following SQL Server instances, either local or network hosted:
- Recommended: Network-hosted SQL Server.
- Any SQL Server above and including SQL Server 2016 (standard or enterprise)
- .NET Framework 4.6.2 developer pack and above
### 1.3 Supported Servers for Auditing
Audited Servers | Supported Versions
Nasuni | NMC 23.3.6 or above
### 1.4 Supported Protocols
UDP - User Datagram Protocol
## 2. Prerequisites
Pre-requisite to audit Nasuni are as follows:
- Login to Nasuni NMC and Enter the Credentials
- Click on the Filer Navbar tab and then click on Syslog Export Setting on the left navigation bar
- Select the Particular filer and then click the Edit Filer Button
- After clicking on the Edit Filer Button, the Filer Syslog Export Settings Wizard Will Open. Enter the Server IP and Port where you need to send the Syslog Forwarding and then click on Save Setting.
- Do not use port 0 or port 514. Port 514 is already reserved for another component.
- Make sure your NMC and Filer have an internet connection for creating a volume or changing the port for syslog forwarding.
NOTE: Auditing for all events, except Denied Events, is captured in our environment.
### 2.1 Service Rights
- Nasuni users can access the Nasuni APIs whether as a native user or domain user which is created in Nasuni. However, a native user cannot access the shared folder.
- Requirement to get Permission Changes: if a volume is created, ensure that the volume is created in NTFS Exclusive Mode because if you need to check the auditing for permission and owner changes, it should only be done in NTFS Exclusive Mode.
### 2.2 Local System Rights
- A local system administrator (for permission and property changes in auditing)
- Full access permission to the drive on which the operating system is installed
- Read/Write permissions in the registry
## More in Nasuni
- Configuration Steps - Nasuni

---

PAGE: Prerequisites and Requirements - NetApp
FILE: kb-prerequisites-and-requirements-netapp.html

# Prerequisites and Requirements - NetApp
## On this page
- 1. Requirements
- 2. Pre-requisites
## 1. Requirements
Before you start installing the Lepide Data Security Platform for File Server, make sure that your computer meets the following requirements.
### 1.1 Basic System Requirements
- Minimum 6 core processor
- Recommended 8 core processor
- Minimum 16 GB RAM
- Recommended 32 GB RAM
- Minimum 100 GB
- Recommended 200 GB
- Windows Server OS: 2016, 2019, 2022 and 2025 (latest)
- Any of the following SQL Server instances, either local or network hosted.
- Recommended: Network-hosted SQL Server.
- Any SQL Server above and including SQL Server 2016 (standard or enterprise)
- .NET Framework 4.6.2 developer pack and above
### 1.2 Supported Servers for Auditing
Audited Servers | Supported Versions
NetApp Filer | NetApp 7-Mode Configuration Lepide Data Security Platform for File Server successfully audits and report events from NetApp Filer with Data ONTAP™ 7.2 or later. The recommended version for the availability of all features is ONTAP 7.3.4 or later. NetApp Cluster Mode Configuration (CIFS Protocol only) 8.2.3 Clustered Data ONTAP or later.
## 2. Pre-requisites
### 2.1 Prerequisites to Audit NetApp 7-Mode
- The agent to audit NetApp Filer can be installed on any client system or domain controller, but it requires GPMC.MSC (Group Policy Management Console) for installation.
- If you need the Permission Analysis of NetApp Filer, then we recommend you use synchronous mode to connect to NetApp Filer.
### 2.2 Required User Rights
To install and work with Lepide, you need to have appropriate rights to the system where it will be installed. You will also need to have appropriate rights to access Active Directory, SQL Server, Windows File System, and NetApp Filer.
#### 2.2.1 Service Rights
To run the service of Lepide after installation, you can select any of the following:
- A local system administrator
- A member of Domain Admins Group
- Manage Service Account object
#### 2.2.2 Local System Rights
The user should have the following permissions on the local computer where the software is installed:
- Full access permission to the drive on which Operating System is installed
- Read/Write permissions in the registry
### 2.3 Prerequisites to audit NetApp Cluster Mode
- Please verify the settings on the NetApp Cluster Mode before installing the agent.
- Ensure that the time on NetApp Cluster Mode is synchronized with the time on the computer where the solution is installed to get precise report timings.
- When you install the agent for NetApp Cluster Mode, use only the NetApp domain user.
### 2.4 Recommendations for NetApp Cluster Mode
In NetApp, the auditing framework is provided by Data ONTAP. It is similar to the auditing performed on Windows® Servers. This feature was available from the early versions of Data ONTAP, but NetApp itself recommends using Data ONTAP version 8.2.3 or higher, which is the same as we recommend.
Auditing can be enabled on either CIFS shares or NFS exports.
- CIFS Auditing : It refers to auditing access events from NetApp filers through Windows clients/Mac OS, which allows data access on the storage system using the CIFS protocol.
- NFS Auditing : It refers to auditing access events from NetApp filers through UNIX/Linux® clients, which allows data access on the storage system using the NFS protocol. We currently do not support the auditing of the NFS Shares.
## More in NetApp
- Configuring with Least Privilege - NetApp
- Configuration Steps - NetApp

---

PAGE: Prerequisites and Requirements - Nutanix
FILE: kb-prerequisites-and-requirements-nutanix.html

# Prerequisites and Requirements - Nutanix
## On this page
- 1. Requirements
- 2. Pre-requisites to Audit Nutanix
## 1. Requirements
Before you start installing the Lepide Data Security Platform for File Server (Nutanix), make sure that your computer meets the following requirements:
### 1.1 Basic System Requirements
- Minimum 6 core processor
- Recommended 8 core processor
- Minimum 16 GB RAM
- Recommended 32 GB RAM
- Minimum 100 GB
- Recommended 200 GB
- Windows Server OS: 2016, 2019, 2022 and 2025 (latest)
- Any of the following SQL Server instances, either local or network hosted.
- Recommended: Network-hosted SQL Server.
- Any SQL Server above and including SQL Server 2016 (standard or enterprise)
- .NET Framework 4.6.2 developer pack and above
### 1.2 Supported Servers for Auditing
Audited Servers | Supported Versions
Nutanix | 3.7 or above.
## 2. Pre-requisites to Audit Nutanix
- If you have given the denied permission to the file then if you select on file and then right click, the default event is triggered that is “Open Modify\fail”.
- If you configure the Nutanix file server on a machine, if you do changes in Nutanix share from the same machine, you are not able to see the changes which you have done
- Port range lies between ( 1024-65535 )
- Supported Protocols:
TCP (Transmission Control Protocol) is a reliable, connection-oriented protocol that ensures data is delivered accurately and in order over a network. It uses error checking, flow control, and retransmission mechanisms to guarantee data integrity and delivery.
### 2.1 Steps to Create a User for RestApi in Nutanix
Login to the Nutanix web console
Nutanix Web Console Login
- After logging into the Nutanix web console, click on the Gear icon
Nutanix Web Console
- Select the File Server and then click the Launch Files Console
Select File Server
- After clicking on the Launch File Console
Dashboard
- Click on the Configuration dropdown and then select Manage Roles
Manage Roles
- To create a new user, click on New User and then enter the username and password
- After adding a new user, you can access the RestAPI
### 2.2 Required User Rights
- Users should be Domain users (required for Permission and Property Changes in Auditing)
- A member of Domain Admins Group (required for DDC)
### 2.3 Local System Rights
The user should have the following permissions on the local computer where the software is installed:
- Full access permission to the drive on which the operating system is installed
- Read/Write permissions in the registry
## More in Nutanix
- Configuration Steps - Nutanix

---

PAGE: Prerequisites and Requirements - OneDrive - Lepide Trust
FILE: kb-prerequisites-and-requirements-onedrive-lepide-trust.html

# Prerequisites and Requirements - OneDrive - Lepide Trust
Please refer to the following for Prerequisites and Requirements:
Prerequisites and Requirements - OneDrive
## More in OneDrive - Lepide Trust
- Configuration Steps for OneDrive - Lepide Trust
- Configuring with Least Privilege for OneDrive - Lepide Trust
- Adding a Component for OneDrive - Lepide Trust

---

PAGE: Prerequisites and Requirements - OneDrive
FILE: kb-prerequisites-and-requirements-onedrive.html

# Prerequisites and Requirements - OneDrive
- To add OneDrive component to the Lepide Data Security Platform for Auditing, an app must be registered on the Microsoft 365 portal.
- The user logging into the Microsoft 365 Tenant needs to do so from a Global Administrator account. This is because if the user does not have global admin rights, then they will not be able to grant admin consent permissions to the Tenant.
- Without Global Admin rights, the Grant permission option in Microsoft will be unavailable.
## More in OneDrive
- Configuration Steps - OneDrive
- Configuring with Least Privilege for OneDrive
- Adding a Component - OneDrive

---

PAGE: Prerequisites and Requirements - SharePoint Online - Lepide Trust
FILE: kb-prerequisites-and-requirements-sharepoint-online-lepide-trust.html

# Prerequisites and Requirements - SharePoint Online - Lepide Trust
Please refer to the following for Prerequisites and Requirements:
Prerequisites and Requirements - SharePoint Online
## More in SharePoint Online - Lepide Trust
- Configuration Steps for SharePoint Online - Lepide Trust
- Configuring with Least Privilege for SharePoint Online - Lepide Trust
- Adding a Component for SharePoint Online - Lepide Trust

---

PAGE: Prerequisites and Requirements - SharePoint Online
FILE: kb-prerequisites-and-requirements-sharepoint-online.html

# Prerequisites and Requirements - SharePoint Online
- To add SharePoint Online to the Lepide Data Security Platform for Auditing, an app must be registered on the Microsoft 365 portal.
- Login to the Microsoft 365 Tenant needs to be done by a User with a Global Administrator account. This is because if the user does not have global admin rights, then they will not be able to grant admin consent permissions to the Tenant.
- Without Global Admin rights, the Grant permission option in Microsoft will be grayed out.
## More in SharePoint Online
- Configuration Steps - SharePoint Online
- Configuring with Least Privilege - SharePoint Online
- Adding a Component - SharePoint Online

---

PAGE: Prerequisites and Requirements - SharePoint Server
FILE: kb-prerequisites-and-requirements-sharepoint-server.html

# Prerequisites and Requirements - SharePoint Server
## On this page
- 1. Prerequisites to Audit SharePoint
- 2. Required User Rights
- 3. Required Ports
## 1. Prerequisites to Audit SharePoint
The following are the prerequisites to add a SharePoint Server (any version) for auditing
- Connectivity and accessibility to the instance of SQL Server, which is interlinked with SharePoint Server
- Microsoft System CLR Types for SQL Server 2012
- Microsoft SQL Server 2012 Management Objects
- .NET Framework 4.6 should be installed on both the server to be monitored and the computer where software is installed.
NOTE: You can add a SharePoint Server in Lepide Data Security Platform for auditing only when you have installed Microsoft System CLR Types for SQL Server 2012 and Microsoft SQL Server 2012 Management Objects on the server computer running SharePoint. The setup files to install these two add-ons comes with the compressed setup file of the solution.
The required user rights to add SharePoint for auditing is listed in the Section entitled Add a SharePoint Component .
### 1.1 Install Microsoft CLR Types on SP Server
Follow the steps below to install Microsoft System CLR Types for SQL Server 2012:
- Go to the server and browse the folder of the computer where the Lepide Data Security Platform is installed.
- Open the Redist folder, which has different folders. x64 folder has the setup files for 64-bit Windows Server, and x86 contains the files for 32-bit Windows Server OS.
- Open the required folder.
x64 Folder of Redist Folder
- Copy these files to the SP Server and Run the setup file SQLSysClrTypes.msi to install Microsoft System CLR Types for SQL Server 2012.
If you are running the setup file after copying it to the Local File System, then the warning message does not appear.
- Click Run. It shows Windows Installer.
- Once Windows Installer is initialized, it shows the installation wizard.
- Click Next . The next step displays the license agreement of Microsoft Corporation.
- Read the license agreement carefully. The license and terms to install Microsoft CLR Types will be between you and Microsoft. If you agree, then click I accept the terms in the license agreement.
- Click Next to proceed. The module is now ready to be installed.
- Click Install to start the installation.
- Once Microsoft System CLR Types is installed, the successful message appears in the wizard.
- Click Finish to complete the process and to close the wizard.
### 1.2 Install SQL Management Objects on SP Server
Follow the steps below to install Microsoft SQL Server 2012 Management Objects Setup.
- Open Redist folder, which contains two sub-folders. x64 folder has the setup files for 64-bit Windows Server, and x86 contains the files for 32-bit Windows Server OS.
- Open the required folder
- Copy the files to the SP Server and Run the setup file SharedManagementObjects.msi to install SQL Management Objects.
- Click Run . It shows Windows Installer.
- Read the license agreement carefully. The license to install Microsoft SQL Server 2012 Management Objects will be between you and Microsoft. If you agree, then click I accept the terms in the license agreement .
- Once SQL Management Objects is installed, the successful message appears in the Wizard.
- Close Redist folder.
## 2. Required User Rights
To install and work with the Lepide Data Security Platform, you need to have appropriate rights to the system where it will be installed. Also, you need to have appropriate rights to access Active Directory, Exchange Server, SQL Server and SharePoint Server.
### 2.1 Service Rights
To run the service of Lepide Data Security Platform after installation, you can select any of the following objects or users.
- A local system administrator
- A member of Domain Admins Group
### 2.2 Local System Rights
The user should have the following permissions on the local computer where the solution is installed:
- Full access permission on the drive where the Operating System is installed
- Read/Write permissions in the Registry
Follow the steps below to assign these permissions.
- Go to Control Panel and select User Accounts .
- Select the User and select Change Account Type .
- Make user an Administrator .
- Click Save .
NOTE :
- Steps mentioned above may vary depending on the Windows version installed on the system.
- If the User Account does not exist on the system, create a new User Account with Administrative rights.
### 2.3 Required SQL Server Rights for Audit Database
The provided user to create or access a database for auditing logs should have a login with the assigned role of sysadmin in SQL Server.
If you are using Windows Authentication , then a login for the currently logged on Windows user should exist in SQL Server. Perform the following steps.
- Open SQL Server Management Studio.
- Select SQL or Windows Authentication.
- Enter the username and password of an SQL Server Administrator in the case of SQL authentication.
- Click Connect .
- In the left tree panel, go to Security → Logins .
- Right click on Logins and select New Login .
- Login - New wizard appears onscreen.
- Enter the same login name as that of currently logged-on user, with which you are running Lepide Data Security Platform.
- Switch to Server Roles and select sysAdmin .
- Click OK .
- Expand Logins and select the required user.
- Right-click on the user and select Properties .
- Go to the Status page, select Grant and Enabled.
## 3. Required Ports
The software uses the following ports for different purposes:
- Port 389 and Port 636 for LDAP queries.
- Port 445 for RPCSS (Remote Procedure Call Services)
- Port 135 for communication to Event Logs
- TCP/5985 (HTTP) and TCP/5986(HTTPS) for Remote PowerShell Communication
- Default Port for SQL Server Communication. In most cases, the default port for SQL is 1433.
- OpenEventLog, which uses Port 445 and Port 135
- ReadEventLogt, which uses Port 445 and Port 135
- AdsOpenObject, which uses Port 389 and Port 636
- Lepide Data Security Platform Web Console uses Port 7778 (HTTP). You can change the Port Number.
- Lepide Data Security Platform App uses Port 1051.
## More in SharePoint Server
- Configuration Steps - SharePoint Server

---

PAGE: Prerequisites and Requirements - SQL Server
FILE: kb-prerequisites-and-requirements-sql-server.html

# Prerequisites and Requirements - SQL Server
## 1. Requirements
### 1.1 Basic System Requirements
- Minimum 6 core processor
- Recommended 8 core processor
- Minimum 16 GB RAM
- Recommended 32 GB RAM
- Minimum 100 GB
- Recommended 200 GB
- Windows Server OS: 2016, 2019, 2022 and 2025 (latest)
- Any of the following SQL Server instances, either local or network hosted.
- Recommended: Network-hosted SQL Server.
- Any SQL Server above and including SQL Server 2016 (standard or enterprise)
- .NET Framework 4.6.2 developer pack and above
### 1.2 Supported Servers for Auditing
Audited Servers | Supported Versions
Microsoft SQL Servers | Microsoft SQL Server 2016 and above (Standard or Enterprise)
### 1.3 Required User Rights
To install and work with the Lepide Data Security Platform, you need to have appropriate rights to the system where it will be installed. Also, you need to have appropriate rights to access the SQL server.
To configure the Lepide Data Security Platform for auditing Microsoft SQL Server, the service account requires the following rights:
- Member of Domain Admins Group in Active Directory.
- This account should have Sysadm rights over the SQL databases. An SQL account with the mentioned privileges can also be used.
### 1.4 Required SQL Server Rights
- For Windows Authentication: A login for the currently logged on Windows User should exist in SQL Server with the assigned role of dbcreator in SQL server.
- For SQL Authentication : A local SQL account with dbcreator permission.
### 1.5 Required Ports
NOTE : For using SQL authentication, the SQL server should be set to mixed authentication mode..
The software uses the following ports for different purposes.
- Port 389 and Port 636 for LDAP queries.
- Port 135 for WMI (Windows Management Instrumentation)
- Default Port for SQL Server Communication. In most cases, the default port for SQL is 1433.
- Lepide Data Security Platform Web Console uses Port 7779 (HTTP).
- Lepide Data Security Platform App uses Port 1051.
## More in SQL Server
- Configuration Steps - SQL Server

---

PAGE: Prerequisites and Requirements - Windows File Servers- Lepide Trust
FILE: kb-prerequisites-and-requirements-windows-file-servers-lepide-trust.html

# Prerequisites and Requirements - Windows File Servers- Lepide Trust
Please refer to the following for Prerequisites and Requirements:
Pre-requisites and Requirements - Windows File Server
## More in Windows File Servers - Lepide Trust
- Configuration Steps for Windows File Server - Lepide Trust
- Configuring with Least Privilege for Windows File Servers - Lepide Trust
- Adding a Component for Windows File Server - Lepide Trust

---

PAGE: Prerequisites - Lepide Data Security Platform
FILE: kb-prerequisites-lepide-data-security-platform.html

# Prerequisites - Lepide Data Security Platform
## On this page
- 1. Prerequisites for Health Monitoring
- 2. Prerequisites for the Web Console
## 1. Prerequisites for Health Monitoring
- WMI Services should be up and running.
## 2. Prerequisites for the Web Console
To work with the Lepide Web Console, you will need to have installed and configured the Lepide Data Security Platform (LDSP) and have appropriate rights to access Active Directory.
- PowerShell version 7.4 or above should be installed
- PHP: 8.4.16
- Apache: 2.4.66
- Pre-Installed MySQL: 8.4.8 (TLS)
- Google Chrome (latest publicly released version)
- Microsoft Edge (latest publicly released version)
- Mozilla Firefox (latest publicly released version)
- Safari (latest publicly released version)
NOTE: Internet Explorer is no longer supported
## More in Getting Started
- System Requirements - Lepide Data Security Platform
- How to Install the On-Premises Platform - Lepide Data Security Platform
- How to Install the Web Console - Lepide Data Security Platform
- Least Privilege Configuration for Auditing
- Virtual Appliance Deployment Guide - Lepide Data Security Platform
- License Activation Process - Lepide Data Security Platform

---

PAGE: Reducing False Positive Potential Ransomware Attack Email Alerts
FILE: kb-reducing-false-positive-potential-ransomware-attack-email-alerts.html

# Reducing False Positive Potential Ransomware Attack Email Alerts
## On this page
- Overview
- Symptoms
- Cause
- Resolution
- Best Practices
- Expected Result
- Additional Notes
## Overview
This article explains how to reduce frequent false positive email alerts for Potential Ransomware Attack detections generated by Lepide Data Security Platform (LDSP).
These alerts may be triggered during legitimate file operations, backup activities, antivirus scans, or other automated processes that result in multiple file or folder rename operations within a short period.
## Symptoms
- Frequent email alerts with the subject Potential Ransomware Attack .
- Alerts are generated from legitimate file servers or trusted user accounts.
- No actual ransomware activity is observed on the monitored systems.
- Alert notifications become excessive, making it difficult to identify genuine security incidents.
## Cause
The default ransomware alert threshold may be too low for the customer's environment. Environments with frequent file rename operations, automated jobs, or high file activity can generate false positive alerts.
## Resolution
Create a dedicated ransomware alert for the file servers and configure an appropriate threshold based on the customer's environment.
Step 1 – Create a Separate Alert
- Open the Lepide Data Security Platform console.
- Navigate to Predefined Alerts .
- Create a new alert for Potential Ransomware Attack .
- Configure the alert to monitor only the required File Servers .
Step 2 – Configure the Threshold
Set the alert threshold for:
- File and Folder Renamed
- Threshold: 1 event in 10 minutes
Note: The threshold should be adjusted according to the customer's environment and the normal volume of file activity. Customers with higher file operation rates may require a higher threshold to minimize false positive alerts while still detecting suspicious behavior.
Step 3 – Save the Alert
- Save the new alert configuration.
- Monitor the alert frequency over the next few days.
- Fine-tune the threshold if required.
## Best Practices
- Create separate ransomware alerts for file servers instead of using a single alert for all monitored systems.
- Review normal file activity before defining the threshold.
- Increase the threshold gradually if false positives continue.
- Periodically review alert configurations as the environment changes.
## Expected Result
- Significant reduction in false positive Potential Ransomware Attack email alerts.
- Genuine ransomware-like activity continues to be detected.
- Alert notifications become more meaningful and easier to investigate.
## Additional Notes
The recommended threshold of 1 file or folder rename event within 10 minutes is a starting point and should be customized based on the customer's operational requirements and expected file activity.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: Resolving "ALLMB.txt Not Found" Issue in Exchange On-Premises
FILE: kb-resolving-allmb-txt-not-found-issue-in-exchange-on-premises.html

# Resolving "ALLMB.txt Not Found" Issue in Exchange On-Premises
## On this page
- Issue
- Symptoms
- Cause
- Resolution
- Final Step
- Expected Result
## Issue
While configuring or auditing Exchange On-Premises in the Lepide Data Security Platform , the following error is encountered:
ALLMB.txt not found
This prevents the Exchange mailbox auditing configuration from completing successfully.
## Symptoms
- Exchange On-Premises auditing cannot be configured.
- The application reports that ALLMB.txt is missing.
- Mailbox discovery does not complete successfully.
## Cause
The ALLMB.txt file is not generated because the Non-Owner Mailbox Auditing configuration has not been completed. Running the Non-Owner Mailbox Auditing wizard generates the required configuration file ( Nonownerconfig.txt ) containing the PowerShell commands needed to enable mailbox auditing.
## Resolution
Follow the steps below to regenerate the required configuration file:
- Open Lepide Data Security Platform .
- Navigate to Settings .
- Select the required Exchange Domain .
- Click Properties .
- Go to Advanced Domain Configuration .
- Open Non-Owner Mailbox Auditing Settings .
- Select All Mailboxes .
- Click Next .
- Click Next again to begin loading all mailboxes.
- Wait for the mailbox enumeration process to complete.
- Click Finish .
After the wizard completes, a file named Nonownerconfig.txt will be generated.
## Final Step
- Open the generated Nonownerconfig.txt file.
- Follow and execute all the instructions/PowerShell commands provided in the file in exchange server.
- Once the commands have been executed successfully, retry the Exchange On-Premises configuration.
The ALLMB.txt not found issue should now be resolved.
## Expected Result
After completing the Non-Owner Mailbox Auditing configuration and executing the commands from Nonownerconfig.txt , the required mailbox information is generated successfully, and the ALLMB.txt not found error is resolved. Exchange On-Premises auditing should then function as expected.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: Scanning Permissions and How to Modify or Remove a Data Set
FILE: kb-scanning-permissions-and-how-to-modify-or-remove-a-data-set.html

# Scanning Permissions and How to Modify or Remove a Data Set
## On this page
- 1. Scan Permissions Now
- 2. Modify a Data Set
- 3. Remove a Data Set
## 1. Scan Permissions Now
- To scan the permissions of the selected Data Set, right click on a data set and click Scan Now .
Option to Scan Now
## 2. Modify a Data Set
- To modify a Data Set, select a Data Set in the list and click the icon. The following dialog box is displayed:
Modify Data Set
The options to modify a data set are the same as those available while adding the data set. The options are as follows:
- Data Set Information: You can change the description of the Data Set; however, you cannot change its name
- Select Object(s): Click this link in the left panel to access its settings. You can remove the listing of already added folder and add new folders
- Database Mapping: Shows the database and server configuration
- Permission Scanning Options: Click this link in the left panel to access its settings. You can change the update method and modify the scheduling of a permission scan
Modify Permission Scanning Options
- Click OK at any option to save the changes in a Data Set
## 3. Remove a Data Set
If the Data Set is deleted, the software does not show the current permissions of the folders and its content added in the data set. The information contained about the Data Set and its scanning from the SQL Server Database is also removed.
NOTE: There is no way to retrieve a Data Set once removed.
Follow the steps below to remove a Data Set:
- Select a Data Set from the list and the click icon to remove the selected Data Set. The following warning message is displayed.
Warning before deleting a Data Set
- Click Yes to remove the selected Data Set
## More in Step 3 - Lepide Trust (Permissions Analysis)
- Configuring the Solution to Run a Scan

---

PAGE: Service Credentials Getting Logged Out Every Week and Requiring Re-entry
FILE: kb-service-credentials-getting-logged-out-every-week-and-requiring-re-entry.html

# Service Credentials Getting Logged Out Every Week and Requiring Re-entry
Issue Description
In some environments, the Lepide services may repeatedly log out the configured service credentials on a weekly basis. When this occurs, the credentials need to be entered again manually for the services to function properly.
Symptoms
- Service credentials are getting logged out repeatedly (for example, every week).
- User is prompted to re-enter the service account details.
- Lepide services may stop functioning until the credentials are updated again.
Cause
The issue can occur due to a corrupted or outdated LepideScanner configuration file in the Lepide installation directory, which causes the service credential information to be reset.
Resolution
Follow the steps below to resolve the issue:
- Navigate to the Lepide installation folder.
Example location:
C:\Program Files (x86)\Lepide Data Security Platform
- Locate the file named:
LepideScanner
- Delete the LepideScanner file.
- Restart all Lepide services.
- Re-enter the service credentials when prompted.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: Share Permissions vs Security (NTFS) Permissions vs Effective Permissions in Windows Server
FILE: kb-share-permissions-vs-security-ntfs-permissions-vs-effective-permissions-in-windows-server.html

# Share Permissions vs Security (NTFS) Permissions vs Effective Permissions in Windows Server
## On this page
- Overview
- Summary
## Overview
When managing access to files and folders in a Windows Server environment, it is essential to understand the distinction between Share Permissions , Security (NTFS) Permissions , and Effective Permissions . Each permission type plays a critical role in controlling how users access shared resources and determining the level of access they ultimately receive.
### 1. Share Permissions
Share permissions apply only when a folder is accessed over the network. These permissions are configured at the time a folder is shared and do not apply to users accessing the folder locally on the server.
#### Common Share Permissions
- Full Control – Allows users to read, write, modify, and delete files and folders.
- Change – Allows users to read, write, and modify files and folders, but not change permissions.
- Read – Allows users to view and execute files without making changes.
Key Points:
- Apply only to network-based access.
- Do not affect users accessing the folder locally on the server.
- Work in conjunction with NTFS permissions to determine access.
### 2. Security (NTFS) Permissions
Security permissions, also known as NTFS permissions, apply to files and folders stored on NTFS-formatted volumes. These permissions control access for both local and network users and provide more granular control than share permissions.
#### Common NTFS Permissions
- Full Control – Grants complete access, including the ability to change permissions.
- Modify – Allows reading, writing, and deleting files and folders.
- Read & Execute – Allows viewing and executing files without modification.
- Write – Allows creating and modifying files, but not deleting them.
- List Folder Contents – Allows viewing the contents of a folder without opening files.
- Apply to both local and network access.
- Offer more granular access control than share permissions.
- Can be inherited from parent folders unless inheritance is disabled.
### Effective Permissions
Effective permissions represent the actual level of access a user has to a file or folder. They are calculated based on the combination of share permissions, NTFS permissions, and the user’s group memberships.
#### How Effective Permissions Are Determined
- When both share and NTFS permissions are present, the most restrictive permission is applied .
- A user’s access is influenced by all group memberships associated with the user account.
- Explicit Deny permissions take precedence over all Allow permissions.
Example:
- Share Permission: Read
- NTFS Permission: Modify
- Effective Permission: Read
In this scenario, the user’s access is limited to Read because it is the more restrictive permission.
Example Scenario:
A user named John attempts to access a shared folder on a Windows Server:
Although NTFS permissions allow modification, the effective permission is Read due to the restrictive share permission applied at the network level.
## Summary
Understanding the relationship between share permissions, NTFS permissions, and effective permissions is critical for proper access management in Windows Server environments. Correct configuration helps ensure secure access, prevents unauthorized changes, and supports compliance and auditing requirements.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: SIEM Integration
FILE: kb-siem-integration.html

# SIEM Integration
## How to Configure the Send to SIEM Option
The Send to SIEM option is available for Change Alert and Threat Model Alert Configuration and is configured as follows:
- From the Web Console Home screen, select Lepide Detect
- From the Lepide Detect Dashboard, select Lepide Detect, Alert Configuration
Lepide Detect Menu
The Alert Configuration screen is displayed
- From the Alert Configuration screen, select the Email Settings tab
- Click the Add button and select Add SIEM Account
Email Settings
Add SIEM Account
- The IP Address and Port Number need to be created from the SIEM device to input into these mandatory fields
- The port needs to be open one way from Lepide to the device machine
- Click Submit to create the alert
- Select the option Send Alert to SIEM from the Select Alert Action drop down menu
- Select the SIEM account (Recipients) and click Done when finished
Configure Report Delivery Action
- SIEM is now supported for all components in Threat Models and Change Alerts
- Feeds are created once an alert is triggered as per the alert configuration, and they are pushed to the SIEM account
- CEF format is also supported
## More in Step 5 - Lepide Detect (Threat Detection)
- Configuring Anomaly Analysis
- Configuring Threat Models and Real Time Alerts

---

PAGE: SQL Log File Growing in GigaBytes and Consuming Disk Space
FILE: kb-sql-log-file-growing-in-gigabytes-and-consuming-disk-space.html

# SQL Log File Growing in GigaBytes and Consuming Disk Space
## On this page
- Issue
- Cause
- Resolution
- Expected Result
## Issue
The SQL transaction log file for the CPA database is continuously growing into several GBs and consuming excessive disk space on the server.
## Cause
This issue usually occurs when the recovery model of the SQL database is set to Full . In this recovery mode, SQL Server continuously generates and stores transaction logs. Over time, the log file can grow significantly in size if regular log backups are not configured.
## Resolution
To reduce the log file size and prevent it from growing continuously, change the recovery model from Full to Simple and shrink the CPA database log file.
### Steps to Change the Recovery Model:
Step 1: Open SQL Server Management Studio (SSMS)
Launch SSMS and connect to the SQL Server instance.
Step 2: Open Database Properties
- Locate the CPA database.
- Right-click on the database and select Properties .
Step 3: Change Recovery Model
- Go to the Options section.
- Locate Recovery Model .
- Change it from Full to Simple .
- Click OK to save the changes.
### Steps to Shrink the Database Log File:
Step 1: Open Shrink Option
- Right-click on the CPA database.
- Go to:
Tasks > Shrink > Database
Step 2: Shrink the Database
- Click OK to proceed with the shrink operation.
- Wait for the process to complete.
## Expected Result
After changing the recovery model to Simple and shrinking the database:
- The SQL log file size should reduce significantly.
- The log file should stop growing continuously into several GBs under normal conditions.
- Disk space usage on the server will improve.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: SSN Detection Behavior in DDC Exchange Reports
FILE: kb-ssn-detection-behavior-in-ddc-exchange-reports.html

# SSN Detection Behavior in DDC Exchange Reports
Issue:
A test email containing a 9-digit number was not detected under the Social Security Number (SSN) report in Lepide DDC Exchange scanning.
Cause:
The default SSN detection pattern in Lepide uses two validation checks:
- Matching the SSN regular expression pattern
- Matching one or more keywords defined under Supporting Evidence
- Lepide does not classify content as sensitive based only on a 9-digit number. The content must also contain associated supporting keywords configured within the SSN pattern definition.
Findings:
- The test email contained only the 9-digit number
- The email did not contain any supporting SSN-related keywords
- Due to missing supporting evidence, the email was not detected under the SSN report
Purpose of Supporting Evidence:
The Supporting Evidence mechanism is intentionally used to:
- Improve detection accuracy
- Reduce false positives
- Prevent random numeric values from being classified as SSN data
Recommendation:
Additional supporting keywords/evidence can be added to the SSN pattern configuration to improve detection coverage based on environment requirements.
Conclusion :
The observed behaviour is expected and aligns with the default SSN detection logic implemented in Lepide DDC Exchange scanning.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: System Requirements - Lepide Data Security Platform
FILE: kb-system-requirements-lepide-data-security-platform.html

# System Requirements - Lepide Data Security Platform
## On this page
- 1. Requirements
- 2. Supported Servers for Auditing Active Directory and Group Policy
- 3. Standard Resource Recommendations By Use Case
Before you start installing the Lepide Data Security Platform, you need to ensure that your computer meets the following requirements:
## 1. Requirements
- Minimum 6 core processor
- Recommended 8 core processor
- Minimum 16 GB RAM
- Recommended 32 GB RAM
- Minimum 100 GB
- Recommended 200 GB
- Windows Server OS: 2016, 2019, 2022 and 2025 (latest)
- Any of the following SQL Server instances, either local or network hosted.
- Recommended: Network-hosted SQL Server.
- Any SQL Server above and including SQL Server 2016 (standard or enterprise)
- .NET Framework 4.6.2 developer pack and above
- We recommend the use of Giga switches and a Giga Lan adapter on your local network (on-premise) and you should have a Giga network plan supported on Azure as well. The internet speed is also recommended to be in Giga (the more the better).
- The network speed between on-premise machines and Azure virtual machines should be similar to what we normally have when transferring data between two machine within local network.
## 2. Supported Servers for Auditing Active Directory and Group Policy
All Windows Servers above Windows Server 2016.
## 3. Standard Resource Recommendations By Use Case
Although the information below may vary, here are our recommendations based upon what we understand from our previous experience deploying Lepide DSP based on required modules/components:
### 3.1 Use Case 1
Modules: Auditing, Permission Scanning & Anomaly Detection
Change Frequency = 50K changes per day, Permission Scan Data set = Max 50K Files and Folders
Components : AD(1) & File Servers(2)
Total Machines Required : 3
Lepide Server Specs : 1 Machine
- CPU: 8 Cores
- RAM: 16 GB
- Disk: 500 GB
SQL Server Specs : 1 Machine
- CPU: 12 Cores
- RAM: 48 GB
- Disk: 1 TB
Permission Scan : 1 Machine
- CPU: 6 Cores
### 3.2 Use Case 2
Components : AD(1), File Servers(2) & M365
Lepide Application Server Specs : 1 Machine
- RAM: 24 GB
- Disk: 500 GB (Different Partition - D)
- CPU: 16 Cores
- RAM: 64 GB
Permission Scan Specs : 1 Machine
### 3.3 Use Case 3
Modules: Auditing, Permission Scanning, Anomaly Detection, Data Discovery & Classification
DDC Data set = Max 100 GB
Components : AD(1), File Servers(2)
Lepide Application Server Specs: 1 Machine
SQL Server Specs: 1 Machine
Permission Scan + DDC Specs: 1 Machine
### 3.4 Use Case 4
Permission + DDC Agent Server Specs : 1 Machine
- RAM: 32 GB
OS Version : Any windows OS above Windows Server 2016 (Latest edition preferred)
## More in Getting Started
- Prerequisites - Lepide Data Security Platform
- How to Install the On-Premises Platform - Lepide Data Security Platform
- How to Install the Web Console - Lepide Data Security Platform
- Least Privilege Configuration for Auditing
- Virtual Appliance Deployment Guide - Lepide Data Security Platform
- License Activation Process - Lepide Data Security Platform

---

PAGE: The Office component is not collecting changes
FILE: kb-the-office-component-is-not-collecting-changes.html

# The Office component is not collecting changes
The Customer informed us that Azure is not showing any changes in the Lepide reports.
Steps to troubleshoot the issue are as follows:
- It was observed that the version of Lepide is 26.1 installed in the customer’s environment.
- It was observed that the Azure module is not showing connection successful.
- From the Azure portal, check the Client ID and then go to the API permissions.
- It was observed that the API permissions were not set correctly. Permissions were missing in the Microsoft Graph.
- The required permission for Microsoft Graph API was added and the changes were saved in the Azure portal.
- From the Lepide console, the Lepide services were restarted and then the connection status of the Azure AD module was checked
- The connection is showing as successful and we ensured that the reports are showing updated records now.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: The WHEN Column in the Web Console is Blank
FILE: kb-the-when-column-in-the-web-console-is-blank.html

# The WHEN Column in the Web Console is Blank
## The “When” Column in the Web Console is Blank or Not Displaying Data
### Issue
- The “When” column in the Lepide Data Security Platform Web Console appears blank and does not display any data in reports.
### Cause
This issue usually occurs when the time zone value is not configured in the php.ini file of the Web Console.
### Resolution
Follow the steps below to configure the time zone and resolve the issue:
Step 1: Navigate to the PHP Directory
- Open the drive where Lepide Data Security Platform is installed.
- For example:
- C:\Program Files (x86)\Lepide Data Security Platform\LDSP Web Console\php
Step 2: Locate the php.ini File
- Find the following file:
php.ini
Step 3: Create a Backup
- Copy the php.ini file and paste it into another folder such as Downloads as a backup.
Step 4: Edit the File
- Right-click on the copied php.ini file and select Edit .
Step 5: Search for the Timezone Entry
- Search for:
date.timezone =
Step 6: Add the Correct Timezone
- Enter the appropriate timezone value. Example:
date.timezone = Europe/London
- Replace Europe/London with your actual timezone if different.
Step 7: Save the File
- Save the changes made in the php.ini file.
Step 8: Replace the Original File
- Copy the edited php.ini file and paste it back into:
- Replace the existing file when prompted.
Step 9: Restart Services
Restart the following services:
- LDSP Apache
- LepideMysql
Step 10: Verify the Issue
- Reload the Lepide Data Security Platform Web Console and generate the reports again.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: Troubleshooting Folders
FILE: kb-troubleshooting-folders.html

# Troubleshooting Folders
## On this page
- Active Directory
- File Server
- SIEM
- Archive
- SharePoint on Premise
- Exchange Online
- Scheduler
- Current Permissions Analysis
- LUPER
- Web Console
- SQL Server
- Session Recording
## Active Directory
S. No. | Folder Path | Notes
1 | C:\lepidedebugdeep | For AD Logs
2 | C:\lepidedebugdeepdeep | For AD Logs
3 | C:\lepidedebugdeepgp | For GPO Logs
4 | C:\lplogondbg | On the end computer for Logon Logoff debug
5 | C:\LPEnumADUser and collect the file InitDlg.txt | Web Console
6 | C:\dumpqry_one\log.txt (create this file log.txt in this folder to generate logs) and C:\LepideScanLog | Permission Scans
7 | C:\Program Files (x86)\Lepide Data Security Platform\FSA\MBExchLogFile.txt | Exchange Permission Scan
8 | C:\LepperQuerylog (create this folder and run the PBO report) | Permission by Object report not generating
9 | Search-mailboxauditlog -Showdetails | out-file c:\logs.txt | Command to check the last date of access performed in Exchange Server for Non-Owner Mailbox issue
10 | Customer not receiving Threat Model Alerts emails.
11 | Customer having issue with Agent installation on Server core OS. | From the Server OS GUI machine, check the file OLEDLG.dll from the path C:\Windows\system32 and C:\Windows\Syswow64. Copy the file from each location and paste it in Server Core OS in the same locations (C:\Windows\system32 and C:\Windows\Syswow64). Then Reinstall the Agent.
12 | Receiving Critical Notification for LASALERT. | Delete these three keys from registry LASAlertsDetails, LASALerts_err, LASAlerts_stat Registry path: HKEY_Local_Machine --- Software ---- Wow6432node----LepideAuditor Suite-----LepideAuditorSuite----LCILPEL
13 | C:\PDAlertAD | For debug log on threat model for AD
14 | C:\Lp_ndbg | For Debug log in Non Owner mailbox
15 | lepidedebugdeep LepideDebugDeep_Bkp | For AD back up issues.
## File Server
1 | C:\Windows\LFSAgent\DeepLog | Stop the auditing from the File Server Settings Console. Create the folder on Agent folder in the file server. Start the auditing again. Update the agent. Wait for 5-10 mins till the agent crashes again. Rename this DeepLog folder and send it to us.
2 | C:\Windows\LFSAgent\FSAAgentLog.txt | Collect this file for any agent related issue in case of indirect insertion.
3 | FSAAlertLog in the installation diretory | For File Server alert issue with change alert
4 | FSAAlertLog_ALLCOMP in the installation direcotry | for other components alert issue except file server
5 | PDAlertFSA in the installation directory | For File Server Threat Model
## SIEM
C:\lepthadbg_M | SIEM alert debug log
C:\lepthadbg_SIEM
## Archive
Archiving
Normal Debug Logs for Archiving | Lepide Data Security Platform\ArchiveModules\Logs
enable deep log for Archiving, create a file under this location | Lepide Data Security Platform\ArchiveModules\SQLArchiver_LogTrigger
## SharePoint on Premise
## Exchange Online
1 | ExchangeOnlineErrorLogs > DebugLog | When the client reports and issue with EXO time stamp is not updating for Data insertion, create these log folders under Lepide installation dorectory> Exchange online folder. The DebugLog folder must be created within ExchangeOnlineErrorLogs folder.
## Scheduler
1 | C:\sch_elmp | To get debug logs of scheduler
## Current Permissions Analysis
S. No. | Folder Path | Symptoms
1 | C:\dumpqry_one\log.txt
2 | C:\LepideScanLog
3 | <installation directory>\FSA\CPALog
4 | <installation directory>FSA\MBExchLogFile.txt | This is for Exchange
## LUPER
1 | <installation directory>\LUPER\ShowLog | This writes the logs for LUPER issues, like, email notification failed to send.,etc.
## Web Console
1 | C:\LPEnumADUser
## SQL Server
1 | Se
## Session Recording
1 | C:\Windows\M_ourfol3, | On the Agent Machine to check Session rec agent is installed
## More in Troubleshooting When Using the Platform
- Excluding Folders from Inheritance in the Lepide Data Security Platform

---

PAGE: Troubleshooting Large NetApp File Server Database Size of 2TB
FILE: kb-troubleshooting-large-netapp-file-server-database-size-of-2tb.html

# Troubleshooting Large NetApp File Server Database Size of 2TB
Issue with NetApp File server database size very big.
The Customer informed us that one of their NetApp file server databases has grown very large about 2TB in size.
Steps to troubleshoot and fix the issue are as follows:
- We checked and observed that the version of Lepide is 26.1.
- We checked that the size of the database for one of the NetApp file servers is 2TB and we also checked that the creation date of that database is 2024.
- We checked that the recovery model of that database is set to simple.
- We checked the Audit policy of the NetApp File server. The Audit policy is set up as per the customer choice to audit the shared folders.
- We created a new database for that NetApp file server from the File server settings console.
- We also suggested that the customer keep the old database in a safe place and when they want to recover any data from that old database, they can use the Explore backup option and view the old data.
- We also setup the Archive of the newly created database of the NetApp File server.
- We suggested that the customer continues to monitor the solution.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: Unable to Generate Reports in Lepide Web Console
FILE: kb-unable-to-generate-reports-in-lepide-web-console-audit-database-cannot-be-accessed.html

# Unable to Generate Reports in Lepide Web Console – Audit Database Cannot Be Accessed
### Issue
Users are unable to generate reports from the Lepide Web Console and receive the following error message:
Error! Audit database (Lepide_AD_18March26) cannot be accessed.
The reason may be:
- No Network connectivity
- Invalid user name or password
- Auditing database renamed or deleted
- SQL services are not running
### Symptoms
- Reports fail to generate from the Lepide Web Console.
- The Web Console displays the "Audit database cannot be accessed" error.
- The Main Console may continue to work normally while only the Web Console is affected.
### Cause
This issue can occur if the required Microsoft ODBC Driver for SQL Server is missing or corrupted on the Lepide server. As a result, the PHP application used by the LDSP Web Console is unable to establish a connection to the SQL Server database.
### Resolution
Step 1: Verify the PHP Error Log
- Navigate to the LDSP Web Console installation directory. For example:
E:\Lepide Data Security Platform\LDSP Web Console\logs\php_error
- Open the php_error log file using Notepad .
- Search the log for:
Microsoft ODBC Driver
- If the log contains an error mentioning Microsoft ODBC Driver 17 for SQL Server or Microsoft ODBC Driver 18 for SQL Server , noting the version specified.
Step 2: Install the Required ODBC Driver
- Download and install the required Microsoft ODBC Driver version (17 or 18) based on the error found in the PHP log.
- Once the installation is complete, restart all Lepide Services .
Step 3: Restart the Lepide Server
- Restart the Lepide Server .
- After the server has restarted, restart the Lepide Services once again.
Step 4: Verify the Resolution
- Open the LDSP Web Console .
- Log in to the Web Console.
- Generate the required report.
The issue should now be resolved, and the reports should generate successfully.
### Expected Result
After installing the correct Microsoft ODBC Driver, restarting the Lepide server, and restarting the Lepide services, the LDSP Web Console should successfully connect to the audit database. Users should be able to log in to the Web Console and generate reports without encountering the "Audit database cannot be accessed" error.
After step 3, if restarting the services doesn't work restart the server and restart the services again
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: Unable to Log In to the Web Console After MySQL Reinstallation or Upgrade to LDSP 26.1.1
FILE: kb-unable-to-log-in-to-the-web-console-after-mysql-reinstallation-or-upgrade-to-ldsp-26-1-1.html

# Unable to Log In to the Web Console After MySQL Reinstallation or Upgrade to LDSP 26.1.1
### Overview
Users may be unable to log in to the Lepide Data Security Platform (LDSP) Web Console after reinstalling MySQL or, in some cases, after upgrading to version 26.1.1.
This issue may occur when a MySQL config file retains the previous MySQL connection credentials, but the associated MySQL database no longer exists because of the uninstall of older version of MySQL.
### Scenario
During the Web Console login process, the application uses the a config file to retrieve the credentials required to validate the MySQL connection and create the required database.
If MySQL is uninstalled, the existing database is removed, while the config file remains unchanged as this file is now part of Lepide directory. After MySQL is upgraded/reinstalled, the application may still reference the existing configuration file even though the database is no longer available.
As a result, users may be unable to log in to the Web Console. This issue may also occur after upgrading to LDSP version 26.1.1.
### Resolution
- Navigate to the Lepide Web Console installation directory.
- Open the dbdump folder within the Lepide Web Console installation directory.
- Locate the existing mysqlInfo.ini file.
- Create a backup of the file before deleting it.
- Delete the existing mysqlInfo.ini file.
- Open the Lepide Web Console and attempt to log in again.
Screenshot reference: dbdump folder showing the mysqlInfo configuration file.
### Expected Behavior
When the application detects that the mysqlInfo.ini file is missing, the login process will identify that the database needs to be created.
- The application creates the LDSPV database in MySQL.
- The application generates a new mysqlInfo.ini config file.
- The new file contains the appropriate MySQL connection credentials.
Once the process completes successfully, users should be able to log in to the Web Console.
### Important Note
Back up the mysqlInfo.ini file before deleting it. If the issue persists after following these steps, collect the relevant application logs and contact the Lepide Support team for further investigation.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: Unable to See all Users in the Web Console
FILE: kb-unable-to-see-all-users-in-the-web-console.html

# Unable to See all Users in the Web Console
An issue with the Web Console where all Users are not showing while adding in the Web Console
A customer has informed us that while adding users the in web console all the users are not displaying.
Steps performed to troubleshoot and fix the issue are as follows:
- Login to the web console with the Superuser account as shown below:
- After logging into the web console, go to the Settings option and click on Role Management as shown below:
- Now click on Add Members and then Browse Users as shown below:
- The Customer had informed us that not all users were showing in the Users name list.
- The Customer then showed which user was not in the list. The next step is to go to the Active Directory module.
- From there, find that user and check the properties of that user. In the Account tab, we found that there was another UPN (User Principal Name) showing for that user.
- The next step was to go to the Web Console , click on Settings and then the Manage Domains option as shown below:
- In the Manage Domains option, click on Add Domain and add that other domain by entering all the credentials:
- After adding that domain, go to Role management- Add members , and select the other domain from the Select Domain option and browse the users.
- All the users from that domain are now shown in the list .
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: Unauthorized Changes Detected in Application Files
FILE: kb-unauthorized-changes-detected-in-application-files.html

# Unauthorized Changes Detected in Application Files
Issue:
While launching the Lepide Data Security Platform, the following error appears and the application crashes:
“Unauthorized changes detected in application files. The application cannot be launched due to modified or replaced .exe or .dll files in the installation directory. Please restore the original files or contact Lepide Support for assistance.”
Cause:
This issue typically occurs when certain application files (such as .exe or .dll) are modified, replaced, or flagged by security tools like antivirus, leading to integrity check failure within the Lepide application.
Resolution:
Please follow the steps below to resolve the issue:
- Example: E:\Lepide Data Security Platform
- LepideScanner
- LepideScanner.exe
- Rename files (for example, add .old at the end of the file name).
- After renaming the files, restart the Lepide Data Security Platform Main Console .
Result:
After completing the above steps, the application should launch successfully without showing the error.
Additional Notes:
- Ensure that antivirus or security tools are not blocking or modifying Lepide application files.
- If the issue persists, consider restoring the original files or reinstalling the application.
If the issue continues, please contact Lepide Support for further assistance.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module
- File Server Auditing – Data Flow to Lepide

---

PAGE: Upgrading and Reinstalling the Lepide Data Security Platform
FILE: kb-upgrading-and-reinstalling-the-lepide-data-security-platform.html

# Upgrading and Reinstalling the Lepide Data Security Platform
## On this page
- 1. Introduction
- 2. How to Determine the Current Version of the Solution
- 3. Downloading the Latest Version of the Solution
- 4. Export the Database
- 5. Upgrading the Main Console
- 6. Upgrading the Web Console
## 1. Introduction
The purpose of this section is to take you through the steps required to uninstall and re-install the Lepide Data Security Platform (LDSP) to the most up-to-date version of the solution.
## 2. How to Determine the Current Version of the Solution
The current version of the Solution is in the top-left corner of the window. It can also be determined by clicking the information symbol.
## 3. Downloading the Latest Version of the Solution
Visit the Customer Portal to download the latest version: https://www.lepide.com/customerportal/
## 4. Export the Database
### 4.1 Export the Database from the Web Console
All your custom folders, reports and subscriptions can be retained after the Web Console has been upgraded. This is done by exporting the database before uninstalling the Web Console and then importing the database after installing the new version of the Web Console. The steps to export the database are given below. The steps for importing the database are given in Section 0 of this guide.
#### 4.1.1 Taking Backups of Certificates
The steps for taking backups of Certificates are as follows:
- Take a backup of the SSL Certificate from the LDSP root folder certificate files
If the SSL is installed in different location, please take the backup from that location
Backup the SSL Certificate
- Take a backup of http.conf from the LDSP web console > apache > conf folder
Backup the http.conf File
- Take a backup of httpd-ssl.conf from the LDSP web console > apache > conf folder > extra
Backup the httpd-ssl.conf File
To Export the Database:
- From the Role Management Screen, select Export Database:
Export Database
- Click the Export Database button
- The screen will show Loading at the top
- The export may take some time.
- When it is finished you will see the exported file in the Exported Files section of the Admin Console
- When it is finished you will see an SQL file in your Downloads folder. This will start with ‘lepideReportViewer_Backup’ and will be an SQL file type . For example: lepideReportViewer_Backup_(19-00-02_09-07-2025)
#### 4.1.2 Uninstalling the Web Console
- To uninstall the web console, double click the unins000.exe file and follow the instructions to uninstall.
Uninstall File Location for the Lepide Web Console
- Rename the web console folder in Lepide Data Security Platform directory
Delete/Rename the Web Console Folder
When upgrading the Web Console, you will need to uninstall the current version and then rename the LDSP Web Console folder. Once this is done, install the new version and then reconfigure the Web Console to your requirements. Please refer to the following guide for further information on how to do this: How to Install the Web Console - Lepide Data Security Platform
## 5. Upgrading the Main Console
### 5.1 Uninstalling the Agents
To successfully uninstall the software, it is necessary to uninstall the agents of the added components individually.
For Data Discovery & Classification (DDC), do not uninstall the agent from the existing version before the Solution has been upgraded.
Only once the Solution has been upgraded to the latest version, should the DDC agent be uninstalled and then re-installed.
- Click the Settings icon on the left-hand side of the screen. All the components are listed under Component Management.
#### 5.1.1 Active directory, Exchange, Group policy
This is only applicable if you have configured Active Directory with an Agent
- To uninstall agents for Active Directory, Exchange, and Group Policy, click on the Active Directory component in the tree structure on the left-hand side of the screen.
- Click on the Uninstall Agent option on the right-hand side of the screen to select an agent to uninstall
Active Directory Settings
#### 5.1.2 File server
- Click on the To configure File Server button
File Server Settings
To Backup the Configuration of the File Server:
- Add a new backup for the configuration of the File server, this will contain the existing Rules and Policies.
File Server Configuration Settings
To Stop Auditing and Uninstall the Agent:
- The Stop Auditing and Uninstall Agent options are to the right-hand side of the File Server settings screen
#### 5.1.3 SQL Server
- Select Stop Audit to stop auditing before the upgrade. This is found in the Actions section on the right-hand side of the screen
Stop Auditing on SQL Server
#### 5.1.4 Other Agents
Before uninstalling Agents ensure that you note/save the details of Agents to re-install after upgrading the LDSP
- From the Settings screen, select Agent Settings to see all other installed Agents:
Agent Settings
- Select an Agent to be uninstalled
- Click the Remove Selected Agent(s) icon:
The Uninstall Agent dialog box is displayed:
Uninstall Agent
- Select Uninstall
#### 5.1.5 SharePoint, O365 Components, Cloud Components
There are no agents installed for these components so we can skip the Agent Uninstall
### 5.2 Uninstalling the Solution
After the successful uninstallation of the agents, we can now uninstall the solution.
- Open the Installation directory. By default, the location is the C Drive.
Uninstall File Location for the Lepide Data Security Platform
- Run the unins000.exe as an Administrator and follow the steps to uninstall.
### 5.3 Installation of the Solution
- Extract the downloaded Zip file
- Select the Lepide DSP folder from the extracted folders
- Right click to access the properties of the setup.exe under the Auditor Suite folder to confirm that the attributes of the .exe are not selected:
- Unlock the exe
Setup.exe Properties
- Run the Setup_26_1_1.exe as Administrator
Make sure you select the same location as was used previously for the installation directory. If the location was not the default, browse to find the original location
- After installation of the LDSP, update the Service Credentials
Service Credentials
#### 5.3.1 Installing the Agents
If you have uninstalled the Agents, then you will now need to re-install the Agents
After the successful installation of the solution, the agents should be re-installed by following the steps below:
#### 5.3.2 Active Directory, Exchange server, Group policy
Select the Domain, Properties, Advanced Domain Configuration, check the check boxes for Change Auditing for the relevant components.
#### 5.3.3 File Server
- Go to Settings , Component Management , File Server and click on configure File Server :
- Enter the Service Rights and Install the Agents.
#### 5.3.4 SQL Server
- Click on Start Audit after the upgrade
#### 5.3.5 Data Discovery and Classification Agents
To Uninstall the DDC Agent:
Before uninstalling the Agents ensure that you save the configuration details of the Agents
For DDC, the agent needs to be uninstalled after the upgrade of the Solution. The steps to do this are as follows:
- Click the Data discovery & Classification icon to view the Data Discovery and Classification screen:
Data Discovery and Classification
- Click on the Agents tab to see the installed agents
- Click on the icon to uninstall an agent. The following dialog box appears:
- Select the agent to be uninstalled and click Uninstall
The steps to re-install the DDC Agents are as follows:
- Click the Data discovery & Classification icon to view the Data Discovery and Classification screen and click on the Agents tab
- Click on the icon to install an agent. The following dialog box appears:
Install Agent
- Select the agent to be Installed and click Install
#### 5.3.6 Other Agents
- From the Settings screen, select Agent Settings:
- Click the Add Agent icon (top right of the screen)
- The Add Agent dialog box is displayed:
Add Agent
- Enter the details for the agent you want to add
- Click OK
### 5.4 Confirmation of Successful Install
- From the States & Behavior screen, select All Environment Changes
- Select Today , Generate Report .
All Environment Changes Report
- Look for the current changes.
## 6. Upgrading the Web Console
### 6.1 Installation of the Web Console
- The default location of the LDSP Web Console installation file LDSP Web Console.exe is as follows:
: Default Location for LDSP Web Console.exe
- Double click LDSP Web Console.exe
Security Warning
- Handle the security warning if it appears:
The LDSP Web Console setup wizard should start automatically. The first screen is shown below:
Accept the Licence Agreement
- Accept the License Agreement and click Next
- The following screen is displayed:
Add the Port Number
- Add the web server port number. The default port of 7779 is used by the LDSP Web Console but you can use any free port you have available.
- Click Next to continue
The following dialog box appears:
Preparing to Install
- Select either Automatically close the applications or Do not close the applications as required
Installing
- Click the Install button and the following dialog box will be displayed showing the progress of the installation:
Installation is Running
The percentage progress of the installation will be shown as it runs:
Progress Indicator
- Click Finish when the Installation has completed:
Installation Complete
- Install the SSL Certificates into the root folder of the LDSP web console
#### 6.1.1 Installing MySQL
The prerequisites required are to set up Administrator Privileges
Step 1: Download MySQL Installer
- Visit the official MySQL download page: https://dev.mysql.com/downloads/installer/
- Select Windows (x86, 32-bit), MSI Installer
- Download the file: mysql-installer-community-8.0.45.0.msi
Download mysql-installer-community-8.0.45.0.msi
- Save the installer to your Downloads folder
Step 2: Install MySQL
- Right-click the downloaded mysql-installer-community-8.0.45.0.msi file
- Select Run as Administrator
- Click Yes on the User Account Control (UAC) prompt
In the MySQL setup wizard:
- Choose the Server only setup type
- Click Next
Choosing a Setup Type
- Select the MySQL server version and Click Execute to install any missing requirements
Installation
- Wait for the installation to complete (5-10 minutes)
Wait for the Installation to Complete
Step 3: Configure MySQL Server:
- Launch the MySQL console and provide following details:
- Type/Networking : Development Computer
- Enter Port : This port will be used in web console
- Authentication : Use Strong Password Encryption
- Grant default selected permissions
- Click Execute to apply the configuration
- Click Finish
NOTE : To create a user on the MySQL server, assign the minimum role of DB Admin privileges.
#### 6.1.2 Import the Database
Once the Web Console has been installed, the database containing all your custom folders, reports and subscriptions can be imported. The steps to do this are as follows:
- Choose Import Database
- Click the Import Database button
- A list of files in the Download folder appears:
Select the Database File to Import
- Select the database file to be imported
- Click Open
- A message box appears:
Confirmation to Import Database
- Click Import and the following message box is displayed:
Importing Database
The import may take some time.
- After importing the backup, logout from the LDSP Web console
- Then, Go to Task Manager and restart the MYSQL Services
Task Manager - Restart MYSQL Services
After restarting SQL Services, you need to configure Service Credentials
- Right Click on Component Management
- Click on Configuring Service Credentials
Configure Service Credentials
Service Credentials Updating
Service Credentials Updated
- Then Login to the LDSP Web Console
### 6.2 Confirmation of a Successful Install
- From the Web Console, select Lepide Auditor, Reports
- From the list of reports, select All Environment Changes
- Select Today’s date and click Generate Report .
- Look for the current changes
## More in Using the Platform
- Web Console User Guide
- Lepide AI User Guide
- e Discovery User Guide
- Using Lepide Reports
- How to Configure Threat Detection Workflows
- How to Report on Stale Data
- How to Secure Copilot using Lepide
- How to Compare Group Policies

---

PAGE: User Account Gets Locked Out When Adding a New Domain in LDSP Web Console
FILE: kb-user-account-gets-locked-out-when-adding-a-new-domain-in-ldsp-web-console.html

# User Account Gets Locked Out When Adding a New Domain in LDSP Web Console
### Issue
The user account gets locked out when adding a new domain in the Lepide Data Security Platform (LDSP) Web Console .
### Cause
The newly added domain may be configured with different credentials from the existing domain. This can result in repeated authentication attempts and cause the user account to become locked out.
### Resolution
- Log in to the LDSP Web Console using the Super Admin account.
- Navigate to: Settings → Manage Domains
- Select the newly added domain and click Edit .
- Update the Username and Password fields with the same credentials that are being used for the existing domain .
- Save the changes.
- Relaunch the LDSP Web Console.
- Verify that the user account is no longer getting locked out and that the newly added domain is working as expected.
Note
Ensure that the username and password entered for the newly added domain are correct and match the credentials configured for the existing domain.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: User Password Expiration Reminder
FILE: kb-user-password-expiration-reminder.html

# User Password Expiration Reminder
## On this page
- 1. Introduction
- 2. Configuring the User Password Expiration Reminder
## 1. Introduction
The Lepide User Password Expiration Reminder makes it easy to streamline password management. You can set up automated emails to notify users of their password expiry date and reduce your attack surface by cleaning up accounts where passwords are set to never expire.
The User Password Expiration Reminder can be configured while adding a domain or modifying an existing domain.
## 2. Configuring the User Password Expiration Reminder
The User Password Expiration Reminder is found in Advanced Domain Configuration:
To display the Advanced Domain Configuration screen:
- Click the Settings icon
- Click on the Active Directory Component and the following screen will be displayed:
Active Directory Settings
- Click Properties (found on the right-hand side of the screen)
The Domain Credentials dialog box is displayed:
Domain Credentials
- Choose Advanced Domain Configuration (from the left-hand list of options) and the Advanced Domain Configuration dialog box is displayed:
User Password Expiration Reminder
- Check the User Password Expiration Reminder option to enable it.
- Once enabled, you can click the adjacent icon to access its settings.
### 2.1 User Password Expiration Reminder Settings
Settings for User Password Expiration Reminder
Follow the steps below to configure this setting:
- Select Organizational Units: Here, you need to specify organizational units on which this configuration will be applied. The default value is All .
- Click the icon to select the organization unit on which you want to apply the password expiration reminder. The following dialog box appears:
Selecting the OUs
- Check the boxes of the Organizational Units for which you want to enable this feature. You can uncheck the boxes to exclude them.
- Click OK to apply the settings. It takes you back to the Password Expiration Reminder Settings dialog box.
User Password Expiration Reminder Settings
- Select Time: You can select the time at which you want to send the password expiration reminder alerts to the users.
- Sender's Email Account : Select the email account from which you want to send the alert emails. The added email accounts of Message Delivery Settings will be listed here in the drop-down menu. You can also click the icon to add another account.
- Select the number of days after which the passwords of users are going to expire.
- Enter the email addresses of the recipients, who need to be notified about the list of users whose passwords are going to expire.
- You can select the alert email template for the administrator.
- Click the icon to add a new email template using the following dialog box:
Adding a New Email Template
- Enter the name for the new template.
- The bottom section lets you select the columns, which will be added to the email. Check the boxes of information that you want to be included and uncheck the boxes to exclude them.
- Click OK to add the template and go back to the previous wizard.
- You can select an email template and click the icon to modify it.
- Click the icon to remove the selected email template.
- Notify Users : You can configure the settings to notify the users whose passwords are going to expire.
Options to Notify the User
- Everyday if password expires in : Select this option to send the notifications every day to the users whose password is going to expire in the specified number of days.
- Send first notification when password expires in: First notification will be sent when the password is going to expire in the specified number of days.
- Send second notification when password expires in : Second notification will be sent when the password is going to expire in the specified number of days.
- Send last notification when password expires in : Third and last notification will be sent when the password is going to expire in the specified number of days.
- Only when password expires in : Select this option to send a notification only when the password is going to expire in the specified number of days.
- User Notification Text : It contains the text, which will be sent to the users in the notifications. You can modify the text as per the requirement. Use %USERNAME% code for usernames and %DAYS% for the number of days after which the password is going to expire.
The following is a screenshot of the configured settings:
Sample Details
- Click Apply to apply the User Password Expiration Reminder settings.
The following message box appears:
Settings Successfully Applied
- Click OK
### 2.2 How to Customize the Logo on Email Notifications
The logo on the email notifications can be customized by following the steps below:
- Stop the LepideDSPSvc Service on the Lepide Server.
- Create a folder named RemoveLogo under the default installation directory. By default it is this path: "C:\Program Files (x86)\Lepide Data Security Platform\LUPER"
- For using your own logo, place that logo under C:\Program Files (x86)\Lepide Data Security Platform with the name ReplaceLepideLogo.png
- Start the LepideDSPSvc service.
- Verify and test the notification.
## More in Using the Platform
- Web Console User Guide
- Lepide AI User Guide
- e Discovery User Guide
- Using Lepide Reports
- Upgrading and Reinstalling the Lepide Data Security Platform
- How to Configure Threat Detection Workflows
- How to Report on Stale Data
- How to Secure Copilot using Lepide

---

PAGE: Users Cannot View Reports in the Web Console After Assigning the Data Viewer Role
FILE: kb-users-cannot-view-reports-in-the-web-console-after-assigning-the-data-viewer-role.html

# Users Cannot View Reports in the Web Console After Assigning the Data Viewer Role
### Overview
Users may be unable to view reports in the Lepide Web Console even after being assigned the Data Viewer role. This can happen when the reports have not been shared with the respective users.
### Cause
Assigning the Data Viewer role does not automatically grant users access to all reports. The required reports must also be shared with the respective users through the Auditor module in the Web Console.
### Resolution
To allow users to view reports after assigning the Data Viewer role, follow the steps below.
Step 1: Open Auditor
- Log in to the Lepide Web Console.
- Navigate to Auditor.
Step 2: Locate the Report
- Locate the report you want to share with the user.
- Find the Actions column in the report list.
Click the three-dot menu next to the report name. If the Actions column is not visible, scroll horizontally to the right.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: Using Lepide Reports
FILE: kb-using-lepide-reports.html

# Using Lepide Reports
## On this page
- 1. Introduction
- 2. Running a Report
- 3. Sorting a Report
- 4. Applying a Filter to a Report
- 5. Exporting a Report
- 6. Adding Reports to My Lepide
- 7. Creating a Customized Report
- 8. Remove, Move or Share a Report
- 9. Subscription
## 1. Introduction
There are hundreds of pre-defined reports available for each of the different components within the Solution and these reports can be filtered, sorted, and searched as required. Reports can be scheduled to run automatically, saved, and exported for further analysis.
## 2. Running a Report
From the Home Screen, choose a Lepide Category – this can be either Lepide Auditor, Lepide Trust, Lepide Detect or Lepide Identify. For this example, we will look at Lepide Auditor.
The Reports Window is displayed:
Reports Window
Here all reports available within Lepide Auditor are displayed.
- To see the reports within a folder, click the folder name – for example File Server
- To expand the list of reports within a folder, click the + icon
- To view a particular report, click the report name. In this example the All File Server Interactions Report has been selected:
All File Server Interactions Report
### 2.1 Specify a Date Range
- From the top of the screen, click on the date to choose a date range from the list
Date Range Filter
- Select a date range from the list
- Click the Generate Report button to run the report for the specified time period
Generated File Server Interactions Report
## 3. Sorting a Report
Reports can be sorted by clicking the arrow next to the column heading. When clicked, the arrow changes to blue and shows in the direction of the sort.
Here the Operation has been sorted ascending (a-z) by Operation:
Sorting a Report
- Click the arrow again to sort descending (z-a)
## 4. Applying a Filter to a Report
There are two ways to apply filters using the Lepide Web Console and these are explained below:
### 4.1 Applying a Filter using the Filter Icon
- To apply a filter to the report, click the Filter icon:
The Modify Filters dialog box is displayed:
Modify Filters
- Click the Select drop down list to choose the column to filter by. In this example we will choose Operation
Choose a Column to Filter By
Operation now appears in the dialog box with blue highlight:
Filter Shows with Blue Highlight
- Click the Edit Filter icon next to the relevant column name (highlighted blue)
Filter Criteria
- Click the Select drop down and choose from the criteria options available. In this example, we are filtering by Operation and so can choose between Include or Do Not Include:
Filter Condition
Select the Column(s) to Filter By
- Choose the column(s) you want to filter by. In this example, we will filter by File Copied
- Click Apply
- Click Generate Report
- The report will run and will display the filtered data:
File Server Interactions Report with Filter
In the example above, a filter for File Copied has been applied and the details of this filter are shown at the top of the screen:
Details of the Filter Applied
- To change the filter, click again on the Filter icon and the Modify Filters dialog box is displayed
- Make the changes as required, then as before, click Apply and then Generate Report
- To remove a filter, from the Modify Filters dialog box click the icon.
### 4.2 Applying a Filter Using the Column Headings
Filters can be added by typing directly into the column heading. As you type, the report will display the filtered data.
Filter Applied Using Colum Heading
In the example above, ‘File Copied’ has been typed into the Operation column to filter by File Copied
## 5. Exporting a Report
Reports can be exported to CSV and PDF file formats. Exporting to CSV will be instant whereas the PDF option will take longer as it has the formatting to export as well as the data.
To export a report:
Export Options
- Choose either CSV or PDF from the menu
A message is displayed:
Export to PDF Message
Exported Files
- Click on the Exported Files button to see the progress of the export and to see the exported file once the process is complete
## 6. Adding Reports to My Lepide
Home Screen
The My Lepide Dashboard on the home screen lists any reports and dashboards that you have added to My Lepide , providing an easy way to find and run the reports you use frequently. Any report can be added to My Lepide whether it is a predefined report or a custom report.
To add a Report to My Lepide :
- From the Home Screen, choose a Lepide Category, for example, Lepide Auditor
- The Lepide Auditor Dashboard screen is displayed
- From the top of the screen, choose a category, for example, Lepide Auditor and select Reports
The Reports screen is displayed:
Reports Screen
- Find the report you want to save to My Lepide
- Slide the icon in the My Lepide column to the right to add the report to the My Lepide Dashboard
Report Added to My Lepide
- A message will be displayed at the top of the screen showing that the report has been added to My Lepide and the icon will show as activated as it will now be dark blue:
In the above example, the Failed Logons Report has been added to My Lepide . This can be seen as the icon will show as activated as it will now be dark blue.
- Repeat this for all reports you want to be available from My Lepide
Now your report(s) will be displayed when you choose My Lepide from the menu bar to the left of the Reports Screen or from the option on the Home screen:
My Lepide Reports
## 7. Creating a Customized Report
Custom reports can be created so that you can choose the columns you want to see and the filters you need to apply. The report can be saved and run as required.
To create a custom report:
- From the Home screen, choose a Lepide Category, for example, Lepide Auditor
The Auditor - Reports screen is displayed:
- To create a report, click the Create Report button on the top right of the screen
The Create Report dialog box is displayed:
Create Report
- Enter a Report Name
- Select from Folder List the Folder which contains the pre-defined report on which you are basing this customized report. Your customized report will be stored in this folder. For the Files Copied Report, the folder is File Server.
- Select from Predefined Reports the Predefined Report that this customized report is to be based on
- Add an optional Description
- Click Next
- The Report Editor screen is displayed with the report name at the top:
Report Editor Screen
The columns are those used in the predefined report (selected previously in the Create Report dialog box) which this custom report will be based on.
To the top left of the screen are two Tabs: Filter and Columns
With the Columns Tab selected there are column headings at the top and to the side of the screen. The column headings at the side can be used to remove columns by clicking the x icon and change the order of columns by dragging them to a new position.
In this report example, the fields When and Server Name cannot be removed as they are integral to the running of the report.
- To reinstate a previously deleted column name, click the Select drop down menu and choose the column name
- Click the Filter tab to add filters for the report. For more information about adding a filter, please refer to Section 6 of this guide
- When finished, click Save. This will save any changes you’ve made to the columns or filters and you will return to the Reports screen
- Choose Generate Report to run the report
The report will be stored in the folder you specified in the Create Report dialog box and will be saved with all the customized options you have chosen
### 7.1 Edit a Customized Report
- To make changes to a customized report, click the Customize Report icon (next to the Filter icon)
This takes you to the Report Editor screen
This will show your customized report with the columns and filters you specified previously
Edit a Customized Report
- Make changes as required
- Click Save when finished
## 8. Remove, Move or Share a Report
Custom reports can be removed, moved or shared while predefined reports can be shared
### 8.1 To Remove a Custom Report
Remove, Move or Share
This menu option to Remove, Move or Share the report will appear
- Choose Remove
The following dialog box will appear:
Confirmation to Remove a Report
- Click Remove to remove the report
### 8.2 To Move a Custom Report
- Click the icon and choose Move Report
The Select a Folder dialog box is displayed:
Select a Folder
- Select the folder to move the report to
- Click Done
### 8.3 To Share a Report
- Click the icon and choose Share Report
The Select User(s) or Group(s) dialog box appears:
Select Users or Groups
- Select Browse Group(s) or Browse User(s) and click the Select User/Group button
A list of users or groups will be displayed:
Select the User(s)
- Select the user(s) to share the report with and click Done
A Successfully Shared message box will be displayed.
The Share information is shown in the Reports screen under Shared With and Shared By
In this example the Failed Logons report was shared with Jill by Paul:
Share Information
## 9. Subscription
Subscribing to a report enables the automated, regular execution of the report, eliminating the need to manually run it each time.
Subscription
- To add a subscription, from the Admin Console, click the Subscribe button
The Add Subscription wizard will start:
Add Subscription - General
- Add the Subscription Name and Description
- Select the reports to subscribe to:
- To search for reports, click in the Search Reports box and type all or part of the report name to see a list of relevant reports:
Search Reports
- To see the reports for each Lepide category, select either Lepide Auditor , Lepide Trust or Lepide Identify :
Select Lepide Category
- Once one or more reports have been selected, click Next
The Filters window is displayed:
Add Subscription - Filter
- Click Add Filter to add a filter for the selected report:
Add Filter
The Delivery Settings window is displayed:
Delivery Settings
To specify the settings for how the reports should be delivered:
- Click Add Action
The Configure Report Delivery Action window is displayed:
: Configure Report Delivery Action
Add the following details:
Delivery mechanism: Select either Send Email or Save Report on Disk .
If Save Report on Disk is selected, the path where the reports will be saved is displayed and the Report Format of CSV or PDF can be selected. If Send Email is selected, then the email options are displayed as follows:
Sender’s Email Account: Select the email address from the drop-down list or click Add New Email Account to add a new email address
Recipient’s Email: Type the recipient’s email address into the text box. Separate multiple emails with a ‘,’.
Select the Report Format of either CSV or PDF
- Click Done when finished
The Subscription Schedule window is displayed:
Subscription Schedule
- Click one of the schedule buttons to add either a Monthly, Weekly or Daily Schedule
- Select Process subscription remotely if required
- Select an Agent Server from the drop-down list or choose Add Agent to add a new Agent
- Click Done when finished and the Subscription will be saved
## More in Using the Platform
- Web Console User Guide
- Lepide AI User Guide
- e Discovery User Guide
- Upgrading and Reinstalling the Lepide Data Security Platform
- How to Configure Threat Detection Workflows
- How to Report on Stale Data
- How to Secure Copilot using Lepide
- How to Compare Group Policies

---

PAGE: Virtual Appliance Deployment Guide - Lepide Data Security Platform
FILE: kb-virtual-appliance-deployment-guide-lepide-data-security-platform.html

# Virtual Appliance Deployment Guide - Lepide Data Security Platform
## On this page
- 1. Introduction
- 2. Virtual Deployment
- 3. Importing the Virtual Machine from Image to VMware
- 4. Importing the Virtual Machine from Image to Hyper-V
- 5. Configuring the Virtual Appliance
- 6. Configure Service Credentials
## 1. Introduction
Welcome to the Virtual Appliance Deployment Guide of Lepide Data Security Platform. Lepide Data Security Platform now offers new deployment options in addition to the traditional on-premises deployment. This Virtual Appliance deployment will get you up and running in less than 15 minutes.
- Virtual Appliance: Lepide Data Security Platform can now be deployed as a virtual appliance using VMware AND Hyper-V. Virtual Appliance is essentially a VM image file with pre-installed Lepide Data Security Platform.
## 2. Virtual Deployment
The section below explains how to import the virtual appliance into VMware AND Hyper-V with installed Lepide Data Security Platform. The following configuration options are available:
- Generalized Windows Server 2019 Datacenter
- 180-day evaluation version
- Microsoft SQL Server 2019 Express with native Reporting Services installed.
### 2.1. Requirements to Deploy the Virtual Appliance
This section basically covers the software and hardware requirements where Lepide Data Security Platform is going to be deployed. The requirements are as below:
- Software Requirements
- Hardware Requirements
NOTE : The requirements below are sufficient only for evaluation purposes only. Refer to the Lepide Data Security Platform Installation and Configuration guide to Install Lepide Data Security Platform in production environments.
#### 2.1.1. Software Requirements
The minimum software requirements are:
- VMware – VMware ESXi 5.1, 5.5, 6.0, 6.5
- VMware – Workstation 11 and 12
#### 2.1.2. Hardware Requirements
When deploying Lepide Data Security Platform Virtual Appliance, a pre-configured virtual machine is created. Presented below is the default hardware configuration of the VM where Lepide Data Security Platform Virtual Appliance is going to be deployed:
- Processor: 8 cores
- RAM: 32 GB
- Hark Disk: 1 TB for Virtual Appliance Setup
- Total Video Memory: 16 MB
- Network Adapter: vmxnet3
- Other: Check and upgrade VMware tools during power cycle
### 2.2 Standard Resource Recommendations for a Virtual Appliance
#### By Use Case
Although the information below may vary, here are our recommendations based upon what we understand from our previous experience deploying Lepide DSP on a virtual appliance based on required modules/components:
#### 2.2.1 Use Case 1
Modules: Auditing, Permission Scanning & Anomaly Detection
Change Frequency = 50K changes per day, Permission Scan Data set = Max 50K Files and Folders
Components : AD & File Servers
Total Machines Required: 1
Lepide + SQL Server Specs: 1 Machine
- CPU: 8 Cores
- Disk: 1 TB
#### 2.2.2 Use Case 2
Components : AD, File Servers & M365
- RAM: 48 GB
#### 2.2.3 Use Case 3
Modules: Auditing, Permission Scanning, Anomaly Detection, Data Discovery & Classification
DDC Data set = Max 100 GB
Components: AD, File Servers
Total Machines Required: 2
- CPU: 12 Cores
Data Discovery & Classification Agent Server: 1 Machine
- CPU: 6 Cores
- RAM: 16 GB
- Disk: 200 GB
#### 2.2.4 Use Case 4
Components: AD, File Servers & M365
- CPU: 16 Cores
- RAM: 64 GB
- RAM: 20 GB
OS Version: Any windows OS above Windows Server 2016 (Latest edition preferred)
OS Edition: Any version above SQL Server 2016
.NET Framework: 6.0 and above (Inbuilt in latest OS Versions)
Disclaimer - The recommendations above are to be used as guidelines only, exact requirements will vary from case to case .
## 3. Importing the Virtual Machine from Image to VMware
To import the Virtual Machine from image to VMware, please follow the steps below:
- Go to File and click on Open
Open Virtual Machine
- 2. On the next screen, select LepideApplicance.ova from the location you have downloaded it.
Select LepideApplicance.ova
- On the next screen, please select a name for the VM and click Import.
Import Virtual Machine
Once you import the machine it will be visible in the VMware console with the provided name and will be ready to use.
## 4. Importing the Virtual Machine from Image to Hyper-V
Please follow the instructions below to import the virtual appliance into Hyper-V server:
- On your Hyper-V server, unzip the Lepide virtual appliance package to the specified location.
- Navigate to Start, All Apps, Hyper-V Manager.
- In the Hyper- V Manager, navigate to Actions, Import virtual machine and follow the Wizard instructions:
Locate Folder - Browse for the folder that contains extracted Lepide virtual appliance
Select Virtual Machine - Select Lepide Virtual Appliance
Choose Import Type - Choose the import type that best suits your needs
Choose Network Type - Select a virtual switch
Summary - Review your virtual machine settings. Click Finish to exit the wizard
NOTE : If your Hyper-V server runs Windows Server 2012, instead of importing a virtual machine, select New virtual machine . Proceed with the wizard: set the startup memory to 4096 MB, specify your network switch and select the Use an existing virtual hard disk option.
- The newly created virtual machine named Lepide Virtual Appliance will appear in the list of virtual machines. Right-click and select Start .
## 5. Configuring the Virtual Appliance
Follow the steps below to configure the Virtual Appliance with Lepide Data Security Platform:
- Once you connect to the virtual appliance, you will see that Windows Server 2019 installation is almost complete. On the Settings page, specify a password for the built-in administrator account. Then re-enter your password. Click Finish .
- On the next page, check the box to accept the agreement and click Proceed .
License Agreement
- If you wish to configure the appliance then click on Yes, Configure the Virtual Appliance , otherwise select No, exit and reboot to do it later.
Configure Virtual Appliance
- Provide a Computer name, NetBIOS Name, Time Zone and SQL Server Password for the VM and click Next .
Lepide Data Security Platform- Virtual Appliance
- Now configure the network adapter according to the required settings or select No if you plan to do it later.
Configure Network Adapters
- Once the network settings are done, the next step is to join the machine to a domain if you wish to, or you can leave it in the workgroup as per your requirements.
Join Appliance to Domain
- The SQL server is automatically configured. The sysadmin server role on SQL server instance is granted automatically to the BUILTIN\administrators group. The user will need to set up the SQL settings in the solution to create the database.
- Reboot the virtual machine and you will be able to launch Lepide Data Security Platform from Start menu or by double clicking the Lepide Data Security Platform shortcut on the desktop.
NOTE : SQL Server
- Windows Authentication and SA Authentication is already enabled.
- Password for SQL Authentication is same as you have set in Figure 7 for the SA Account.
Server Manager
- Group Policy Management is given pre-installed
## 6. Configure Service Credentials
The last step is to configure the solution Service Credentials
- From the Lepide Data Security Platform home screen, click the Settings icon.
- Right click on Component Management and choose Configure Service Credentials.
Configure Service Credentials
The Service Credentials dialog box is displayed:
The Solution needs a domain admin account, this could also be a service account
Service Credentials
- Add the service account credentials and click OK
- 4. Select Default SQL Server Settings from the options on the left hand side
- Enter the SQL server (either LepideDSP\SQLEXPRESS or the hostname of the machine with SQL installed ) together with the credentials set in initial setup
Default SQL Server Settings
- Click Test Connection , then click Apply
As an additional check also ensure the dedicated account has Full Control of the Lepide install folder:
Permissions for Lepide Data Security Platform
## More in Getting Started
- Prerequisites - Lepide Data Security Platform
- System Requirements - Lepide Data Security Platform
- How to Install the On-Premises Platform - Lepide Data Security Platform
- How to Install the Web Console - Lepide Data Security Platform
- Least Privilege Configuration for Auditing
- License Activation Process - Lepide Data Security Platform

---

PAGE: Web Console not Accessible Outside Server
FILE: kb-web-console-not-accessible-outside-server.html

# Web Console not Accessible Outside Server
## On this page
- 1. Issue Summary
- 2. Observations
- 3. Root Cause
- 4. Steps Followed
- 5. Resolution
- 6. Prevention
Product | Lepide Auditor – Web Console
Category | Web Console
Affected Area | Remote Access to Lepide Web Console
Version | 26.1
## 1. Issue Summary
The Lepide web console was only accessible from within the server itself and could not be reached from any external machine or browser. Users attempting to open the web console URL from their own computers received a connection error.
## 2. Observations
- Web console URL works when accessed from the Lepide server directly (localhost).
- Accessing the URL from any other machine on the network results in a connection failure or timeout.
- No changes were made intentionally by the admin, but access stopped working after a Lepide upgrade.
- The Lepide Apache service may appear to be running but the SSL configuration is broken.
## 3. Root Cause
The SSL certificate associated with the Lepide web console was missing or not correctly bound after the upgrade. Additionally, the https.conf & httpd-ssl.conf configuration file in the Lepide web console directory had incorrect or outdated SSL certificate paths, causing the Apache service to fail to serve HTTPS traffic externally.
## 4. Steps Followed
### Step 1 – Confirm the Issue
From an external machine, attempt to access the Lepide web console URL (e.g., https://[LepideServerIP]/). Confirm the connection fails while localhost access works from within the server.
### Step 2 – Locate the SSL Certificate
On the Lepide server, locate the existing wildcard SSL certificate. This is typically saved on the server desktop or in a known directory (e.g., Downloads). The certificate file will usually have a .pfx, .crt, or .pem extension.
### Step 3 – Reinstall the SSL Certificate
Reinstall the SSL certificate on the Lepide server. Ensure the certificate and its private key are correctly placed in the web console directory.
LDSP web console – appache – conf (place httpd.conf here) – extras (put httpd-ssl.congf file here)
### Step 4 – Edit the httpd-ssl.conf File
Navigate to the Lepide web console directory on the server. Locate and open the httpd-ssl.conf file. Update the following fields to point to the correct SSL certificate and key file paths:
- SSLCertificateFile – path to the SSL certificate file
- SSLCertificateKeyFile – path to the private key file
### Step 5 – Restart the Lepide Apache Service
After saving the changes to httpd-ssl.conf, restart the Lepide Apache service to apply the new SSL configuration. This can be done via:
• Services.msc > Find the Lepide Apache service > Right-click > Restart
### Step 6 – Verify External Access
From an external machine, open a browser and navigate to the Lepide web console URL. The page should now load successfully with a valid SSL certificate and allow login.
## 5. Resolution
Reinstalling the SSL certificate and correcting the certificate paths in the httpd-ssl.conf file, followed by restarting the Lepide Apache service, restored external access to the Lepide web console successfully.
## 6. Prevention
- After any upgrade or migration, verify that the Lepide web console is accessible from an external machine.
- Keep a copy of the SSL certificate file in a known, consistent location on the server.
- Document the SSL certificate paths used in httpd-ssl.conf so they can be quickly restored if needed.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module
- File Server Auditing – Data Flow to Lepide

---

PAGE: Web Console Not Generating Reports After Server Migration or Upgrade to 26.1
FILE: kb-web-console-not-generating-reports-after-server-migration-or-upgrade-to-26-1.html

# Web Console Not Generating Reports After Server Migration or Upgrade to 26.1
## On this page
- Issue Summary
- Observations
- Root Cause
- Resolution — Install the Microsoft ODBC Driver on the New Server
- Status
## Issue Summary
After migrating Lepide Auditor to a new server or upgrading to 26.1, the web console loads and is accessible but fails to generate any reports. All reports return the following error - “ Audit database cannot be accessed….” despite audit data being present and the Main Console working correctly.
This issue is specific to post-migration or upgrade scenarios where the new server has not had the required Microsoft ODBC driver installed. The main console and core auditing are not affected — only the web console report generation fails.
## Observations
- The Web Console opens and login works correctly
- All report sections return error - “ Audit database cannot be accessed… . ”
- The Main Console is working fine — reports generate correctly from there
- The Issue started immediately after migrating Lepide to a new server or upgrading to 26.1.
- Re-entering the credentials or restarting the web console service does not resolve the issue
## Root Cause
The Lepide web console uses Microsoft OBDC driver 17 to generate the reports.
### IMPORTANT -
- To confirm if this issue is due to the Microsoft OBDC driver:
- Open the php_errors file located on the Path: Lepide Data Security Platform\LDSP Web Console\logs
- Check for the error of the Microsoft OBDC driver as shown in the screenshot below.
## Resolution — Install the Microsoft ODBC Driver on the New Server
Step 1 – Download the Microsoft ODBC Driver
- Download the Microsoft ODBC Driver from the official Microsoft website. If the Lepide server does not have internet access, download it from a machine that does and transfer the file to the server.
- Official download: Download Microsoft ODBC Driver 17 for SQL Server (x64)
Step 2 – Install the Microsoft ODBC Driver on the Lepide Server
- Run the installer on the Lepide server and complete the installation with default settings.
Step 3 – Restart the Lepide Server
- After the ODBC driver is installed, restart the Lepide Server.
Step 4 – Verify Web Console Report Generation
After restart wait for approx. 2-3 hours as it sometimes takes time to connect in backend.
Next, generate a report to confirm it is now working:
- Log in to the web console
- Navigate to any report section (e.g., AD Changes, File Server, CPA Permission Scan)
- Click Generate Report
- Confirm data is returned correctly
## Status
✅ Resolved — Installing the Microsoft ODBC driver fully restored the report generation in the Web Console.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: Web Console not showing correct Users when adding Members
FILE: kb-web-console-not-showing-correct-users-when-adding-members.html

# Web Console not showing correct Users when adding Members
Issues:
- The Customer informed us that the web console not display correct users when they are trying to add users in the web console.
- The Customer also informed us that when they are trying to add users in the web console, the list of the users that is showing is not the correct one.
Steps taken to troubleshoot the issue are as follows:
- From the web console settings page, go to the Role management option then click on Add members.
- A window opens that shows we need to Select Users or Groups as shown below:
- Click on Browse Users to see the list of the users showing in the Left column “ Users /Group Name ”. The users are displayed but the customer informed that these users are not from their department.
- We checked with the customer that if they have a separate UPN for that department users. We checked that there is a separate UPN showing in Active Directory for those users.
- We added that UPN in the manage domain option in the Web console as shown below:
We added the domain by putting the credentials.
- After that restart the web console and go to the Role management page, click on Add Members and select the second UPN that was added recently.
- The correct users were displayed as per the customer. Selected users and add them by assigning proper roles to those users.
- The Customer is having another issue with M365, in the main console the connection was showing failed for M365 component.
The steps taken to troubleshoot the issue are as follows:
- We checked that the Details section on the M365 component is showing data Error as well as the connection status is showing failed.
- We checked that the Secret Key has expired. Customer login to the EnterID portal with Global administrator.
- Checked that the Secret Key has expired for the corresponding Client ID.
- Created a new secret key and also checked the API permissions as well.
- Added some API permission as it was missing in the customer’s environment.
- In the M365 module entered the new secret key and then validate the credentials.
- After a refresh and updating the service credentials the connection status was showing successful after some time.
- We ensured that the reports are now showing updated records.
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module

---

PAGE: Web Console User Guide
FILE: kb-web-console-user-guide.html

# Web Console User Guide
## On this page
- 1. Introduction
- 2. The Home Screen
- 3. Role Management
- 4. Dashboards
- 5. Creating a Customized Dashboard
- 6. Creating a Custom Folder
- 7. Alerts
- 8. Admin Console Options
## 1. Introduction
The Lepide Web Console provides an accessible and user-friendly interface for the Lepide Data Security Platform, offering a modern, logical, and intuitive layout making it easier to interrogate data with custom filters, and columns.
## 2. The Home Screen
Home Screen
The Home Screen for the Lepide Web Console will be displayed showing the five different Lepide categories, together with My Lepide and Dashboards. Clicking any of these buttons will take you into the relevant option.
The Home Screen Options are:
Lepide Auditor: Track user interactions to sensitive data and key infrastructure
Lepide Trust: Identify permission changes and users with privileged access
Lepide Protect: Identify and adjust overly permissive file or folder access
Lepide Detect: Detect and respond to threats with anomaly detection and alerts
Lepide Identify: Discover and classify sensitive data based on risk and value
My Lepide: Monitor user interactions with sensitive data and critical infrastructure
Dashboards: Overview of data security capabilities for key infrastructure
## 3. Role Management
### 3.1 Adding a New User or Group
The Role Management Console is displayed:
Role Management
- Click the Add Members button
The following dialog box is displayed:
Select Users or Groups
### 3.2 Adding a Group
- Click the Browse Group(s) button
Groups
- The Group(s) Name area will be populated with all the Groups available
- If there are multiple pages of group names, use the First/Previous/Next/Last navigation buttons to move through the pages
- To search for a particular group, click on the Search bar at the top of the dialog box and type the search text
- To add all listed groups, click the button
- To add a specific group, click to select the group and click the button to add it to the selected users list.
- Repeat this last step for any other groups you want to add
- Select the required role of either Admin or Data Viewer :
Select Role
- Click the Add button to add the group(s)
### 3.3 Adding a User
- Click the Browse User(s) button
- The User(s) Name area will be populated with all the usernames available
Users
- If there are multiple pages of usernames, use the First/Previous/Next/Last navigation buttons to move through the pages
- To add all users, click the button
- To add a specific user, click to select the username and click the button to add it to the selected users list.
- Repeat this last step for any other users you want to add
- Select the required role either Admin or Data Viewer:
- Click the Add button
## 4. Dashboards
Lepide Dashboards provide an overview of data security capabilities.
To view a Dashboard, from the Home screen, click Dashboards and a screen listing all categories for Dashboards will be displayed:
List of Dashboards
Select a Dashboard Name, in this example we will look at Identify
The Identify Dashboard is displayed:
Identify Dashboard
- Click the refresh button to refresh the data.
Dashboard with Refreshed Data
### 4.1 Dashboard Options
Dashboard Options
These options are 1 day ago, 7 days ago, 31 days ago and Refresh
### 4.2 Display the Report Behind the Data
Clicking on an area of data within the dashboard will display the report on which the data was based
- In the example below, clicking on the first column in the chart will display the All Environment Changes Report which is the report that this Dashboard chart was based on:
Dashboard Data
- Click Generate to generate the report:
Report Behind the Dashboard Data
## 5. Creating a Customized Dashboard
Dashboards can be customized so that you can choose exactly which graphs you want to see, giving you an immediate visual representation of your data.
You can create customized dashboards for Lepide Auditor, Lepide Trust and Lepide Identify. In this example, we will create a dashboard for Lepide Auditor:
- From the Home Screen, click on Lepide Auditor
The Lepide Auditor Dashboards will be displayed:
Lepide Auditor Dashboards
- Click on the Manage Dashboard button (top right of the screen)
- A list of all dashboards will be displayed:
- Click on the Create Dashboard button (top right of the screen)
- The Create Dashboard dialog box will be displayed:
Create Dashboard
- Add a Name and Description for the dashboard
- Click Create
The Dashboard screen is displayed with the Dashboard name at the top:
Dashboard Screen
- Click Add Graph
Add Graph
- A list of all reports from Lepide Auditor is displayed and this list includes both pre-defined and customized reports.
- Scroll down or click the First/Last/Previous/Next buttons to move through the list of reports. If you know the name or part of the name of the report, type the name into Search Reports and a filtered list of reports will be displayed:
Filtered List of Reports
- In the example above, ‘Files’ has been entered into the search box so a list of reports containing ‘Files’ is listed.
- Choose the report want to include in your dashboard and click Next
The Choose Your Graph Style dialog box is displayed:
From this dialog box select from the following options:
- Choose the type of graph you require from Bar, Stacked Column, Line and Donut
Choose Your Graph Style
- Chart Title : add a title which will appear at the top of the chart
- Label : select a label which will be a field name from the selected report
- Select Top : This is the number of records to be displayed
- Column : This is not applicable for this example as it applies to Lepide Identify only
- Click Submit
The graph will be displayed as a box on the grid with no data displayed yet
- Click Save Dashboard
Saved Chart
- Once saved, you can click the Refresh icon to refresh the data and the chart will be displayed:
Files and Folders Deleted Chart
- Repeat the above steps to add further charts to your dashboard
### 5.1 Editing a Customized Dashboard
To edit a Dashboard:
- From the Dashboards screen, select the dashboard that you want to edit and click the Edit button
- To edit a chart within the Dashboard, click the Edit Chart icon
- This will display the Edit Graph dialog box. Change the options as required and click Save
### 5.2 Sharing a Dashboard
Customized dashboards can be shared and the steps to do this are as follows:
Dashboards Window
- From the Dashboards window, click the icon in the Actions column next to the dashboard you want to share
The following menu will be displayed:
Dashboard Options Menu
- Click the Share icon:
The Select Users or Groups dialog box is displayed:
Select the Users or Groups to Share With
Select Groups or Users and click the Browse button to see a list of Groups or Users
- Select the names of the Users or Groups you want to share the Dashboard with
- Click Done when finished
### 5.3 Dashboard Examples
Here are some examples of the Dashboards available within the Lepide Web Console:
Dashboard with Example Charts
## 6. Creating a Custom Folder
Custom folders can be created in the Lepide Web Console providing an easy way to locate and run your frequently used reports.
To create a custom folder:
- From the Reports screen, select Create Folder
The Create Folder dialog box is displayed:
Create Folder
- Type a folder name and click Submit
A message box appears showing the folder has been created successfully:
Folder Created Successfully
- Click Done
The custom folder will be displayed in the folder list on the left-hand side of the Reports Screen:
Custom Folder in Folders List
- Now when you create a customized report, you can save it in your custom folder
## 7. Alerts
Real-time alerts for all significant security changes are an essential tool to enable organizations to quickly detect and respond to potential threats. All alerts are in real time and are delivered to administrators or selected recipients either to the Lepide Dashboard, via email or directly to any iOS or Android mobile device.
The Lepide Web Console can be configured to execute a customized script whenever an alert is triggered. Scripts can be of the following types: VB Script, PowerShell Script or Batch File.
Using custom script execution, you can shut down users, servers and take other actions to mitigate the effects of a security breach.
Alerts can be set up by either using one of the pre-defined Threat Models or by setting up an Alert on a report. In this guide, we will look at both methods.
### 7.1 Alert Status
- To see a list of Alert Reports, hover over the Detect menu to the left of the screen and select Alert Status:
Alert Status
This will display the Alert Status screen. Here any Alert Reports which have run will be displayed
### 7.2 Alert Configuration
All Alerts are set up from the Alert Configuration screen which is accessed as follows:
- From the menu to the left, choose Detect
Detect Menu
The Alert Configuration screen will be displayed:
Alert Configuration
### 7.3 Threat Models
- There are many threat models included with the Lepide Web Console. A threat model is a predefined alert for a particular scenario and examples of scenarios could be a potential ransomware attack, or files copied. Enabling one of these predefined threat models allows you to generate real time alerts whenever a potential threat is detected.
All the threat models available within the Lepide Web Console are displayed on the Alert Configuration screen, under the Threat Models tab:
Threat Models
The Threat Models can be enabled as needed. They can then be configured to generate an alert and respond to a threat. The example below explains how to enable the Potential Ransomware Attack Threat Model .
#### 7.3.1 How to Enable and Configure a Threat Model
- From the Alert Configuration screen scroll down until you can see the Threat Model you want to enable. You can also type into the search bar at the top to search for a specific Threat Model.
- To enable the Potential Ransomware Attack Threat Model, click the Edit icon
The Edit Alert dialog box will be displayed:
Enable a Threat Model
- Slide the Status toggle button to the right to enable the Threat Model
- Click Next
This will take you to the Filter option:
Filter Option
- On the left of the dialog box, you can see the Threat Model you are working on which is Potential Ransomware Attack .
- Click the Server drop down to select options to change the settings for Server, User, Object Name, Object Path, Operation, Process and From . The default setting for all these options is All .
- The threshold alert options can be customized as follows:
Threshold Alert: | Check this box to switch threshold alerting on
Send alert when all changes made by same user: | Check this if you want an alert to be sent when all changes have been made by a single user
Send alert only if event occurs: | Change the number of times the event occurs, the time value and time-period here
The Alert Settings are shown:
Alert Settings
This allows you to set up responses to occur when an alert has been triggered and displays any existing responses which have been set up. You can also change the Alert Type .
- To create a new response to an alert, click the Add Action button
- The Alert Action dialog box is displayed:
Alert Action
Alert Actions
- Click the Select Alert Action drop down arrow to see a list of actions available:
The Alert Actions are as follows:
- Send Email Alert
- Show in LiveFeed
- Send Alert to App
- Execute Script
The configuration of each of these actions is explained below:
Send Email Alert
This option allows you to send an email once an alert has been triggered. The elements of the dialog box are as follows:
- Sender Email Account: The Sender’s email account will be displayed here if it has been selected.
- Click Add New Email Account to enter a new Sender Email Account. For further information on adding a new email account, please refer to Section 7.4 of this guide.
- Recipient’s Email: Add recipient emails by typing the email addresses into the box. If there are multiple email addresses. separate them with a ‘,’
- Send Actions for past xx days: This option allows you to see everything that this user has done over the last number of specified days. For example, if an alert is triggered because they have been copying files, then you may want to see what else they have been doing. Check this box and specify the number of days and an email will be sent with an attachment listing everything that the user has done over the specified number of days.
- Report Format: The attachment will contain a report and the format(s) can be specified by checking the relevant box. The formats are CSV, MHT and PDF.
- Email Content: Type the content of the email to be sent here
- Send Email to user: Check this box to send an email to the user. The content of the email can be typed into the text box. To include the username within the content, use the variable %USERNAME%.
NOTE : This option is only applicable to File Server alerts.
- Click Done to save the alert action.
Show in LiveFeed
Show in LiveFeed means that the alert will be sent to the LiveFeed dashboard which can be seen on the Lepide Detect Dashboards screen.
- Click Done to switch the LiveFeed alert on.
Send Alert to App
- The Send Alert to App option sends the alert to a mobile device.
- Click Add App Account to add a new mobile account. For further information on adding a new App Account, please refer to Section 7.4 of this guide.
Execute Script
The last action from the drop-down menu is Execute Script
This sets up the option to execute one of the predefined PowerShell scripts when an alert is triggered.
The elements of the dialog box are as follows:
- File Path: Browse to choose the file path of the PowerShell script by clicking
Choose either: Run with SYSTEM account or
Run with selected account.
- If you choose Run with selected account , you can use the drop-down to select the account or click Add Account to specify the account to be used.
- Choose Notify me when a script is executed to send an email on script execution.
- When this option is checked, the Configure button becomes available. Choose Configure to set up the sender’s account and recipient’s email address.
- Choose Parameterized input file contains to specify a variable to include in the script. When this option is checked, a drop-down menu becomes available to choose a variable:
List of Variables
- Click Done to return to the Alert Settings
- Now choose the Alert Type which can be Critical, Warning or Normal
- Click Next to continue
- The Confirmation dialog box is displayed with the alert details
- Click Done to finish
Edit Alert
Alert Updated Successfully
### 7.4 Setting Alerts
To set up alerts without using a threat model, follow the steps below:
- From the Alert Configuration screen, select + Add Alert
- The Add Alert dialog box is displayed:
Add Alert
- Add the Alert Name and optional Description
- Select the report(s) on which you want to create an alert
The Add Filters option is displayed:
Add Filters
- Click the Add Filter button to add a new filter
The Add Filters options are displayed:
Filter Options
- Select the filter options
- Click the Add Filter button again to add more filters if required
The Delivery Settings options are displayed:
Delivery Settings
- Click Add Action to add a delivery action
The Configure Report Delivery Action dialog box is displayed:
Configure Report Delivery Action
- Select the Alert Action
This can be one of the following options:
In this example, Send Email Alert has been selected:
Select Alert Action
- Specify the Sender Email Account
- Click Add New Email Account to add a different email account if required
- Select Send Action for past xx days if required
- Select the Report Format . This can be CSV or PDF
- Specify the Recipient’s Email . For multiple email addresses, separate them with a ‘,’
- Specify the Email Content to be included in the email when an alert is triggered
Configure Report Delivery Action Completed
The alert is displayed in the Add Alert dialog box:
- Select Process alert remotely if required.
- To do this you will need to specify an Agent from the Select Agent Server drop down list.
- If you need to add an Agent, select the Add Agent button and follow the steps in Section 7.5 of this guide.
- Specify the Alert Type . This can be Critical, Warning or Normal.
- Click Done when finished.
- The Alert will be displayed at the end of the list and will show as Enabled.
- Click on the Alert Name to display Alert Details at the bottom of the screen.
Alert Configuration with Alert Details
- To delete the alert, click the Delete icon
- To modify the alert, click the Edit icon
### 7.5 Adding an Agent
Before adding an Agent, the agent will need to have been installed. For information about this, please see the following: e Discovery User Guide
Add Agent
- IP Address: Add the IP Address
- Agent Path : Use \\Server name\Share name format
- User Name : Use domain name\User name format
- Password : Enter Active Directory password
### 7.6 Email Settings Tab
Click the Email Settings tab to see the Email Settings Options. Here you can set up the Email or App information where the alert will be sent
- To add a new Email or App Account , click Add
Add Email or Add App
- Select Add Email Account to add email account details
- Type the email account information and click Submit
Add Email Account
- The email account details will be listed in the Alert Configuration screen:
Email Account Details
- Select Add App Account to add app account details
Add App Account
- Enter the User ID and Password
- Enter the Mobile App ID which is generated by using the mobile device to scan the QR code displayed at the bottom of the dialog box.
- Click OK
## 8. Admin Console Options
- From the Home screen, click the icon to open the Admin Console window
The different options available within the Admin Console are described below:
### 8.1 Role Management
Please see the Role Management section in this guide for details about Role Management.
### 8.2 How to View Logs
Activity logs can be viewed from within the Admin Console.
From the Role Management Window, select Logs
Logs
From here you can:
- Add Search criteria and click Generate Logs to view logs based on the search text
Search Box
- Select Date and click Generate Logs to view activity for that date/time period
Select Date/Time
- Export the activity logs to CSV or PDF by clicking the Export button
Export Activity Logs
### 8.3 How to Change the Date and Time Format
The Date and Time format can be changed from within the Admin Console
- From the Admin Console, choose General Settings
General Settings
- Click Date Settings and choose the date setting required
- Click Update
- Click Refresh to Update Components
### 8.4 Backup & Restore
Backup and Restore options can be set within the Admin Console.
These options allow you to export and import the database which contains all the configuration options you have chosen in the Web Console including custom reports and folders. Examples of where you may want to use the backup and restore features include:
- the best practice approach of taking regular backups
- in the event of wanting to migrate the Web Console to a different server
The steps to set up Backup & Restore are as follows:
- From the Role Management Screen, choose Backup & Restore:
Backup and Restore
To Import the Database:
- Choose Import Database
- Click the Import Database button
- A list of files in the Download folder appears:
Select Database File to Import
- Select the database file to be imported
- Click Open
- A message box appears:
Confirmation to Import Database
- Click Import and the following is displayed:
Importing Database
- The import may take some time
To Export the Database:
- From the Admin Console Screen, select Export Database:
- Export Database Click the Export Database button
Export Database
- The screen will show Loading at the top
- The export may take some time.
- When it is finished you will see the exported file in the Exported Files section of the Admin Console
- When it is finished you will see an SQL file in your Downloads folder. This will start with ‘lepideReportViewer_Backup’ and will be an SQL file type. For example: lepideReportViewer_Backup_(19-00-02_21-12-2022)
- This file can then be selected when importing the database
### 8.5 Application URL
This allows you to change the URL for the Web Console.
- From the Admin Console, select Application URL
Application URL
- To change the URL, type it into the text box and click Update
### 8.6 Manage Domains
The Manage Domains option is used to add, delete or edit a domain.
- From the Admin Console, select Manage Domains
Manage Domains
- To add a domain, click the Add Domain button and the Add Domain dialog box will be displayed:
- Type the domain credentials and click Add
- To edit an added domain, click the Edit icon
- To delete an added domain, click the Delete icon
### 8.7 Subscription
Please refer to Using Lepide Reports for details about Subscriptions.
### 8.8 Configure Notifications
Configuration Notifications can be set up for O365 components, Current Permission Scan Settings and for Data Discovery and Classification. The steps for this are described as follows:
#### 8.8.1 How to Configure Notifications for O365 Components
- Configuration notifications for O365 components can be set up to notify about the following:
- Auditing is Stopped
- Credential is not working
- SQL Data insertion is failed
To enable and configure notifications:
- From the Role Management window, select Configure Notifications and the following window will be displayed:
Configure Notifications – Azure AD Tab Selected
- The Azure AD tab is selected by default. The steps explained below also apply to the other O365 components ie OneDrive, Exchange Online, SharePoint Online and MS Teams
- Notify When Auditing is stopped - to receive an email when auditing stops
- Notify When Credential is not working – to receive an email when incorrect credentials are used
- Notify When SQL Data Insertion is failed – to receive an email when SQL Data Insertion has failed
- Specify the regularity of the emails by choosing the number of hours (between 1 and 24) from the drop-down list in the Notification Every x Hour(s) option
- Select the Sender’s Email Account from the drop-down list. If the email does not appear in the list, click the Add New Email Account button to add the email account
- Add the Recipient Email Address(es) in the text box, separating multiple emails with a comma (,).
- Click Apply
#### 8.8.2 How to Configure Data Discovery and Classification Notification
Notifications relating to the scanning status of Data Discovery and Classification are configured in the Web Console. The configuration of Data Discovery and Classification itself is done in the Main Console and instructions on how to do this can be found in the following section: Pre-Requisites and Requirements - Lepide Identify . Once Data Discovery and Classification has been configured, notifications about the scan status can be enabled in the Web Console and are received by email to the specified email address(es).
- From the Admin Console window, select Configure Notifications and the following window will be displayed:
Configure Notifications
- Click the Data Discovery & Classification tab and the Data Discovery & Classification Notification window will be displayed:
Configure Notifications – Data Discovery & Classification
- Notify When Scan Starts option - to receive an email when the scan starts
- Notify On Scan Status – to receive regular email updates on the scan status
#### 8.8.3 How to Configure Notifications for Current Permission Scan Settings
- Whenever a CPA scan will start
- CPA Scan Status for the selected time interval
- From the Configure Notifications screen, select the Current Permission Scan Settings tab
- The following screen will be displayed:
Current Permission Scan Settings
### 8.9 Manage Components
Please see the individual component Quick Start Guides for details on managing components.
## More in Using the Platform
- Lepide AI User Guide
- e Discovery User Guide
- Using Lepide Reports
- Upgrading and Reinstalling the Lepide Data Security Platform
- How to Configure Threat Detection Workflows
- How to Report on Stale Data
- How to Secure Copilot using Lepide
- How to Compare Group Policies

---

PAGE: Why LDSP should not be Installed on the C Drive
FILE: kb-why-ldsp-should-not-be-installed-on-the-c-drive.html

# Why LDSP should not be Installed on the C Drive
### Overview
It is strongly recommended that the Lepide Data Security Platform (LDSP), like other third-party applications, is not to be installed on the C drive of a Windows server. The C drive typically hosts the operating system and core system files. Installing LDSP on a separate drive helps maintain system stability, ensures better disk space management, and reduces the risk of operational issues.
### Reason for Recommendation
#### 1. System Stability
The C drive contains critical Windows operating system files. If a third-party application such as LDSP encounters errors, requires frequent write operations, or generates large volumes of data, it may impact system performance or interfere with OS functionality. Installing LDSP on a non-system drive minimizes the risk of system instability or corruption.
#### 2. Disk Space Management
LDSP stores logs, audit data, reports, and temporary files, which can grow significantly over time. Installing the application on a separate drive allows administrators to:
- Manage operating system and application storage independently
- Prevent the C drive from running out of disk space
- Avoid performance degradation caused by insufficient system storage
#### Best Practice
For optimal performance and maintainability, LDSP should be installed on a dedicated non-system drive (for example, D:\ or E:). This approach aligns with standard Windows server deployment best practices and supports long-term stability of both the operating system and the application.
#### Applies To
- Lepide Data Security Platform (LDSP)
- Windows Server environments
## More in Troubleshooting Configuration
- Excessive File Copy / Read Events and Disk Space Growth on File Server
- Lepide Alert Emails Not Sending Due to Sender Email Misconfiguration
- Lepide Data Security Platform Freezing Frequently
- Unauthorized Changes Detected in Application Files
- Added Users Unable to Login to LDSP Web Console (Invalid Login Issue)
- Web Console not Accessible Outside Server
- Ports Required to be Open for LDSP
- Addition of a File server in the File Server Module
