# Lepide technical requirements
Prerequisites, ports, compatibility, installation, licensing and upgrade articles from the Lepide knowledgebase.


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
