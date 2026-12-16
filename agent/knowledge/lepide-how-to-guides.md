# Lepide how-to guides

Source: the Lepide website. Each section below is one page.

---

PAGE: How to Setup a Domain Controller on Windows Server
FILE: how-to-add-a-domain-controller-in-active-directory.html

# How to Setup a Domain Controller on Windows Server
## On this page
- Install Active Directory Domain services (ADDS)
- Promote the server to a domain controller
- Conclusion
Adding an additional domain controller can help to balance the load and increase fault tolerance. This article explains the steps you need to take to add a domain controller to your Windows Server
## Install Active Directory Domain services (ADDS)
- Log into your Active Directory Server with administrative credentials
- Open Server Manager , choose Add roles and features
- Read through the Before you begin screen, which is for informational purposes only. Click Next
- Select installation type: If it is a virtual machine deployment, choose Remote Desktop Services installation . Otherwise, choose Role-based or Feature-based installation .
- Select destination server: Select the destination server on which the role will be installed. Ensure that the IP address displayed is that of the selected server. Otherwise, close the Server Manager and retry.
- Select server roles: Select the roles you want to install on this server. The basic requirement to promote this server into a domain controller is Active Directory Domain Services.
- The features for this role are ready to be installed. The basic features required for this service are selected by default. Click Next
Note : It is recommended that you select the option to Restart the destination server automatically if required .
- Click the Install button. Once installation is complete, close the window.
## Promote the server to a domain controller
Note : The following actions can be performed only if the user belongs to the Domain Admins group.
Once the Active Directory Domain Services (ADDS) role is installed on this server, you will see a notification flag next to the Manage menu. Select Promote this server to a domain controller
This starts the ADDS configuration wizard.
- On the Deployment configuration step, select Add Domain controller to an existing domain . You need to specify the name of the domain in which the new DC will be added.
The Domain controller options step is displayed:
Options to make this Domain Controller a DNS server and a Global Catalog are selected by default. You can choose to make this DC a read-only DC if required. Select the site name for the DC and a unique password for the DSRM mode.
Note : DSRM mode helps gain access to an environment if all domain administrator accounts lose access or in case of DC failure.
As in this case, a DNS Server is being configured, you will be warned that a delegation for this DNS server cannot be created. This can be safely ignored.
Additional options : Choose where you want your DC to replicate from. Active Directory can replicate from any domain controller or a specific one.
- On the Paths step, confirm the location for ADDS database files, log files and SYSVOL.
- You can either use the default location, or select another folder as required
- Review your selections Click Next
- Windows will then perform prerequisites check. Once it is done, click Install
- Your system will be rebooted after replication has taken place. Verify the health of the new domain controller by running dcdiag /v from the command line.
## Conclusion
It is crucial for an administrator to have complete visibility over what is happening on their Active Directory to ensure that any suspicious activity relating to potential security threats is identified and responded to immediately.
The Lepide Active Directory auditing tool enables effective monitoring, auditing, and reporting on all Active Directory states and changes. It allows you to identify risk, monitor common attack paths, and detect attacks in real time, all from a single platform.
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
SharePoint
### How to See Who Accessed or Downloaded SharePoint Files
### How to Check Who Deleted a File on SharePoint
### How to Audit SharePoint Permissions and Access Changes

---

PAGE: How to Audit Group Policy Changes Using Event Logs
FILE: how-to-audit-changes-made-to-group-policy-objects.html

# How to Audit Group Policy Changes Using Event Logs
## On this page
- Quick Summary
- Step 1 – Configure Directory Service Changes and File System Auditing
- Step 2 – Configure Group Policy Container Object Auditing
- Step 3 – Configure SYSVOL Folder Auditing
- Step 4 – View GPO Changes in Event Viewer
- How Lepide Change Reporter (Free Tool) Helps
GPO auditing is the process of tracking and recording changes made to Group Policy Objects in Active Directory to help maintain security, compliance, and accountability.
In Microsoft Windows, Group Policy provides centralized management and configuration of operating systems, applications, and user settings in an Active Directory environment.
Group Policy settings are stored in Group Policy Objects (GPOs), which can be linked to sites, domains, and Organizational Units (OUs).
## Quick Summary
To audit Group Policy changes using native Windows tools, follow these four steps:
- Enable Audit Directory Service Changes and Audit File System on domain controllers.
- Configure auditing for Group Policy Container (GPC) objects using ADSI Edit.
- Configure file system auditing for the SYSVOL Policies folder, where Group Policy Templates (GPTs) are stored.
- Review the relevant Directory Service Changes and File System events in the Security event log.
### Prerequisites
Before you begin, ensure you have the following:
- Permissions: Appropriate administrative or delegated permissions to configure audit policies and auditing entries (SACLs).
- Required Tools: Group Policy Management Console (GPMC), ADSI Edit, File Explorer, and Event Viewer.
- Access: Access to the domain controllers on which the auditing configuration will be applied.
In large organizations, multiple administrators may manage the network through the Group Policy Management Console (GPMC). Auditing Group Policy changes helps administrators determine who made a change, when it occurred, and which GPO was affected.
A Group Policy Object consists of two primary components:
- Group Policy Container (GPC): Stored in Active Directory and contains GPO-related attributes and metadata.
- Group Policy Template (GPT): Stored in SYSVOL and contains the files associated with the GPO’s policy settings.
For more complete native auditing of GPO changes, auditing should therefore be configured for both the relevant Active Directory objects and the corresponding Group Policy files in SYSVOL.
## Step 1 – Configure Directory Service Changes and File System Auditing
First, configure the advanced audit policies required to generate events for changes to the Active Directory and SYSVOL components of GPOs.
### Enable Audit Directory Service Changes
Perform the following steps:
- Go to Start → Administrative Tools .
- Launch Group Policy Management Console .
- Navigate to Forest → Domains → [Your Domain] → Domain Controllers .
- Right-click the GPO used to configure auditing for your domain controllers, such as Default Domain Controllers Policy , and select Edit .
- In the Group Policy Management Editor, navigate to: Computer Configuration → Policies → Windows Settings → Security Settings → Advanced Audit Policy Configuration → Audit Policies → DS Access
- Double-click Audit Directory Service Changes .
- Select Configure the following audit events and enable Success .
- Click Apply , and then click OK .
Audit Directory Service Changes records changes to appropriately configured Active Directory objects, including modifications, creation, deletion, movement, and undeletion.
You do not need to enable Directory Service Replication or Detailed Directory Service Replication simply to audit normal GPO modifications.
### Enable Audit File System
Next, navigate to: Computer Configuration → Policies → Windows Settings → Security Settings → Advanced Audit Policy Configuration → Audit Policies → Object Access
- Double-click Audit File System .
- Select Configure the following audit events .
- Enable Success .
- Enable Failure only if your auditing or compliance requirements include unsuccessful file access attempts.
Audit File System works together with auditing entries configured on the SYSVOL files and folders. Only access that matches the configured SACL can generate the corresponding file system audit events.
Common mistake to avoid: Ensure that the audit policy applies to the domain controllers. Applying the settings to a GPO that does not affect the Domain Controllers OU can result in the required audit events not being generated.
## Step 2 – Configure Group Policy Container Object Auditing
After enabling Directory Service Changes auditing, configure an auditing entry for the Active Directory container that stores GPO objects.
- Launch ADSIEdit.msc .
- In the left pane, right-click ADSI Edit and select Connect to .
- Connect to the Default naming context . Figure: Connection Settings
Figure: Connection Settings
- Click OK .
- Expand the Default Naming Context and navigate to: DC=<domain> , DC=<com> → CN=System → CN=Policies The exact distinguished name depends on your Active Directory domain.
- Right-click CN=Policies and select Properties .
- Open the Security tab and click Advanced .
- Navigate to the Auditing tab. Figure: Navigate to auditing tab
Figure: Navigate to auditing tab
- Click Add to create an auditing entry.
- Select the security principal whose changes should be audited. Note: If you need to audit changes regardless of which account performs them, you can select Everyone . However, consider the resulting event volume and use an appropriately scoped principal where your requirements allow it.
- Configure the auditing entry as Success for the operations you need to monitor.
Note: Do not use Full Control on the assumption that it enables both successful and failed auditing. The permissions determine which operations are audited , while the auditing entry’s Type determines whether Success, Failure, or both types of access attempts are audited.
Note: Ensure that the scope includes the required descendant objects. A setting that applies only to the Policies container itself will not provide the intended auditing of descendant GPO objects.
- Click OK , and then click Apply to save the auditing configuration.
The audit policy and SACL work together: enabling Audit Directory Service Changes alone does not guarantee that every AD object modification generates an event. The affected object must also have an appropriate auditing entry.
## Step 3 – Configure SYSVOL Folder Auditing
The Group Policy Template portion of each GPO is stored in SYSVOL. Individual GPOs are represented by folders identified by their GUIDs beneath the domain’s Policies directory.
Rather than auditing the entire SYSVOL tree unnecessarily, configure auditing for the relevant Policies directory.
- On the domain controller, open File Explorer.
- Navigate to the domain’s SYSVOL Policies directory.
- Right-click the Policies folder and select Properties .
- Navigate to the Auditing tab.
- Click Add .
- Select the security principal whose activity should be audited.
- Select Success , and configure Failure auditing only if unsuccessful access attempts also need to be monitored.
- Creating files or folders
- Writing or modifying data
- Deleting files or folders
- Changing permissions
- Configure the auditing entry so that it applies to the required child folders and files beneath the Policies directory, including individual GPO folders.
- Click OK to save the configuration.
Be selective when configuring SYSVOL auditing. Auditing unnecessarily broad file access can generate a large number of Security events.
## Step 4 – View GPO Changes in Event Viewer
After the required audit policies and SACLs are applied, qualifying GPO-related activity can generate events in the Windows Security log.
Because a GPO consists of both an Active Directory component and a SYSVOL component, these changes are recorded through different auditing mechanisms.
### Review Active Directory/GPC Changes
To review changes to Group Policy Container objects:
- Open Event Viewer .
- Navigate to: Windows Logs → Security
- Look for relevant Directory Service Changes events: Event ID Description 5136 A directory service object was modified 5137 A directory service object was created 5138 A directory service object was undeleted 5139 A directory service object was moved 5141 A directory service object was deleted
Event ID | Description
5136 | A directory service object was modified
5137 | A directory service object was created
5138 | A directory service object was undeleted
5139 | A directory service object was moved
5141 | A directory service object was deleted
These event IDs are not exclusive to Group Policy. They can be generated for other audited Active Directory objects as well. When reviewing an event, inspect the Object DN , object GUID, attributes, account information, and other available fields to determine whether the affected object belongs to a GPO under the CN=Policies,CN=System,… hierarchy.
For example, Event ID 5136 indicates that an Active Directory object was modified. Depending on the change, related 5136 events can contain information about the previous and new attribute values. The following image for the event ID 5136 shows the GPO modification event with all the necessary information.
When the event identifies a GPO using its GUID, correlate that GUID with the GPO’s display name using Group Policy Management, PowerShell, or the corresponding Active Directory object. Review SYSVOL/GPT Changes Changes to the Group Policy Template stored in SYSVOL are audited through File System/Object Access auditing, rather than the Directory Service Changes events listed above. Review the Security log for relevant file system audit events, such as Event ID 4663, which can show that an audited operation was performed against a file or folder when the corresponding SACL is configured. Examine information such as: Account performing the operation Object/file path Access type Process information Timestamp The affected SYSVOL path can contain the GPO GUID, which can then be correlated with the corresponding GPO name. For a more complete investigation, administrators may therefore need to correlate Active Directory/GPC events with SYSVOL/GPT file system events. Common Issues and Troubleshooting If the expected audit events are not appearing in Event Viewer, check the following: Audit policy not applied: Run gpresult /h report.html to confirm that the appropriate GPO applies to the domain controller. You can also use auditpol /get /category:* to verify the effective advanced audit configuration. SACL not configured correctly: Audit events are generated only when the affected object’s auditing entries match the operation being performed. Incorrect inheritance: Verify that the auditing entries configured on CN=Policies and the SYSVOL Policies directory apply to the required descendant objects, files, and folders. Wrong OU targeting: Ensure the audit policy applies to the Domain Controllers OU. Checking the wrong domain controller: Check the Security log on the domain controller that processed the change. Replication issues: If expected information is missing across domain controllers, verify Active Directory and SYSVOL/DFSR replication health rather than relying on a fixed waiting period. Event log retention: Ensure that the Security log is appropriately sized and configured so that required audit events are not overwritten before they can be reviewed or collected.
When the event identifies a GPO using its GUID, correlate that GUID with the GPO’s display name using Group Policy Management, PowerShell, or the corresponding Active Directory object.
### Review SYSVOL/GPT Changes
Changes to the Group Policy Template stored in SYSVOL are audited through File System/Object Access auditing, rather than the Directory Service Changes events listed above.
Review the Security log for relevant file system audit events, such as Event ID 4663, which can show that an audited operation was performed against a file or folder when the corresponding SACL is configured.
Examine information such as:
- Account performing the operation
- Object/file path
- Access type
- Process information
- Timestamp
The affected SYSVOL path can contain the GPO GUID, which can then be correlated with the corresponding GPO name.
For a more complete investigation, administrators may therefore need to correlate Active Directory/GPC events with SYSVOL/GPT file system events.
### Common Issues and Troubleshooting
If the expected audit events are not appearing in Event Viewer, check the following:
- Audit policy not applied: Run gpresult /h report.html to confirm that the appropriate GPO applies to the domain controller. You can also use auditpol /get /category:* to verify the effective advanced audit configuration.
- SACL not configured correctly: Audit events are generated only when the affected object’s auditing entries match the operation being performed.
- Incorrect inheritance: Verify that the auditing entries configured on CN=Policies and the SYSVOL Policies directory apply to the required descendant objects, files, and folders.
- Wrong OU targeting: Ensure the audit policy applies to the Domain Controllers OU.
- Checking the wrong domain controller: Check the Security log on the domain controller that processed the change.
- Replication issues: If expected information is missing across domain controllers, verify Active Directory and SYSVOL/DFSR replication health rather than relying on a fixed waiting period.
- Event log retention: Ensure that the Security log is appropriately sized and configured so that required audit events are not overwritten before they can be reviewed or collected.
## How Lepide Change Reporter (Free Tool) Helps
Native Windows auditing can provide detailed information about GPO-related activity, but administrators may need to configure multiple audit policies and SACLs and then correlate events from Active Directory and SYSVOL to understand what changed.
Lepide Change Reporter simplifies this process by providing consolidated reporting on Active Directory and Group Policy changes. It can help administrators identify which Group Policy was changed, when and where the change occurred, and which account performed it.
It can also present before and after values for supported changes in a more accessible format, reducing the manual effort required to investigate and correlate native Windows Security events.
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
Group Policy
### How to Disable Control Panel using Group Policy
### How to Use Group Policy to Map Network Drives on Windows
### How to Track Who Deleted a GPO in Active Directory

---

PAGE: How to Audit Organizational Units (OUs) Changes in Active Directory
FILE: how-to-audit-organizational-units-changes-in-active-directory.html

# How to Audit Organizational Units (OUs) Changes in Active Directory
## On this page
- Steps to Audit OU Changes using Native Auditing
- Using Lepide Active Directory Auditor to audit OU changes
One unwanted change to Active Directory’s Organizational Units can affect the way your organization is able to function. For instance, if someone unintentionally deletes an Organizational Unit containing users, these users will no longer be able to logon to the system. In this article, we’ll show you how to audit changes made to Organizational Units both natively and using Lepide Active Directory Auditor.
## Steps to Audit OU Changes using Native Auditing
### Step 1: Enable Auditing of Organizational Unit Changes
Do the following to enable the auditing of Organizational Unit changes
- Open Group Policy Management Console.
- In the left navigation pane, go to the domain, and select a customized Group Policy Object in “Domain Controllers” node. Note- We recommend you to make such changes only in the customized GPOs and not in the default policies
- You can also create a new policy by right-clicking and selecting “Create a GPO in this domain, and Link it here…” option in the context menu.
- Right-click the already existing or new GPO, and select “Edit” option from the context menu. It opens Group Policy Management Editor.
- In the left navigation pane, expand the nodes to navigate through “Computer Configuration” ➔ “Policies” ➔ “Windows Settings” ➔ “Security Settings” ➔ “Advanced audit policy configuration” ➔ “Audit Policies”.
- Click “DS Access” node to list all of its policies in the right panel. Figure 1: Enable auditing of changes in Organizational Units
Figure 1: Enable auditing of changes in Organizational Units
- Double-click “Audit Directory Service access” policy to access its properties.
- Configure it for both “Success” and “Failure” audit events.
- Similarly, enable “Audit Directory Service Changes” by configuring it for both “Success” and “Failure” audit events.
- Close “Group Policy Management Editor” window. It takes you back to “Group Policy Management Console”.
- Select the GPO under “Domain Controllers” group, which you have just modified in previous steps.
- In “Security Filtering” section of the right pane, click “Add” to apply this GPO to all Active Directory objects. It shows “Select User, Computer, or Group” window.
- Type “Everyone” to apply this GPO to all objects.
- Click “Check Names” to validate the entry and click “OK” to add it.
- It takes you back to “Group Policy Management Console”. Now close this window.
- After applying the GPO to all objects, you have to update the Group Policies in the entire forest. To do it, execute the following command either in “Run” dialog box or at Command Prompt. Please start any of these utilities with administrative privileges. gpudpate /force
### Step 2: Enable Auditing in ADSI Edit
After enabling the auditing of Active Directory for auditing, let’s select what we want to audit:
- Go to Start Menu or “Control Panel” and access “Administrative Tools”.
- Open “ADSI Edit” window.
- Right-click “ADSI Edit” node in the left navigation pane and click “Connect To” option.
- In “Connection Settings” window, select “Default naming context” In “Select a well known Naming Context” drop-down menu.
- Click “OK” to connect to “Default Naming Context”. It takes you back to “ADSI Edit” window.
- Double-click the root node “Default Naming Context” to expand and access its sub-nodes.
- Right-click the top node titled “DC=www,DC=domain,DC=com” and click “Properties”.
- In “Properties”, switch to “Security” tab and click “Advanced” button to access “Advanced Security Settings for www”.
- Switch to “Auditing” tab. Figure 2: Advanced Security Settings in ADSI Edit
Figure 2: Advanced Security Settings in ADSI Edit
- Click “Add” to add a new auditing entry. It shows “Auditing entry for www” on the screen.
- Click “Select a Principal” link. It shows “Select User, Computer, Service Account or Group” window.
- Type “Everyone” in the text box to audit the changes made by all Active Directory objects in the Organizational Units. You can enter the name of user or group to audit changes made by them only.
- Click “Check Names” to verify the entry and Click “OK” to add it.
- Click “OK”. It takes you back to “Auditing Entry for www” window, which now shows “Everyone”.
- Enter “All” “Type” box to audit both successful and failed events.
- Select “This object and all descendent objects” in the “Applies to” field. It enables the auditing on the descendant objects of Organizational Units also.
- Select “Full Control” in the “Permissions” to audit everything. Figure 3: Creating audit entry
Figure 3: Creating audit entry
- Click “Apply” and “OK”.
- Close the console
### Step 3: Viewing events
After configuring auditing, open Event Viewer. Search security log for following event IDs.
- Event ID 5136: A directory service object (Organizational Unit) was modified.
- Event ID 5137: A directory service object (Organizational Unit) was created.
- Event ID 5139: A directory service object (Organizational Unit) was moved.
- Event ID 5141: A directory service object (Organizational Unit) was deleted.
In these events’ types, you can see who created, modified, deleted, or changed permissions of a GPO. The following screenshot shows an OU creation event (5137). You can get information like Username, Event time, new OU’s name in this window.
Figure 4: OU creation event
You can scroll down in the event to view the name of the created organizational unit.
Figure 5: Displaying the name of created OU
The following screenshot displays the log of multiple events like 5141 for deleted organizational unit and 5136 for modified organizational units.
Figure 6: Native log of all changes made to Organizational Unit
## Using Lepide Active Directory Auditor to audit OU changes
In large organizations, native auditing can generate a lot of noise, and it can be difficult to find the required events from the multiple Gigabytes of event logs. Interpreting information from event logs is also very difficult. Lepide Active Directory Auditor (part of Lepide Data Security Platform) audits all Active Directory changes to help you get the answers to the four key IT auditing questions – who, what, when and where.
With these predefined reports, you can do a detailed investigation by creating a long audit trail of events. The following screenshot shows all changes made to your Organizational Units. You can add real-time alerts to be received via email and through the Lepide Mobile App:
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
PowerShell
### How to Monitor New File Creation in Folders with PowerShell
### List Scheduled Tasks on Windows Machines with PowerShell
SQL
### How to Get User Permissions in SQL Server

---

PAGE: How to Audit SharePoint Permissions and Access Changes
FILE: how-to-audit-permission-changes-in-sharepoint.html

# How to Audit SharePoint Permissions and Access Changes
## On this page
- Audit Permissions and Access Changes in SharePoint Server
- Audit Permissions and Access Changes in SharePoint Online
- Issues with Native Auditing for SharePoint
- How Lepide Helps
Are you storing your essential data on SharePoint? If yes, then you will need to proactively audit any permission changes in SharePoint. In many cases, employees are given excessive privileges and inadvertently leak, delete or distribute confidential files that they should never have had access to in the first place. To ensure the security of your SharePoint data, it is essential to detect permission changes the moment they occur. In this article, the steps to audit SharePoint permission changes for both SharePoint Server and SharePoint Online are explained; first by using the native method and then an alternative, more straightforward method, using Lepide Auditor for SharePoint.
## Audit Permissions and Access Changes in SharePoint Server
### Step 1- Enable Auditing
The following are the steps for enabling native auditing:
- Open SharePoint Central Administration , Go to Settings , Site Settings
- Navigate to Site Collection Administration , Site collection , audit settings
- Next, select Editing users and permissions , and click OK Figure 1: Enabling permission change auditing
Figure 1: Enabling permission change auditing
Figure 2: Activating reporting
NOTE: To find out whether reporting has been enabled or not, go to “ Site Collection Administration ” and check whether the “ Audit log reports ” is visible or not.
### Step 2- View the Permission Changes Report
Perform the following steps:
- Go to Settings , Site settings , Site Collection Administration , Audit Log Reports
- The View Auditing Reports page appears. In this case, since we want to see permission changes report, you will have to click Security Settings
- Click “ Browse ” button to the folder where you want to save the report and click “ OK ”
- The Operation Completed Successfully page appears, click the click here to view the report link to save the report on the disk. Figure 4: Report saved on local disk
Figure 4: Report saved on local disk
- The following screenshot shows the native permission change report opened in Microsoft Excel. Figure 5: Permission change report
Figure 5: Permission change report
## Audit Permissions and Access Changes in SharePoint Online
The following are the options available to enable native auditing in SharePoint Online:
### 1. Using Microsoft Purview Audit Logs
Permission changes in SharePoint Online are recorded within the Microsoft 365 audit log.
- Open the Microsoft 365 Compliance Portal through Microsoft Purview
- Navigate to Solutions , Audi t
- Added member to SharePoint group
- ­Removed user from SharePoint group
- ­Changed site permissions
- ­Sharing invitation created
- ­Anonymous link created
- Site collection administrator changes
### 2. Using PowerShell
- Administrators can retrieve audit records using Exchange Online PowerShell using the following cmdlet: Search-UnifiedAuditLog
- This allows the filtering of permission-related activities over specific date ranges.
### 3. Review Site Permissions Directly
- Open the SharePoint site
- Go to Site Permissions
- ­SharePoint groups
- ­Direct user permissions
- External sharing permissions
- ­Site collection administrators
This shows the current state but not historical changes.
## Issues with Native Auditing for SharePoint
The following are drawbacks of the native auditing:
- Keeping track of the configuration and content can be complicated.
- Lacks the facility to store data from multiple SharePoint Servers in one centralized and secure database.
- Predefined reports lack flexibility as it is difficult to search for changes based on object path, users and resource. Filtering and sorting the reports is also not easy.
## How Lepide Helps
Managing SharePoint permissions and monitoring access changes can become challenging as environments grow in size and complexity. While native auditing provides basic visibility, investigating permission changes across multiple site collections and generating meaningful reports can be time-consuming.
Lepide Auditor for SharePoint simplifies the process of auditing SharePoint permissions and access changes by providing real-time visibility into who changed permissions, what action was performed, when the change occurred, and where the activity originated. From a single console, administrators can audit both SharePoint Online and SharePoint Server, with all audit data stored in a centralized, secure repository for long-term analysis, compliance reporting, and security investigations.
The solution includes a comprehensive library of predefined reports that help administrators track permission changes, monitor user activity, investigate suspicious behavior, and demonstrate compliance. One such report, SharePoint Online Site Collection Permission Changes , is shown below.
The report provides a detailed audit trail of permission-related activities across SharePoint site collections. It shows the affected site collection, the user who performed the action, the date and time of the change, the permission operation (such as Permission Level Granted ), and the source IP address. These insights enable administrators to quickly investigate unauthorized permission changes, verify administrative actions, and simplify compliance reporting.
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
SharePoint
### How to Get a SharePoint Site Permissions Report
### How to Identify Overshared SharePoint Folders
### How to Identify Overshared SharePoint Sites

---

PAGE: How to Audit User Account Changes in Active Directory
FILE: how-to-audit-user-account-changes-in-active-directory.html

# How to Audit User Account Changes in Active Directory
## On this page
- Key Takeaways
- Audit Active Directory User Account Changes using Event Logs
- How Lepide Active Directory Auditor Tracks User Account Changes
- Native Auditing vs. Third-Party Tools
Active Directory user account auditing is the process of tracking and recording changes to user accounts within AD, including creations, deletions, modifications, lockouts, and password resets. This practice is crucial for ensuring the security, integrity, and accountability of an organization’s IT environment.
## Key Takeaways
- Enable the “Audit User Account Management” policy via Group Policy on your Domain Controller
- Configure auditing through Advanced Audit Policy Configuration to minimize log noise
- Monitor key Event IDs: 4720 (created), 4722 (enabled), 4725 (disabled), 4726 (deleted), 4738 (changed), 4740 (locked out), 4781 (renamed)
- Use Event Viewer to filter and search Security logs for user account changes
- Consider third-party tools for centralized reporting and real-time alerts
### Prerequisites
Before you begin auditing user account changes, ensure you have:
- Access to a Domain Controller
- Administrative privileges in Active Directory
- Event Viewer access on the Domain Controller
Here are the key reasons why auditing AD user account changes is important:
User account changes, such as password resets, account lockouts, or privilege modifications, can be indicators of unauthorized access attempts or insider threats. Auditing these changes allows for the early detection of suspicious activities and potential security breaches, enabling organizations to take immediate action to mitigate risks and protect sensitive information.
In addition, many regulatory frameworks, including the Health Insurance Portability and Accountability Act (HIPAA) and the Sarbanes-Oxley Act (SOX), require organizations to maintain comprehensive audit trails of user account changes. Auditing user account changes helps demonstrate compliance with these regulations, ensuring that the organization’s IT environment is being monitored and controlled effectively.
In the event of a security incident or a compliance violation, auditing user account changes provides valuable forensic evidence. The audit logs can be used to reconstruct events, track the actions of specific users, and determine the root cause of the incident. This information is essential for conducting thorough investigations and implementing remedial measures.
Auditing user account changes also supports effective change management practices. It helps administrators track and verify modifications made to user accounts, ensuring that changes are authorized, properly documented, and comply with the organization’s policies and procedures. This facilitates better control over user access and reduces the risk of unauthorized changes or misconfigurations.
In this article, you will learn how to audit user account changes in Active Directory both natively and using Lepide Active Directory Auditor.
## Audit Active Directory User Account Changes using Event Logs
### Step 1: Enable “User Account Management” Audit Policy
Perform the following steps to enable “User Account Management” audit policy:
- Go to “Administrative Tools” and open “Group Policy Management” console on the primary “Domain Controller”.
- In “Group Policy Management”, create a new GPO or edit an existing GPO. It is recommended to create a new GPO, link it to the domain and edit.
- To create a new GPO, right-click the domain name in the left panel, and click “Create a GPO in this domain, and Link it here”. It shows the “New GPO” window on the screen. Provide a name (User Account Management in our case) and click “OK”.
- The new GPO appears in the left pane. Right-click it and click “Edit” in the context menu. “Group Policy Management Editor” appears on the screen.
- In this window, you have to set “Audit User Account Management” policy. To do that, navigate to “Computer Configuration” ➔ “Windows Settings” ➔ “Security Settings” ➔ “Advanced Audit Policy Configuration” ➔ “Audit Policies”.
- Select “Account Management” policy to list all of its sub-policies. Double-click “Audit User Account Management”’ policy to open its “Properties” window Note: Instead of configuring “Local Policy, it is recommended to configure above policy in “Advanced Audit Policy Configuration”. This is because you have to enable all account management policies in “Local Policy” that will generate huge amount of event logs. To minimize the noise, “Advanced Audit Policy Configuration” should be preferred. Figure 1: The “Audit User Account Management” policy
Figure 1: The “Audit User Account Management” policy
- In policy properties, click to select “Define these policy settings” checkbox. Then, select the “Success” and the “Failure” attempts check boxes. You can choose any one or both the options as per your need. In our case, we have selected both of the options as we want to audit both the successful and the failed attempts. Figure 2: Properties of “Audit User Account Management” policy
Figure 2: Properties of “Audit User Account Management” policy
- Click “Apply”, and “OK” to close the properties window.
- It is recommended to update the Group Policy instantly so that new changes can be applied on the entire domain. Run the following command in the “Command Prompt”: Gpupdate /force In the following image, you can see the “Gpupdate” command run. Figure 3: Updating the Group Policy
Figure 3: Updating the Group Policy
### Step 2: Search Relevant Event IDs to Track User Account Changes
To track user account changes in Active Directory, open “Windows Event Viewer”, and go to “Windows Logs” ➔ “Security”. Use the “Filter Current Log” option in the right pane to find the relevant events.
The following are some of the events related to user account management:
Event ID | Description
Event ID 4720 | shows a user account was created.
Event ID 4722 | shows a user account was enabled.
Event ID 4740 | shows a user account was locked out.
Event ID 4725 | shows a user account was disabled.
Event ID 4726 | shows a user account was deleted.
Event ID 4738 | shows a user account was changed.
Event ID 4781 | shows the name of an account was changed.
In our lab environment, we have enabled a disabled user account. The following image shows the event’s properties window’s screenshot (event Id 4722). The user’s name who enabled the account is shown under “Subject ➔ Account Name” field, and the account-enable time is displayed under “Logged” field.
Figure 4: A user who enabled the account (Subject)
To see the user’s name whose account was enabled, you will have to scroll down the event’s property window’s side bar. In the following image, you can see the user’s name under “Target Account ➔ Account Name” field.
Figure 5: The user’s name whose account was enabled (Target)
### Quick Reference: Native Auditing Steps
- Open Group Policy Management Console on the Domain Controller
- Create and link a new GPO to the domain
- Navigate to Advanced Audit Policy Configuration → Account Management
- Enable “Audit User Account Management” for Success and Failure events
- Run Gpupdate /force to apply changes immediately
- Open Event Viewer and navigate to Windows Logs → Security
- Filter logs by relevant Event IDs (4720, 4722, 4725, 4726, 4738, 4740, 4781)
## How Lepide Active Directory Auditor Tracks User Account Changes
Often cited as being both quicker and easier than native auditing methods, Lepide Active Directory Auditor enables you to track user account changes in your Active Directory in a much better way.
Lepide presents critical information about user account changes in Active Directory, including when a user account was created, deleted, locked out, disabled, deleted, changed, or when the name of an account was changed. All of this information is presented in easy-to-read, filterable, searchable and sortable reports.
The following example shows the “User Status Modifications” report. All audit information about a when the status of a user account has changed is shown in a single line record:
Figure 6: “User Enabled and Disabled” report
In the above image, you can see that the status of one particular user has changed multiple times. We can see all the important audit information, including the user name, who made the change, when it happened, the current status, and more.
The below image shows user created, deleted and more changes report
Figure 7: “User Created and Deleted” report
## Native Auditing vs. Third-Party Tools
### Native auditing limitations
- Logs are decentralized across multiple Domain Controllers
- Searching and correlating events is time-consuming
- No real-time alerts for critical changes
- Limited reporting and visualization options
- Requires manual log management and archival
### Third-party tool benefits
- Centralized audit data from all Domain Controllers
- Pre-built reports with filtering and sorting capabilities
- Real-time alerts for suspicious activities
- Simplified compliance reporting
- Long-term log retention and searchability
### Conclusion
In this article, we’ve shown you how to detect user account changes in Active Directory through native auditing. You’ve also had the pleasure of seeing a glimpse of what our award-winning Lepide Active Directory Auditor can do to simplify Active Directory auditing .
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
PowerShell
### List Scheduled Tasks on Windows Machines with PowerShell
SQL
### How to Get User Permissions in SQL Server
### How to Track Login Password Changes in SQL Server

---

PAGE: How to Audit User Activities Across Microsoft 365
FILE: how-to-audit-user-activities-across-microsoft-365.html

# How to Audit User Activities Across Microsoft 365
## On this page
- Prerequisites
- Native Methods (Microsoft Purview and PowerShell)
- How Lepide Simplifies Microsoft 365 User Activity Auditing
- Frequently Asked Questions
Microsoft 365 records a wide range of user and administrator activities across services, including Exchange Online, SharePoint Online, OneDrive for Business, Microsoft Teams, and Microsoft Entra ID. Depending on the workload and event type, activities such as file access, email operations, permission changes, administrative actions, and sign-ins are recorded in Microsoft Purview Audit.
Microsoft Purview provides centralized auditing, compliance, and governance capabilities that enable administrators to investigate security incidents, support compliance requirements, and understand user interactions with organizational data.
This article explains how to audit user activity in Microsoft 365. In it, we cover the required prerequisites, how to search audit logs using Microsoft Purview and PowerShell, and how to review and export the results.
## Prerequisites
Before auditing user activity across Microsoft 365, confirm the correct setup and permissions to avoid noncompliant results:
- Microsoft 365 License: Microsoft Purview Audit (Standard) is included with most Microsoft 365 and Office 365 enterprise and business subscriptions. Advanced auditing capabilities, including longer retention periods and additional high-value audit events, require Microsoft Purview Audit (Premium), which is included with Microsoft 365 E5 or available as an add-on for eligible licenses.
- Required Admin Roles/Permissions: Users must be assigned an appropriate Microsoft Purview role, such as Audit Reader (View-Only Audit Logs) or Audit Manager (Audit Logs). Compliance Administrator and Global Administrator roles also have the required permissions by default.
- Unified Audit Status: Unified auditing is enabled by default for new Microsoft 365 organizations. Administrators can verify the status by running Get-AdminAuditLogConfig and checking the UnifiedAuditLogIngestionEnabled property.
## Native Methods (Microsoft Purview and PowerShell)
### Method 1: Using Microsoft Purview
Please follow below steps:
- Open Microsoft Purview Audit: Sign in to the Microsoft Purview portal using an account with the appropriate permissions. From the left-hand navigation pane, select Solutions > Audit to open the audit search page.
- Date Range: Select the time period to search. Available history depends on your Microsoft 365 license and audit retention settings.
- Users: Specify one or more users, or leave the field blank to search across all users.
- Activities: Filter by specific actions such as file access, mailbox operations, permission changes, or sign-ins.
- Workloads: Optionally filter by services such as Exchange Online, SharePoint Online, OneDrive for Business, Microsoft Teams, or Microsoft Entra ID.
- User
- Operation
- Creation Date
- Workload
- Client IP Address (when available)
- Export the Results: Select Export to download the audit results as a CSV file for reporting, investigation, or long-term analysis.
### Method 2: Using PowerShell
For administrators who need to automate audit searches, schedule recurring exports, or retrieve audit data through scripts, the Search-UnifiedAuditLog cmdlet provides a flexible alternative to the Microsoft Purview Report.
A basic search for audit events “within a data range”:
Search-UnifiedAuditLog -StartDate 07/01/2026 -EndDate 07/08/2026 -ResultSize 5000
To search for SharePoint audit events generated by a specific user:
Search-UnifiedAuditLog -StartDate 07/01/2026 -EndDate 07/08/2026 -UserIds user@domain.com -RecordType SharePoint
### Auditing User Activity By Microsoft 365 Workload
Different workloads log different types of events. Here’s a quick reference for what’s typically tracked in each:
Workload | Common Activities You Can Audit
Exchange Online | Mailbox access events, sent/received emails, delegate access, mailbox permission changes
SharePoint Online | File/Folder views, downloads, uploads, sharing links created, permission changes, site access
OneDrive for Business | File uploads/downloads, sharing and access changes, file deletions, sync events
Microsoft Teams | Messages sent/edited/deleted, meetings created, channel/team membership changes, file access within Teams
Microsoft Entra ID | Sign-ins, password changes, MFA changes, role and group membership changes
### Native Auditing Limitations
- Log Retention Depends on Licensing: Audit log retention depends on your Microsoft 365 licensing and configured audit retention policies. Audit (Standard) and Audit (Premium) provide different default retention periods and event coverage.
- Searching Datasets Can Be Difficult: Broad searches across long date ranges or large user populations can be slow, and the UI isn’t well suited for reviewing very large volumes of results
- Limited Reporting: Microsoft Purview Audit is primarily designed for investigation and compliance searches rather than executive reporting or long-term operational dashboards.
- No Centralized Dashboards: The audit experience offers limited visibility into audit activity and lacks comprehensive dashboards for long-term trend analysis or recurring compliance reporting.
## How Lepide Simplifies Microsoft 365 User Activity Auditing
While Microsoft Purview provides native audit logging capabilities, investigating user activity across multiple Microsoft 365 services can become challenging as environments grow. Security and IT teams often need to correlate events across Exchange Online, SharePoint Online, OneDrive, Microsoft Teams, and Microsoft Entra ID to understand who performed an action, what changed, when it occurred, and where it happened.
Lepide Auditor for Microsoft 365 simplifies user activity auditing by centralizing audit data from supported Microsoft 365 workloads into a single console. This enables administrators to monitor user behavior, detect suspicious activities, investigate security incidents, and generate compliance-ready reports without manually searching through multiple audit logs.
Key Capabilities Include :
- Centralized User Activity Monitoring: Monitor user activities across supported Microsoft 365 workloads from a unified dashboard, including user logins, file and folder access, mailbox activity, Teams activities, permission changes, and other critical user actions.
- Real-Time Alerts: Receive instant notifications when high-risk user activities occur, such as mass file deletions, suspicious sign-ins, privilege escalations, non-owner mailbox access, or unusual file-sharing behavior, enabling faster incident response.
- Advanced Search and Filtering: Quickly search and filter audit records to identify who performed an action, what changed, when it occurred, and where it happened. This helps security teams reconstruct user activity timelines and investigate incidents more efficiently.
- Compliance-Ready User Activity Reports: Generate pre-built and customizable reports that provide visibility into user activities for security reviews, internal audits, and regulatory compliance requirements, including GDPR, HIPAA, SOX, and PCI DSS.
## Frequently Asked Questions
The Microsoft 365 Unified Audit Log is a centralized audit repository that records user and administrator activities across Microsoft 365 services such as Exchange Online, SharePoint, OneDrive, Teams, and Microsoft Entra ID. It collects audit events in one place, making it easier to conduct security investigations and meet compliance requirements.
Unified auditing is enabled by default for most Microsoft 365 organizations. If it has been disabled, an administrator can re-enable it, an administrator with the appropriate permissions can re-enable it.
User activities that you can track in Microsoft 365 audit logs include sign-ins, file access, file sharing, mailbox operations, Teams actions, and permission changes, as well as administrative actions across Microsoft 365 services, depending on your license and workload.
To search audit logs, you must be assigned an appropriate role such as Audit Reader, Audit Manager, Compliance Administrator, or Global Administrator. Without the required permissions, you won’t be able to view the captured audit events.
Audit logs track detailed user and administrator activities for conducting security investigations and being able to follow compliance requirements. However, usage reports in the admin center provide an overview of adoption and productivity metrics without showing specific audit activities.
Audit log retention depends on your Microsoft 365 license and audit retention configuration. Audit (Standard) and Audit (Premium) support different retention periods, with Premium providing longer retention for eligible events.
Regularly review audit logs for unusual sign-ins, excessive file access, permission changes, and abnormal sharing activity. For faster threat detection, organizations often use solutions such as Lepide to centralize audit events, generate real-time alerts, and simplify investigations across Microsoft 365 workloads.
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
Microsoft 365
### How to Monitor Mailbox, Teams, and OneDrive Activity
### How to Track Permission and Configuration Changes in Microsoft 365
### How to Investigate Risky Sign-ins in Microsoft Entra ID

---

PAGE: PowerShell to Backup and Restore Group Policy Objects
FILE: how-to-backup-and-restore-group-policy-objects.html

# PowerShell to Backup and Restore Group Policy Objects
## On this page
- Steps to Back Up and Restore Group Policy Objects using PowerShell cmdlet
- Backing up and restoring GPO using Lepide Group Policy Auditor
Taking regular backups of the Group Policy Objects in the Windows Server will help protect Group Policy Object from unwanted changes, as you can restore them whenever required. Windows PowerShell cmdlets give a simple way back up and restore Group Policy Objects. In this article, we will show you how to backup and restore GPO using PowerShell cmdlet.
## Steps to Back Up and Restore Group Policy Objects using PowerShell cmdlet
The following steps describe the process of backing up and restoring Group Policy Objects (in the same domain) using PowerShell cmdlets:
### Step 1 – Open Active Directory Module for Windows PowerShell
Navigate to the Start → All Programs, and click on the “Administrative Tools”; click on the Active Directory Module for Windows PowerShell.
### Step 2 – Use Backup-GPO -All cmdlet to backup all Group Policy Objects
If you want to backup all Group Policy Objects in the domain, you have to execute the following command.
Backup-GPO -All -Path <string> [-Comment <string>] [-Domain <string>] [-Server <string>] [<CommonParameters>]
To backup a single Group Policy Object, execute the following command.
Backup-GPO [-Name] <string> -Path <string> [-Comment <string>] [-Domain <string>] [-Server <string>] [<CommonParameters>]
### Step 3 – Open Group Policy Backup Location
Go to the location where backups of the Group Policy Objects have been stored. Note that the backup folder is named by a GUID. This text inside the middle brackets is the backup ID.
### Step 4 – Use Restore-GPO -All cmdlet to restore all Group Policy Objects
If you want to restore all Group Policy Objects, you have to execute the following command.
Restore-GPO -All -Path <string> [-Domain <string>] [-Server <string>] [<CommonParameters>]
You can execute the following command at Windows PowerShell to restore only one Group Policy Object.
Restore-GPO –BackupId <Guid> -Path <string> [-Domain <string>] [-Server <string>] [<CommonParameters>]
You can refresh the Group Policy Management console to see the required Group Policy Object back in the list of Group Policy Objects.
## Backing up and restoring GPO using Lepide Group Policy Auditor
Lepide Group Policy Auditor (part of Lepide Data Security Platform) can be used to create regular snapshots of Group Policy Objects. It stores the state of Group Policy Objects and lets the user restore back to this original state whenever required. In the following image, we can see the different options available for creating regular backups. Simply select the schedule time and the application will create regular backups:
In the following image, “Lepide Object Restore Wizard” has been shown. Here, you can select all the Group Policy Objects and follow the onscreen instructions in this wizard:
Please note that you will have to restore the entire object, as the individual attributes cannot be restored. Additionally, these backups cannot be used to restore the entire Windows Server environment or in a newly restored environment, because the application only creates snapshots of the Group Policy Objects and they cannot be used for complete recovery.
### Conclusion
When you need to backup and restore Group Policy Objects, you have numerous options open to you; including using Windows PowerShell commands. However, this method is very manual and for that reason can be repetitive and time consuming to perform on a regular basis. A better alternative would be to use Lepide’s Group Policy auditing software, as it allows you to automate the entire backup and restoration process.
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
Group Policy
### How to Disable Control Panel using Group Policy
### How to Use Group Policy to Map Network Drives on Windows
### How to Audit Group Policy Changes Using Event Logs

---

PAGE: How to Change Account Lockout Policy in Active Directory
FILE: how-to-change-account-lockout-policy-in-active-directory.html

# How to Change Account Lockout Policy in Active Directory
## On this page
- How to Change the Account Lockout Policy
- How Lepide Account Lockout Examiner Free Tool helps
An Account Lockout Policy is a built-in security policy through which the system administrators can set the conditions of how long and at what time a user account is going to be locked. It is a way to make sure that attackers are not able to carry out brute force attacks to figure out the user’s password. Such configuration can be done either from the local security policy of the computer or through the network administrator’s Group Policy Management Console.
## How to Change the Account Lockout Policy
To change or edit the Account Lockout Policy settings, follow the below steps:
- Open the Start Menu → Administrative Tools → Group Policy Management. Alternatively, press Windows + R, type gpmc.msc, and press Enter.
- Locate Domain Group Policy Object (GPO): Expand Forest → Domains in the console tree. Click the domain name used.
- Right-click “Default Domain Policy” (or the GPO where you want to set the policy), and then click “Edit” to open Group Policy Editor.
- In the Group Policy Editor, go to Computer Configuration → Policies → Windows Settings → Security Settings → Account Policies → Account Lockout Policy
- By double clicking Account Lockout Policy, three different account lockout settings can be seen that are available in AD. To define the policy setting → Right Click and setting → select Properties
- On the Security Policy Setting tab → Tick the Checkbox to define the Policy Setting and enter the required value.
- Click Apply and then OK
Three Major Parameters in the Account Lockout Policy within Active Directory are:
### 1. Account Lockout Duration
The account lockout duration determines how many times in a row a user can try to sign in with wrong credentials before the user account is locked. The number can be anywhere between 0 to 99,999 minutes. If 0 is chosen, the account will be locked until an administrator manually unlocks it.
Use ADUC to right-click a user whose account is locked out and then select Properties. On the Account tab of user properties, unlocking the account can be done by checking the Unlock Account ​‍​‌‍​‍‌​‍​‌‍​‍‌checkbox.
### 2. Account Lockout Threshold
The Account lockout threshold indicates the duration (in minutes) for which the account will be locked after it has been locked out due to the threshold being reached. The number can be from 0 to 999. If 0 is set, the account will never be locked automatically. This parameter must be set a value for the lockout duration and reset counter to work.
### 3. Reset Account Lockout Counter After
The reset account lockout counter specifies the period (in minutes) for which the failed login attempts counter will be reset to zero if no other failed attempts occur. Hence, if the user does not perform any failed logon attempts during this time, the count will be reset, and the user will be given another chance before the account is ​‍​‌‍​‍‌​‍​‌‍​‍‌locked. The value can be between 1 and 99,999 minutes and has to be less than or equal to the lockout duration.
## How Lepide Account Lockout Examiner Free Tool helps
Account lockouts can disrupt business operations by preventing employees from accessing the resources they need. The Lepide Account Lockout Examiner Free Tool enables administrators to quickly identify the source of lockouts and investigate their root cause. It also allows you to unlock accounts and reset passwords for locked out users, ensuring minimal downtime and continuity of access.
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
Active Directory
### How to Monitor Privileged Active Directory Group Changes
### How to Disable Inactive User Accounts Using PowerShell
### How to Find Out Who Unlocked a User Account in AD

---

PAGE: How to Check Active Directory Replication
FILE: how-to-check-active-directory-replication.html

# How to Check Active Directory Replication
## On this page
- What is Active Directory Replication?
- Types of Active Directory Replication
- Methods to check Active Directory Replication
- How Lepide Helps with AD Health Monitoring
The continuous monitoring of the health of all your critical IT systems is an essential requirement to help prevent system downtime and mitigate the damage associated with workplace server disruptions.
Monitoring the replication status of the Active Directory (AD) environment ensures that AD performance is optimized, and any errors are identified and fixed as soon as possible.
In this article, we will explain how to check AD replication status using the native methods of Repadmin and PowerShell and then take a look at a more straightforward way to do this using the Lepide Data Security Platform dashboard.
## What is Active Directory Replication?
The network information for Active Directory is being constantly modified or updated. So, when information is updated on one domain controller (DC) of the AD network, all the other DCs in the network need to be updated with the new information. This is done in Active Directory through a process called replication.
The replication process ensures that all the controllers store the same set of information and are in sync with each other. Replication in Active Directory is independent of the forest, tree or domain structure.
Before Windows server 2000, Windows NT followed a master-slave approach by employing a single, writable Primary Domain controller (PDC) and multiple associated, read-only Backup Domain Controllers (BDC). The main shortcoming of this model was that no changes can be made to the database if the Primary Domain Controller (PDC) was unavailable. However, in the multi-master approach, all the domain controllers can act as masters and are provided with both read and write access. This makes replication more synchronous and easier to manage.
## Types of Active Directory Replication
Active Directory replication can be classified into two types and these are discussed as follows:
1. Intra-site Replication : As the name suggests, intra-site replication takes place between domain controllers within the same site. This process is quite straightforward and despite the number of domain controllers, any directory update will be replicated in less than a minute. This replication is performed within a site by means of the ring topology and does not need to be configured manually as it occurs automatically within the site.
2. Inter-site Replication : If Active Directory infrastructure contains more than one site, when a change happens to a domain controller in one site this change needs to be replicated to domain controllers in other sites. This is known as inter-site replication. This type of replication takes place by means of site links and also utilizes the ring topology, but it is different to the intra-site replication. Inter-site replication occurs between two domain controllers called bridgeheads. At least one domain controller within a site is assigned the role of bridgehead. In contrast to the intra-site replication, this inter-site replication must be configured and does not occur automatically.
## Methods to check Active Directory Replication
If there are problems in replication between domain controllers, this can lead to issues such as authentication failures and the failure to access network resources. This can then lead to disruptions in the functioning of the organization. To overcome these problems, replication between domain controllers must be monitored regularly. This can be achieved by using tools such as Repadmin , the Active Directory Replication Status Tool or by using Windows PowerShell .
### Using Repadmin to check Active Directory Replication
Repadmin is a command line tool that is used for checking the replication status, diagnosing replication failures and troubleshooting replication errors. Windows Server 2003 and later versions of Windows Server have Repadmin.exe built in and it can be run as a Domain Administrator or Enterprise Administrator.
The repadmin.exe tool provides a convenient way to check and resolve the replication problems that occur in Active Directory, however, the same functions can also be performed using Windows PowerShell commands and these are explained later in this guide.
Repadmin can be used by following the steps below:
- From the Start menu, right click on CommandPrompt
- Click on Run as Administrator . This opens an elevated command prompt
- Run the ntdsutil command from the elevated command prompt
This will open Repadmin.exe . Among other functions, this can be used to check the replication status, view the replication topology, create replication topology and force replication between domain controllers.
The commands for some basic operations using Repadmin are given as follows:
repadmin /replsummary
This command is used to provide the replication status within the Active Directory forest. It also displays the number of replication attempts with respect to the failures. It identifies the domain controllers that have failed replication (both inbound and outbound) and summarizes the results.
repadmin /showrepl
This command is used to obtain detailed information regarding the replication attempts. It also gives an overview of the replication topology. It helps identify the specific domain controller that has failed to replicate while troubleshooting. This command can also be modified to show the replication partners for a specific domain controller. This can be done by specifying the hostname of the domain controller after the repadmin /showrepl comman. For example, repadmin /showrepl DC02.
This command can also be modified to display only the errors using: repadmin /showrepl /errorsonly.
repadmin / queue
This command can be used to get the queue status of the domain controller. It displays the inbound replication requests that must be issued by the domain controller. The number of items in the queue is also displayed. A replication problem is indicated if the queue is very long. Using this command will highlight if there is a problem with replication or if the required replication has just been queued.
repadmin /replicate
This command is used to force the immediate replication of a directory or schema partition from a source domain controller to a destination domain controller. It can be used to check the replication success after any suspected fault conditions are removed. As well as this, it can also be used to check the replication status between two domain controllers.
repadmin /syncall
This command is for synchronizing a specific domain controller with all its replication partners. The following syntax is used:
repadmin /syncall [ ] [ ]
Here, DSA is used to specify the host name of the domain controller and the Naming Context is used to specify the distinguished name of the directory partition. The flags can be used to perform specific actions. Examples of some of the flags that can be used are:
- /a – Aborts if a server is unavailable.
- /A – Synchronizes all the naming contexts on the home server.
- /d – Identifies the servers by the distinguished names.
- /e – Synchronizes domain controllers across all sites.
- /h – Displays help.
- /i – Iterates indefinitely.
- /I – Runs the repadmin / showrepl command
- /s – Does not synchronize.
### Checking Active Directory Replication using PowerShell
Windows PowerShell can also be used to perform several operations associated with replication and these are as follows:
Get-ADReplicationUpToDatenessVectorTable DC01
This is used to view the replication status information. It displays a replication report using the up-to-dateness vector table. This is maintained by every domain controller and helps keep track of the highest USN from each domain controller in the forest. There are several modifications of this command that can be used for specific purposes.
Get-ADReplicationPartnerMetadata
This command is used to obtain the replication metadata of a specific object in Active Directory.
Get-ADReplicationQueueOperation
This can be the PowerShell equivalent of the repadmin /queue command. It is used to get the inbound replication queue details.
Sync-ADObject
This command can be used to replicate specific objects between two domain controllers that have partitions in common. However, they need not be direct replication partners.
Get-ADReplicationFailure
This can be used to obtain a collection of data that can be used to describe a replication failure. It returns all the failures for a specific domain controller.
## How Lepide Helps with AD Health Monitoring
An alternative, more straightforward method of checking Active Directory replication status is to use the Health Monitoring dashboard within the Lepide Data Security Platform .
The Active Directory Health Check is an integrated feature of the Lepide Solution. It provides a simple and powerful means of keeping track of important elements of your Active Directory to ensure the continuity and health of the AD environment. It provides continuous monitoring and real-time alerts for NT Directory services, DNS Servers, Disk space, CPU, and memory along with service and replication activity.
To display the Lepide dashboard, click the Health Monitoring icon.
The example below shows the Health Monitoring dashboard including replication status:
The twelve elements which are monitored on the Health Monitoring dashboard are:
- ­Server Availability
- ­CPU and Memory Usage
- Active Directory Services
- ­ESENT Database Performance
- ­Active Directory Web Services
- ­DFSR Replicated Folders
- ­Replication Status
- ­LDAP Status
- ­Address Book Status
- ­Directory Service Status
- NTDS Performance Counters
- ­DNS Performance Counters
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
SharePoint
### How to Audit SharePoint Permissions and Access Changes
Exchange Server
### How to Compare Permissions in Exchange Server
### How to Track Who Accessed Mailboxes in Exchange Server 2016

---

PAGE: How to Check AD User Account Status using PowerShell
FILE: how-to-check-ad-user-account-status-using-powershell.html

# How to Check AD User Account Status using PowerShell
## On this page
- Understanding AD account status properties
- How to Check AD User Account Status with PowerShell Commands
- How Lepide Free Tool Helps
AD User Account Status refers to the current state of a user account in Active Directory, indicating whether the account is enabled, disabled, locked out, or expired. Checking this status is essential for security auditing and compliance management.
### Key PowerShell Cmdlets for AD User Account Status
- Get-ADUser – Retrieves user account properties including enabled status, lockout state, and expiration date
- Search-ADAccount – Finds accounts matching specific criteria such as locked out, expired, or disabled status
The frequent checking of the status of user accounts in Active Directory (AD) is essential for meeting compliance and security considerations. This can determine whether a user account is enabled, disabled, locked or has expired. Checking your Active Directory account status should form part of a regular audit to highlight any risks and therefore reduce your chances of a security breach.
## Understanding AD account status properties
The following are some account status properties to check:
Property | Description
Enabled | This indicates whether the user account is enabled (True) or disabled (False).
LockedOut | This indicates whether the account is currently locked out due to failed login attempts.
AccountExpirationDate | This shows when the account expires.
PasswordExpired | This indicates whether the user’s password has expired (True) or is still valid (False).
LastLogonDate | This shows the last time the user successfully logged into the domain.
In this article, we will look at how to check AD account status using the native method of PowerShell and then an alternative method using the Lepide Active Directory User Status Reporter tool, which requires no scripting, provides a visual interface, and offers one-click export to CSV.
## How to Check AD User Account Status with PowerShell Commands
### Prerequisites
Before running the PowerShell commands in this article, ensure you have:
- ActiveDirectory PowerShell module installed (included with RSAT or available on domain controllers)
- Windows Server 2008 R2 or later , or Windows 7/8/10/11 with RSAT installed
- PowerShell 3.0 or later (PowerShell 5.1+ recommended)
- Read permissions on Active Directory user objects (Domain Users can query basic properties; Domain Admins or delegated permissions required for full property access)
Using PowerShell, you can efficiently identify AD user account status by using the Get-ADUser and Search-ADAccount cmdlets.
To get AD users’ account status using PowerShell, follow these steps:
- Open Windows PowerShell as an administrator
- Run the Get-ADUser command with the appropriate parameters
- Review the output or export to CSV for reporting
### To find the status of all users
Get-ADUser -Filter * -Properties Enabled | Select-Object Name, Enabled
Example Output
### To export the account status to a CSV file, execute the following script
Get-ADUser -Filter * -Properties Enabled | Select-Object Name, Enabled To export the account status to a CSV file, execute the following script: Get-ADUser -Filter * -Properties Enabled, LockedOut, PasswordExpired, AccountExpirationDate, LastLogonDate | Select-Object Name, SamAccountName, Enabled, LockedOut, PasswordExpired, AccountExpirationDate, LastLogonDate | Export-Csv -Path "C:\Reports\AD_User_Account_Status.csv" -NoTypeInformation
### To check the status of a specific user
To check the status of a specific user, use the -Identity parameter and request the relevant properties.
Get-ADUser -Identity 'Bob' -Properties Enabled, LockedOut, AccountExpirationDate | Select-Object name, Enabled, LockedOut, AccountExpirationDate
Enabled this indicates whether the user account is enabled (True) or disabled (False).
### To find all enabled AD users
You can find all active user accounts by setting the Enabled filter to $true
Get-ADUser -Filter 'Enabled -eq $true' | Select-Object name, SamAccountName
### To find all disabled AD users
This will generate a list of all user accounts that are currently disabled
Get-ADUser -Filter 'Enabled -eq $false' | Select-Object name, SamAccountName
### To Find all locked-out user accounts
The Search-ADAccount cmdlet is the most efficient way to find all accounts that are currently locked out due to incorrect password attempts
Search-ADAccount -LockedOut -UsersOnly | Select-Object Name, SamAccountName, LastLogonDate
### To find all expired user accounts
This command will retrieve all user accounts where the AccountExpirationDate has passed, which is useful for cleaning up temporary or contract accounts.
Search-ADAccount -AccountExpired -UsersOnly | Select-Object Name, SamAccountName, AccountExpirationDate
## How Lepide Free Tool Helps
An alternative solution which requires no PowerShell expertise is to use the Free Active Directory User Status tool from Lepide . This free tool provides a visual interface for viewing AD user account status, requires no scripting knowledge, and offers one-click export to PDF or CSV. It will provide you with a snapshot of your Active Directory environment and highlight the risks so that you can reduce your chances of a security breach.
### To use the Lepide Active Directory User Status Tool
- Download the free tool and enter your AD details
- Click View Report to see the analysis
- The report can be saved to PDF or CSV format
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
PowerShell
### How to List and Filter Users in Entra ID using PowerShell
### How to Use Remove-Item PowerShell cmdlet to Delete Files
### How to Get an Access Control List (ACL) for Folders and Subfolders

---

PAGE: How to Check Entra ID (Azure AD) Activity/Audit Logs
FILE: how-to-check-entra-id-azure-ad-activity-audit-logs.html

# How to Check Entra ID (Azure AD) Activity/Audit Logs
## On this page
- Different Types of Activity Logs in Entra ID
- How to Monitor your Entra Id Logs
- Limitations of Entra ID Audit Logs
- How Lepide Auditor Helps in Entra ID Auditing
Microsoft Entra ID, formerly known as Azure Active Directory (Azure AD), is a cloud-based identity and access management service that employees can use to access external resources. These resources include Microsoft 365, the Azure portal, and many other SaaS applications.
By the continuous monitoring of network traffic and analysis of user behavior, Entra ID identifies any suspicious activities, detects unauthorized applications and stops unauthorized access attempts, ensuring that only trusted and secure applications operate on the system.
However, monitoring this activity can be a difficult task using manual tools. The Entra audit log stores data on a directory-by-directory basis, so to search for data across different directories, you need to run the same search multiple times. In addition, the native event log filters don’t contain an exclude function, so to filter out white-listed applications, you will need to export the log data into a CSV file and analyze it from there.
In this guide to auditing Entra ID activity logs, we will look at the types of activity logs generated by Entra ID and how they can be monitored to provide a more secure and compliant Microsoft 365 environment. We will then look at how the Lepide Auditor can help with the auditing of Entra ID.
## Different Types of Activity Logs in Entra ID
Entra ID provides several different types of logs that allow administrators to monitor activity, respond to issues, and maintain the security of their organization. In this guide, we will look at Entra ID Activity Logs which are described below:
Activity Logs : These logs provide insights into the operation of a directory. These include information about users and group management, service status, and more. Activity logs are divided into two further types:
- Audit Logs : These logs record changes applied to your tenant, such as users and group management or updates applied to your tenant’s resources. They help administrators track changes made in their environment and understand the cause of such changes.
- Sign-in Logs : These logs provide information about who signed in, when, where, and through what method. They are a powerful tool for IT administrators to analyze and gain insights into how users access applications and services.
## How to Monitor your Entra Id Logs
There are various built-in tools and services provided by Microsoft to monitor and report on Entra ID activity logs in Microsoft 365 and these are given below:
- Entra ID Portal
- Microsoft 365 Admin Center
- Azure Monitor
- Microsoft Graph API
### Entra ID Portal
Sign-in Logs : You can access sign-in logs directly from the Entra ID portal. To do this follow the steps below:
- Navigate to Microsoft Entra, select Monitoring, Sign-ins.
- Here, you can view details about each sign-in event, including the user, location, date and time, and status of the sign-in.
Audit Logs : In a similar way, you can view audit logs as follows:
- Navigate to Microsoft Entra, Monitoring, Audit logs.
- These logs provide information about changes made within your Azure AD, such as user and group management activities.
### Microsoft 365 Admin Center
Security and Compliance Center : The Microsoft 365 Security & Compliance Center provides a variety of reports related to security and compliance, including Entra ID logs.
- Navigate to https://protection.office.com and sign in with your admin account.
- Here, you can access reports like Risky sign-ins, Users flagged for risk, and more.
Audit Log Search : The Audit Log Search tool allows you to search the unified audit log in Microsoft 365. To access this:
- Go to Security & Compliance Center, Search & Investigation, Audit log search.
- Here, you can search for specific events or filter by date range, users, activities, etc.
### Azure Monitor
Azure Monitor is a service that collects, analyzes, and responds to monitoring data from your cloud and on-premises environments. It provides an understanding as to how your applications are performing and identifies and allows you to respond to any issues affecting them.
### Microsoft Graph API
The Microsoft Graph API provides a unified programmability model that you can use to access your Entra ID logs. This allows you to integrate Entra logs with your own custom applications or third-party SIEM tools. You can also use the Microsoft Graph API to view sign-in logs and audit logs.
## Limitations of Entra ID Audit Logs
Entra ID audit logs provide a centralized location to monitor changes and activities across your Microsoft 365 environment. This single pane of glass reporting enables administrators to easily identify patterns, anomalies, and any potential security risks.
However, while Azure AD audit logs provide an insight into changes, they do not provide automated configuration backups. Other limitations include:
- There are no automatic backups with additional tools or manual processes often being required for recovering an Entra ID configuration.
- Logs alone cannot perform granular restores of individual settings or configurations as a separate backup and restore solution is required.
- For organizations managing multiple tenants, Entra ID logs do not multi-tenant management capabilities which potentially complicates standardization and consistency efforts.
- Entra ID logs have retention limitations unless extended storage is applied through external solutions like Azure Monitor or third-party tools.
- Audit logs often generate vast amounts of data, which requires manual analysis or external tools to gain visibility over activity. Also, logs are spread across different areas which requires extensive time and effort to correlate data.
- Interpreting audit logs may require expert knowledge, which can pose a challenge for organizations without dedicated IT security capability.
## How Lepide Auditor Helps in Entra ID Auditing
The Lepide Auditor for Entra ID allows you to report across all your audit data at once using pre-defined reports. You can choose which audit logs you want to see to prioritize the most important data to focus on. Alerts can be set up to notify you about suspicious activity to mitigate risk and prevent a data breach. In addition, our Microsoft Entra ID auditing tool enables you to store your log files for compliance and investigation purposes.
To see all changes which have occurred in Entra ID, you can run the All Azure AD Changes Report. An example of this is shown below:
To run this report:
- Select Lepide Auditor, Reports
- From here, expand Azure AD
- Select All Azure AD Changes
- Specify a time frame if required
- Select Generate Report
The report is generated and can be filtered, sorted and exported to CSV and PDF formats.
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
File Server
### How to Check Who Last Modified a File in Windows?
Group Policy
### How to Disable Control Panel using Group Policy
### How to Use Group Policy to Map Network Drives on Windows

---

PAGE: How To Check FSMO Role Changes
FILE: how-to-check-fsmo-role-changes.html

# How To Check FSMO Role Changes
## On this page
- How to List Current FSMO Role
- How to Check FSMO Roles Changes?
- How Lepide Helps
Flexible Single Master Operations (FSMO) originated from Microsoft’s work to move towards a Single Master Model in Active Directory. This meant that just one Domain Controller (DC) could make changes to the domain. However, this became a problem as if the master DC went down, as no changes could be made at all until it was back up again.
The solution was to separate the responsibilities of the DC into several roles. This meant that if one of the DCs went down, another one could take over the missing role. This is known as Flexible Single Master Operation (also known as FSMO or FSMO Roles).
There are five FSMO roles. By default, when you create an Active Directory domain, all FSMO roles are assigned to the first domain controller in the forest. However, domain admins can reassign FSMO roles to other domain controllers if required.
There are 5 Flexible Single Master Operations (FSMO) roles:
- ­Domain Naming Master
- ­Schema Master
- ­PDC Emulator
- ­RID Master
- ­Infrastructure Master
It is essential to regularly monitor FSMO roles as if a compromised user transfers the FSMO role from one domain controller to another, this could cause a huge security risk in the network. This transfer of FSMO role could be misused by users with admin access to that DC.
This document explains four different native ways to check FSMO roles before looking at a more straightforward method of using the Lepide Data Security Platform to list all Domain Controller changes
## How to List Current FSMO Role
### 1. List Current FSMO Role Holders using netdom
netdom query fsmo
### 2. List Current FSMO Role Holders using PowerShell
You can list which domain controllers hold FSMO roles with these two PowerShell commands:
To get domain level FSMO roles:
get-addomain | select InfrastructureMaster, PDCEmulator, RIDMaster
To get forest level FSMO roles:
Get-ADForest | select DomainNamingMaster, SchemaMaster
## How to Check FSMO Roles Changes?
### 1. Enbale Auditing using GPMC
The following actions need to be carried out on the domain controller (DC):
- Open the Group Policy Management Console
- In the Group Policy Management Console, browse to the OU, right click and select Create a GPO in this domain , and Link it here . Name the GPO and then link it to an OU
- Right-click on the GPO, and choose Edit
- From the left pane of the Group Policy Management Editor, navigate to Computer Configuration , Policies , Windows Settings , Security Settings , Local Policies , Audit Policy , DS Access
- ­Audit Detailed Directory Service Replication
- ­Audit Directory Service Access
- ­Audit Directory Service Changes
- ­Audit Directory Service Replication
- Double-click each of the audit policies and check the boxes under Configure the following audit events , Success and Failure
- Click Apply and then OK
### 2. View FSMO role change events using Event Viewer
Perform the following actions on the Domain Controller:
- Click Start , search for Event Viewer, right-click it, and select Run as administrator
- On the left pane in the Event Viewer window, navigate to Applications and Services Logs , Directory Service
- On the right pane under Actions, click Filter Current Log ….
- In the pop-up window, enter Event ID 1458 in the field labeled
- Click OK
This will give you a list of where Event ID 1458 has occurred. Double-click on the Event ID to view its properties.
### 3. View FSMO role Using Active Directory Users and Computers (ADUC)
- Open Active Directory Users and Computers on a computer with the Active Directory tools installed.
- Right-click on the root of the console (usually “Active Directory Users and Computers” at the top).
- Select Operations Masters…
- This will open a dialog box showing the three FSMO roles for the domain. You can switch between tabs to view forest-level FSMO roles as well.
Though native auditing allows you to look for changes in the FSMO roles, it can be a complex and time-consuming task and can be difficult to manually analyze and investigate changes on a large scale. An alternative, more straightforward solution is to use the Lepide Data Security Platform to monitor Domain Controller activity.
## How Lepide Helps
Among the many pre-defined reports which are including within the Lepide Auditor for Active Directory , there are several Domain Controller Reports. These reports are easily generated and require no knowledge of PowerShell scripting. An example of the Domain Controller Logon/Logoffs Report is shown below:
To run this report:
- Select Lepide Auditor, Reports
- From here, expand Active Directory from the tree structure on the left-hand side
- Select Domain Controller Logon/Logoffs
- Specify a Date Range or leave it as the default of today
- Select Generate Report
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
Active Directory
### How to Monitor Privileged Active Directory Group Changes
### How to Change Account Lockout Policy in Active Directory
### How to Disable Inactive User Accounts Using PowerShell

---

PAGE: How to View or Check Netapp Logs
FILE: how-to-check-logs-in-netapp-cluster-mode.html

# How to View or Check Netapp Logs
## On this page
- How to Check the Logs using Native Methods
- How Lepide can Help
The auditing of NetApp file server logs allows you to identify suspicious or unauthorized activities, such as unauthorized access attempts, modifications, or deletions of files. This information is crucial for detecting security breaches, investigating incidents, and preventing future unauthorized access.
## How to Check the Logs using Native Methods
Login to your cluster system and execute the following command:
By default, the command displays EMERGENCY, ALERT and ERROR severity level events with the following information. The most recent events are listed first:
- ­The time at which the event occurred.
- ­The node in which the event occurred.
- ­The severity of the event.
- The event’s message.
To display detailed information about the events, use one or more of the optional parameters that affect how the command output is displayed and the amount of detail that is included. For example, to display all the details of the event, use the -detail parameter.
To display NOTICE, INFORMATIONAL or DEBUG severity level events, use the -severity parameter.
## How Lepide can Help
A simpler, more straightforward approach to check NetApp Cluster Mode logs is to run the All File Server Interactions Report from the Lepide Auditor for NetApp Filer . An example of this report is shown below:
This report is run as follows:
- Select Lepide Auditor, Reports
- Select All File Server Interactions from File Server reports
- Specify a Date Range
- Select Generate Report
The report is generated and can be filtered, sorted and exported to CSV and PDF format.
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
File Server
### How Can I See Who Accessed or Modified a File or Folder in Windows?
### Find Who has Access to What Data on Windows File Server
### Find Users Who Have Direct Permissions on File Shares

---

PAGE: How to Check Who Last Modified a File in Windows?
FILE: how-to-check-who-last-modified-a-file-in-windows.html

# How to Check Who Last Modified a File in Windows?
## On this page
- Using the Native Method
- How Lepide Helps
Tracking file and folder modifications is vital for safeguarding data and systems. By monitoring changes, unauthorized access or alterations can be quickly identified and addressed, problems related to file access or permissions can be troubleshooted, and evidence can be provided in the case of a security incident.
In this article we will explore the native method for tracking who last modified a file in Windows using Event Logs and a more straightforward method using the Lepide Auditor for File Server.
## Using the Native Method
To be able to track changes to files and folders in Windows, it is necessary to first enable auditing for the desired files and folders. Once auditing is enabled, Windows will document all access and modification events in the security event log.
### Step 1- Enable Auditing at Server Level
To enable auditing at server level follow the steps below:
- Select Start , Administrative tools , Local security policy snap-in
- Expand Local policy , Audit policy
- Go to Audit object access
- Select Success/Failure (as needed)
- Confirm your selections and click OK
### Step 2 – Enable Auditing at Object Level
To enable auditing at object level follow the steps below:
- Navigate Windows Explorer to the file you want to monitor
- Right click on the target folder/file and select Properties , Security , Advanced
- Select the auditing tab
- Click the ADD button
- Choose the users or groups you want to give audit permissions to
- In the Auditing Entry dialog box, select the types of access you want to audit. You need to select Success events separately to Failure events. Click OK when finished
- Verify your selections and click APPLY
### Step 3 – Search the Event ID 4656
Please follow below steps to search relevant Event ID:
- Open ‘Event Viewer’
- Expand ‘Windows Logs’ → Select ‘Security’ → Click on ‘Filter Current Log..’
- Enter the Event ID 4656
- When all the events having ID are listed, double-click on any event to see its details. Check the ‘Account Name’ to see who modified the file.
## How Lepide Helps
An alternative, more straightforward method of monitoring user activity is to use the Lepide Auditor for File Server which captures file and folder events in both Windows File Servers and NetApp filers.
The ‘All File Server Interactions Report’ is one of the many reports included within the Lepide’s file server auditing section and displays detailed information about all changes that have been made by users in file systems. Below is an example of the ‘All File Server Interactions Report’:
To run this report:
- From the Lepide Auditor , Reports screen, expand File Server and select All File Server Interactions
- Specify a date range and click Generate Report
- The report will generate and can then be filtered, sorted and exported to CSV and PDF format
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
File Server
### How Can I See Who Accessed or Modified a File or Folder in Windows?
### Find Who has Access to What Data on Windows File Server
### Find Users Who Have Direct Permissions on File Shares

---

PAGE: How to Compare Permissions in Exchange Server
FILE: how-to-compare-permissions-in-exchange-server.html

# How to Compare Permissions in Exchange Server
## On this page
- Why Compare Exchange Server Permissions?
- Can you Compare Permissions in Exchange Server Natively?
- How to Compare Exchange Server Permissions using Lepide
Exchange Server Mailboxes contain high business impact information (HBI) and personally identifiable information (PII), making them a prime target for attackers. Whenever there is non-owner access to a mailbox, it could lead to inappropriate access to sensitive data and so needs to be regularly monitored.
When setting up your Exchange Server, it is essential to define access control rights with the utmost care and ensure that the Principle of Least Privilege (PoLP) is adhered to with users having only the bare minimum of access permissions they need to do their jobs. Once permissions are set up, the regular auditing of Exchange Server permission changes is critical to ensure the security of mailboxes and to meet compliance requirements. Working in this way will mitigate risk and limit the chance of a data breach.
## Why Compare Exchange Server Permissions?
Comparing Exchange Server permissions between two dates in time can be beneficial for an IT or security team in several ways:
- User Access Analysis : By comparing Exchange Server permissions, the team can assess any changes in user access rights over time. This analysis helps identify discrepancies, such as users gaining unauthorized access to sensitive email accounts or distribution lists. It allows the team to ensure that only authorized individuals have the appropriate access privileges, reducing the risk of data breaches or unauthorized actions.
- Compliance Verification : Many industries have specific compliance requirements, such as the Payment Card Industry Data Security Standard (PCI DSS) or the Sarbanes-Oxley Act (SOX). Comparing Exchange Server permissions helps validate compliance by ensuring that user access aligns with established policies and regulations. It assists in maintaining proper controls and minimizing the risk of non-compliance-related penalties or breaches.
- Security Incident Investigation : If a security incident or email-related breach occurs, comparing Exchange Server permissions can aid in the investigation. It helps identify if any unauthorized changes were made to user access rights or mailbox permissions that might have facilitated the incident. Analyzing the permissions between two dates provides crucial insights for understanding the scope and impact of the incident and determining the appropriate response.
- Change Management and Auditing : Exchange Server permissions are subject to changes due to various factors, including organizational restructuring, employee onboarding or offboarding, or system updates. By comparing permissions between two dates, the IT team can track and document these changes for auditing purposes. It ensures that all modifications to Exchange Server permissions are properly authorized, documented, and aligned with the organization’s policies.
- Proactive Security Measures : Regularly comparing Exchange Server permissions helps maintain a proactive security stance. It allows the team to identify potential vulnerabilities or suspicious changes in user access before they are exploited. By promptly addressing any unauthorized modifications or anomalous permissions, the team can mitigate security risks and prevent unauthorized access to critical email communications and sensitive information.
## Can you Compare Permissions in Exchange Server Natively?
Historic permissions analysis is something that is not possible to do using native tools for Exchange Server, but it can be achieved using the Lepide Data Security Platform .
## How to Compare Exchange Server Permissions using Lepide
The Lepide Historic Permissions Analysis Reports allow you to list historic permissions for a specified date range and to compare permissions between two dates. These reports can be generated for Exchange Server, Active Directory and File Server and here, we will look at the Exchange Server Analysis Report.
Exchange Server permission analysis displays the historical changes made in the permissions of Exchange Server objects. The Lepide Solution allows you to compare the permissions for these objects between two date and time intervals. You can also save separate reports on Permission History and Compare Permission in PDF, MHT or CSV formats.
Here is an example of the Exchange Server Analysis Report:
n this example, the dates are both 5/3/2023 but the times are different. They are 3.49 pm and 3.57 pm.
The report shows the permissions that have been changed between those times and who has changed them.
Permissions are color coded for clarity and are as follows:
- Green – permissions have been added
- Blue – permissions have been modified (not shown in this example)
- Red – permissions have been removed
The Exchange Server Analysis Report is straightforward to run:
- From the Permission and Privileges screen, choose Historic Permissions Analysis, Exchange Server Analysis
- Select a date range and click Generate
- Expand the relevant folder to see permission history
- To see the comparison between two dates.
- Click the Compare Permission tab
- Select the First Date and the Second Date and click Compare
- The permissions comparison data will be displayed
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
Exchange Server
### How to Track Who Accessed Mailboxes in Exchange Server 2016
### How to Monitor the Health of Exchange Server
### How to Track Permission Changes on Exchange Server Mailboxes

---

PAGE: PowerShell to Create New Users in Active Directory
FILE: how-to-create-modify-and-remove-user-in-active-directory-using-powershell.html

# PowerShell to Create New Users in Active Directory
## On this page
- Create a Single User in Active Directory
- Creating Bulk Users in Active Directory
- Examples where Users would be Created with PowerShell
- Modify Users in Active Directory
- Reset Password for AD Users
- Removing a Active Directory User Account
- Create an inetOrgPerson User
- Conclusion
In this post, I’ll show you how to create a new user, modify an existing user and remove an old user in Windows Active Directory using PowerShell.
## Create a Single User in Active Directory
The PowerShell New-ADUser CMDlet is used for creating a user in Active Directory.
PowerShell offers multiple ways to not only create a single user but to create Active Directory user objects in bulk. The CMDlet New-ADUser doesn’t have many mandatory parameters but you can use optional parameters while creating a new user.
- Using the OtherAttributes parameter, you can change property values that are not related to cmdlet parameters. The attribute name needs to be enclosed in single quotes when using this parameter.
- To create a user, you must give the SamAccountName parameter.
- The container or organizational unit (OU) for the new user is specified using the Path parameter. When the Path option is not used, the cmdlet creates a user object in the domain’s default user object container.
The following techniques describe various ways to build an object using this cmdlet:
- With the New-ADUser command, use the OtherAttributes parameter to specify the parameters and values and to set any additional values.
- A new user can be created from a template. Use the Instance parameter to create a new user or copy an existing one to the new object. The object used in the Instance parameter is used as a template.
- Import a CSV file with a list of object properties to construct custom objects using the Import-Csv cmdlet.
- The New-ADUser cmdlet can then be used to construct user objects by passing these objects through its pipeline.
The following shows examples of the different parameters that can be used:
New-ADUser –SamAccountName “username” –DisplayName “username” –givenName “Username” –Surname “surname” –AccountPassword (ReadHost –AsSecureString “Message”) –Enabled $true –Path ‘CN=Users,DC=Doc,DC=Com’ –CannotChangePassword $false –ChangePasswordAtLogon $true –PasswordNeverExpires $false -EmailAddress “email” –EmployeeID “ID” –Department “string”
Below are the descriptions of parameters used in the above CMDlet:
Parameter | Description
AccountExpirationDate | Specify the account’s expiration date
AccountPassword | Specify the account’s password
AuthType | Select the authentication type when running the command
CannotChangePassword | Prevent the account owner from changing the password (usually used for service accounts)
ChangePasswordAtLogon | Force the user to change the account password at the next login
City | Specify the city for the user account
Company | Specify the company for the user account
Confirm | Get a confirmation prompt to run the cmdlet
Country | Specify the country for the user account
Credential | Run the command with alternative credentials
Department | Specify the user’s department
Description | Specify a description for the user account
DisplayName | Specify the display name of the account
EmailAddress | Specify the account’s email address
EmployeeID | Specify the user’s employee ID
Enabled | Enable the user account
Instance | Create a user account based on an existing account, such as one with the same department and title properties as the account you are creating
Manager | Specify the manager of the user account
Office | Specify the office attribute of the user account
Organization | Specify the user’s organization
OtherAttributes | Specify the value for an attribute for which there is no corresponding parameter in the cmdlet, such as the extensionAttribute1 to 15 attributes
PasswordNeverExpires | Force the account’s password to never expire
PasswordNotRequired | Specify that the account, such as a service account, does not require a password
Path | Specify the OU path to create the user account in
SamAccountName | Specify the account’s SAMAccountName attribute, a logon name used to support clients and servers running earlier versions of Windows, such as Windows NT 4.0, Windows 95 or LAN Manager
Server | Connect to an alternate DC while running the command
State | Specify the user’s US state
StreetAddress | Specify the user’s address
Title | Specify the user’s title
Type | Specify the user object’s type, such as a normal user or an inetOrgPerson user
UserPrincipalName | Specify the account’s userPrincipalName (UPN), which is typically the name that the user will use to log on/td>
WhatIf | See what the output of the cmdlet would be without actually running it
After executing the command, PowerShell will ask for the password.
Enter the password and the user will be created.
## Creating Bulk Users in Active Directory
Before creating the bulk users through PowerShell using the Import-CSV CMDlet, you will need to create a CSV file. The following is an example of the CSV file required:
Now, execute the following command to create bulk users in AD.
Import-CSV d:\Share\testing.csv | New-ADUser
The Import-CSV provides pipeline input to the New-ADUser CMDlet. It processes the values of the CSV file to create the new users. Executing this command will load the Active Directory module first.
After completing the action, you’ll return to the same prompt.
Check Active Directory for the newly created users.
## Examples where Users would be Created with PowerShell
Here are some examples of where you may want to use PowerShell to add user accounts:
- Create a new user account.
- Create a user account in a particular OU.
- Create a user and set attributes not covered by the cmdlet’s parameters.
- Create an inetOrgPerson user.
- Create a new user based on an existing AD user.
- Create multiple user accounts using a CSV file.
- Create users in bulk using a PowerShell script.
- Create users in bulk by importing their attributes from a CSV file.
### Create a New User Account
Specify only the account name.
The simplest example is creating a new user account by specifying only its name attribute:
New-ADUser M. Byrde
Running this will create the user but won’t show any output. To check whether the user was added successfully, we can list all Active Directory users using the following:
Get-ADUser -Filter * -Properties samAccountName | select samAccountName
However, the user we just created has more attributes than just a name; the following attributes are set by default:
- The account is created in the ‘Users’ container.
- The account is disabled.
- The account is a member of the Domain Users group.
- The user must reset the password at the first logon.
Note that many attributes are not populated including the password attribute meaning that no password is set
Specify Additional Attributes
To resolve this, we can a new account that is usable by specifying more attributes:
New-ADUser -Name "Ash Williams" -GivenName "Ash" -Surname "Williams" -SamAccountName "A.Williams" -UserPrincipalName "A.Williams@lpde4.local" -Path "OU=Managers,DC=lpde4,DC=com" -AccountPassword(Read-Host -AsSecureString "Input
The Read-Host parameter will ask you to input a new password. Note that the password should meet the length, complexity and history requirements of your domain security policy.
Let’s now see the results by running the following cmdlet:
Get-ADUser A.Williams -Properties CanonicalName, Enabled, GivenName, Surname, Name, UserPrincipalName, samAccountName, whenCreated, PasswordLastSet
To create a user account with even more attributes, use the following command:
New-ADUser -Name "Justin Hammer" -GivenName " Justin " -Surname " Hammer " -SamAccountName " Justin - Hammer " -AccountPassword (ConvertTo-SecureString -AsPlainText “webdir123R” -Force) -ChangePasswordAtLogon $True -Company "ABC Limited" -Title "CEO" -State "California" -City "San Francisco" -Description "Test Account Creation" -EmployeeNumber "45" -Department "Engineering" -DisplayName "Justin Hammer" -Country "US" -PostalCode "94001" -Enabled $True
To see a few of the new user’s attributes, use the following:
Get-ADUser -Identity Justin- Hammer -Properties * | select name,samaccountname,company,title,department,city,state,country,description,employeenumber,postalcode
## Modify Users in Active Directory
Use the Set-ADUser CMDlet to modify the user in AD.
Set-ADUser –Identity “CN=TestUser7,CN=Users,DC=www,DC=DOC,DC=com” –SamAccountName “TestUser7” –LogonWorkStations “Test”
Some of the available parameters for this CMDlet are listed below.
ChangePasswordAtLogon | Specifies the location of the user in the Active Directory. Its value can be in the following format.-Identity “CN=Username,CN=Users,DC=www,DC=doc,DC=com”
PasswordNeverExpires | Specifies whether the account password will never expire.
PasswordNotRequired | Specifies whether a password is required or not.
SamAccountName | Specifies the SAM Account name of the user.
LogonWorkstations | Specifies the workstations, on which the user can logon. Its values have to be provided in the following format.-LogonWorkstations “workstation1,workstation2.www.domain.com”
## Reset Password for AD Users
You can reset the password of a user with Set-ADAccountPassword CMDlet.
Set-ADAccountPassword –Identity “CN=TestUser7,CN=Users,DC=www,DC=DOC,DC=com” –SamAccountName “TestUser7” –LogonWorkStations “Test”
Some of the acceptable parameters for this CMDlet are listed below.
Identity | Specifies the location of the user in the Active Directory. Its value can be in the following format.-Identity “CN=Username,CN=Users,DC=www,DC=doc,DC=com”
OldPassword | Specifies the old password.
NewPassword | Specifies the new password.
Both OldPassword and NewPassword have to be provided as the Secure String, therefore, their values should be in the following format.
–NewPassword (ReadHost –AsSecureString “Message”)
–OldPassword (ReadHost –AsSecureString “Message”)
After executing the command, PowerShell will ask for the new password. Enter the new password and hit Enter key to apply the change.
## Removing a Active Directory User Account
You can remove a user account using the Remove-ADUser CMDlet.
Remove-ADUser –Identity “CN=Username,CN=Users,DC=doc,DC=com”
Pressing the Enter key will ask for confirmation to delete the user.
Press Y to confirm the action.
## Create an inetOrgPerson User
Most user objects in Active Directory have the class of user. But you can also create user objects with the class inetOrgPerson, which has user as a parent class. The inetOrgPerson class facilitates integration with certain applications and simplifies the migration of certain user objects into Active Directory.
To create an inetOrgPerson user account, simply include the -Type parameter and specify inetOrgPerson as its value:
New-ADUser -Name "Neal Gamby" -Path "OU=NBC,DC=LPDE4,DC=local" -GivenName "nEAL" -Surname " Gamby " -SamAccountName "Neal.Gamby " -AccountPassword (ConvertTo-SecureString -AsPlainText “webdir123R” -Force ) -ChangePasswordAtLogon $True -DisplayName "Neal Gamby" -Enabled $True -Type iNetOrgPerson
## Conclusion
To ensure security of your Active Directory it is important to keep track of user creation, modification and deletion activities. With native methods, it is very difficult to monitor these activities. Lepide Active Directory Auditor can help you to audit user creation, modification and deletion in real time with other important AD changes.
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
SharePoint
### How to Identify Overshared SharePoint Folders
### How to Identify Overshared SharePoint Sites
### How to See Who Accessed or Downloaded SharePoint Files

---

PAGE: How to Delegate Rights to Unlock Accounts in Active Directory
FILE: how-to-delegate-rights-to-unlock-account.html

# How to Delegate Rights to Unlock Accounts in Active Directory
## On this page
- Steps for Delegating the Unlock Account Rights
- How to Unlock a User’s Account
- How Lepide’s Free Tool Helps with Account Unlocks
Delegating rights to unlock accounts in Active Directory allows organizations to grant specific users or groups—such as help desk staff—the ability to unlock locked user accounts without requiring full administrative privileges. This supports the principle of least privilege, improves help desk efficiency, and reduces the burden on IT administrators when account lockout policies trigger.
### Quick Summary
- Edit the dssec.dat file to expose the lockoutTime attribute
- Open the Delegation of Control wizard in Active Directory Users and Computers
- Select the target user or group
- Choose “Create a custom task to delegate”
- Select User objects
- Enable Read lockoutTime and Write lockoutTime permissions
- Complete the wizard
### Prerequisites
Before starting, ensure you have: Administrative access to Active Directory Access to the dssec.dat file located at %windir%\System32\ Target Organizational Unit (OU) or domain identified for delegation
- Administrative access to Active Directory
- Access to the dssec.dat file located at %windir%\System32\
- Target Organizational Unit (OU) or domain identified for delegation
### Compatibility
This procedure applies to Windows Server 2016, 2019, and 2022. The dssec.dat file location and behavior remain consistent across these versions.
In this article, we will go through the steps needed to delegate account unlocks using “Active Directory Users and Computers” console. If you want to delegate account unlocks to a particular user or a group in Active Directory, you will first have to make the right visible in this console.
All the rights attribute that can be made visible in Active Directory Users and Computers are stored in the “%windir%\System32\dssec.dat” file. The rights’ attributes are grouped under headings surrounded by square brackets (for example, [user], [computer] etc.). The value filter for each attribute is:
Value | Meaning
0 | Read and Write is visible
1 | Write is visible
2 | Read is visible
7 | Attribute is hidden
To modify the filter, open dssec.dat file in Notepad. Under the [user] heading, find the lockoutTime attribute. Change the value of the filter to 0 (lockoutTime=0), by default the value is 7. Save the changes and close the file.
## Steps for Delegating the Unlock Account Rights
- Open “Active Directory Users and Computers”
- Right-click the Organizational Unit or domain in “Active Directory Users and Computers”. From the context menu, select “Delegate Control”
- “Delegation of Control” wizard opens up. Click Next on the Welcome dialog box to proceed
- Click “Add” to select the user/group to which the right will be assigned. Type the name of user or group you want to add and click “Check Names” button to verify it
This takes you back to the wizard. Click “Next” to go to the next page.
- In this step, you will have to choose the tasks. Select the 2nd radio button, Create a custom task to delegate, and click Next
- Select the 2nd option, which is Only the following objects in the folder. Select User objects in the list, and click Next
- Select the Property-specific checkbox and ensure that only this checkbox is selected
In the Permissions list, check both the Read lockoutTime and Write lockoutTime boxes, and click Next.
- On the Completing the Delegation of Control Wizard dialog box, click Finish to close the wizard
### Security Considerations
When delegating unlock rights, follow these best practices: Apply the principle of least privilege—grant only the permissions necessary for the task Use dedicated security groups rather than individual user accounts for delegation Avoid over-delegating permissions that could expose sensitive account attributes Regularly audit delegated permissions to ensure they remain appropriate
- Apply the principle of least privilege—grant only the permissions necessary for the task
- Use dedicated security groups rather than individual user accounts for delegation
- Avoid over-delegating permissions that could expose sensitive account attributes
- Regularly audit delegated permissions to ensure they remain appropriate
### Troubleshooting
lockoutTime permission not appearing in the wizard : This indicates the dssec.dat file wasn’t modified correctly. Verify that you changed the lockoutTime value to 0 under the [user] heading and saved the file.
Delegation not working : Check inheritance settings on the target OU. If inheritance is blocked, the delegated permissions may not apply to child objects.
## How to Unlock a User’s Account
To unlock a user’s account, first login to the system. Open Active Directory Users and Computers. Right-click on the User whose account you need unlocked and select Properties from the context menu. In the Properties window, click on the Account tab. Select the Unlock Account checkbox. Here you will find written that this account has been locked in this ADDC. Click Apply and OK to unlock the account.
## How Lepide’s Free Tool Helps with Account Unlocks
In this article, we have gone through the steps by which you can delegate the Account Read lockoutTime and Write lockoutTime right to a user or a group for a given domain or OU. As account policies are domain-specific, this account lockout policy will be implemented in the entire domain. However, this delegation will not affect rights or policies in other domains, even in the domains of the same forest or if this domain is a forest’s root.
Lepide Account Lockout Examiner (Free Tool) can help you to find locked accounts, their source and unlock them.
### Instant Account Lockout Detection
Continuously monitor your Active Directory to identify account lockouts as they happen, enabling faster troubleshooting.
### Remote Account Unlocking
Effortlessly restore access by unlocking locked user accounts directly through the tool’s interface.
### Password Reset Remotely
Conveniently change user passwords from within the tool, with options to enforce password policies.
### Investigate – Endpoint Credential Scanning
Examine endpoints for stored credentials like system services, mapped drives, and logon sessions that might trigger lockouts.
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
Group Policy
### How to Disable Control Panel using Group Policy
### How to Use Group Policy to Map Network Drives on Windows
### How to Audit Group Policy Changes Using Event Logs

---

PAGE: How to Track Who Deleted a GPO in Active Directory
FILE: how-to-detect-who-deleted-a-gpo-in-active-directory.html

# How to Track Who Deleted a GPO in Active Directory
## On this page
- Steps to Track Who Deleted a GPO using Native Auditing
- Monitoring GPO Deletion with Lepide Group Policy Auditor
Group Policy Objects (GPOs) are helpful when it comes to enabling access to shared resources and devices, allowing essential functions and establishing secure environments. If all your employees can use the internet, work with their data, log into their systems and use peripheral devices, it is because of the GPO. If a GPO is deleted without the knowledge of the admin, all these activities will be obstructed and the resulting increase in the vulnerability of your systems may lead to unauthorized access. Therefore, it is important to track all GPO modifications and deletions.
In this article, I will show you how to track who deleted a GPO using native methods.
## Steps to Track Who Deleted a GPO using Native Auditing
Perform the following steps:
### Step 1 – Edit a New or Existing Group Policy Object
- Open “Group Policy Management Console”.
- Create a new group policy object at the domain controller level and provide a name to it.
- Right-click on the policy and click “Edit”.
NOTE: You can also modify an existing Group Policy Object.
### Step 2 – Configure File System Auditing
- Go to “Computer Configuration” → “Policies” → “Windows Settings” → “Security Settings” → “Advanced Audit Policy Configuration” → “Audit Policies”.
- Select “Object Access” to list all its policies in the right pane.
- Right-click “Audit File System” and click “Properties” to access its properties.
- Select “Configure the following events” checkbox, and then select both “Success” and “Failures” checkboxes.
- Click “Apply” and “OK”.
### Step 3 – Configure Audit Handle Manipulation
- Select “Object Access”. All of its policies are listed in the right pane.
- Right-click on “Audit Handle Manipulation” in the right pane and click “Properties”.
- Select the “Configure the following audit events” checkbox.
- Select “Success” and “Failure”.
### Step 4 – Configure Directory Service Access Auditing
- Go to “Computer Configuration” → “Policies” → “Windows Settings” → “Security Settings” → “Local Policies” → “Audit Policy”. It lists all of its policies in the right panel.
- Right click on “Audit directory service access” in the right pane select “Properties”.
- Select “Define these policy settings” checkbox to enable it.
- Select “Success” and “Failure” checkboxes.
### Step 5 – Configure Event Log Policies
- Navigate to “Computer Configuration” → “Policies” → “Windows Settings” → “Security Settings” → “Event Log”. All of its policies are listed in the right panel.
- Right-click on “Maximum security log size” and select “Properties” from the context menu.
- Select “Define this policy setting” checkbox and set the value to 4000000 Kilobytes that is 4 GB.
- Now, right-click on “Retention method for security log” and select “Properties” from the context menu.
- Select “Define this policy setting” checkbox and select “Overwrite events as needed” option.
### Step 6 – Configure Auditing Entries Using ADSIEdit
- Open ADSI Edit by running “AdSIedit.msc” and connect to “Default naming context”.
- Expand its top node “DC=www,DC=domain,DC=com” node in the left pane.
- Expand “CN=System” and select “CN=Policies”.
- Right-click on it and select “Properties” from the context menu.
- Go to “Security” tab and click on “Advanced”.
- Navigate to “Auditing” Tab and Click “Add”. It shows “Select User” dialog box.
- Type “Everyone” in “Enter the object name to select” textbox.
- Click “Check Names” button. It validates the name.
- Click “OK” once done. It shows “Auditing Entry for Policies” window on the screen.
- Select “This object and all descendant objects” in the “Apply onto” drop-down menu.
- Check “Successful” box for “Delete groupPolicyContainer objects”.
- Click “OK and it takes you back to “Auditing” tab of “Advanced Security Settings for Policies” window.
- Click “Apply” and “OK”. It takes you back to “Security” tab of “CN=Policies Properties” window.
- Click “Apply” and “OK” again.
- Close “ADSI Edit”.
### Step 7 – Configure SYSVOL Folder Properties
- Navigate to the \\domainname\sysvol\domainfqdn. Here “domainname” can be replaced with the name of domain controller.
- Right-click “Policies” folder and select “Properties”.
- Select the “Security” tab and click “Advanced” button.
- Go to “Auditing” tab. Click “Edit” to edit auditing properties.
- Click “Add” to add a new principal for auditing.
- Type “Everyone” in the “Enter the object name to select” textbox.
- Click “Check Names” to validate the name.
- Click “OK” once done. It shows “Auditing Entry for Policies” window.
- Select “This folder, subfolders and files” in the “Apply onto” drop-down menu.
- Click “Successful” checkboxes for “Write attributes”, “Write extended attributes”, “Delete”, and “Delete subfolders and files”.
- Click “OK” to close this window. It takes you back to “Auditing Security Settings for Policies” window that now shows the newly selected entry.
- Click “Apply” and “OK”. It takes you back to “Auditing Security Settings for Policies”.
- Click “Apply” and “OK” again at “Policies Properties” window.
- Close the folder.
### Step 8 – Viewing GPO Deletion Event
After you have configured auditing for GPO deletions, you can look for the GPO deletion event (ID 5141) in the Event Viewer. The following image shows the GPO deletion event with all the necessary information.
However, using the Event Viewer to obtain information about every GPO deletion event is a laborious and time consume way of doing things. Lepide Group Policy Auditor provides an easy alternative for GPO delete auditing.
## Monitoring GPO Deletion with Lepide Group Policy Auditor
The following image shows the GPO deletion event as seen in Lepide Group Policy Auditor (part of Lepide Data Security Platform) . As you can see, the answers to the ‘who, what, when, and where’ questions, essential for auditing, have been given in one place and in an easy-to-read format.
### Conclusion
In this article, we have seen how to configure auditing for a GPO deletion event natively and how to view the event in the event viewer. We have also seen an easier alternative for monitoring GPO deletion events in Lepide’s Group Policy Auditing solution. Which method you go for will ultimately depend on the amount of resources and time you wish to devote to performing important tasks like this.
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
Group Policy
### How to Disable Control Panel using Group Policy
### How to Use Group Policy to Map Network Drives on Windows
### How to Audit Group Policy Changes Using Event Logs

---

PAGE: How to Disable Control Panel using Group Policy
FILE: how-to-disable-control-panel-using-group-policy.html

# How to Disable Control Panel using Group Policy
## On this page
- Steps to Disable Control Panel
- How Lepide can Help
Windows Control Panel allows you to modify settings so you can customize the look and functionality of Windows to suit your needs. However, in a business network, you may not want your users to be able to modify these settings. To restrict user access to items in the Control Panel, you can use Group Policy. With a Group Policy Object (GPO), you can block the entire control panel functionality or allow users to have access to specific items within the control panel.
In this guide, we will look at the native method of how to disable control panel using Group Policy.
## Steps to Disable Control Panel
The following steps explain how to create and link a new group policy and configure the settings that will disable Control Panel access.
### Step 1: Create and Link a new GPO
- Open the Group Policy Management Console
- In the Group Policy Management Console, browse to the OU, right click and select Create a GPO in this domain , and Link it here . Name the GPO and then link it to an OU
### Step 2: Configure GPO Settings
- On the GPO right click and select Edit
Browse to User Configuration, Policies, Administrative Templates, Control Panel . On the right-hand side, right-click the setting “ Prohibit access to control panel and PC settings ” and select Edit .
The Prohibit access to control panel and PC settings group policy setting moderates control panel access for users. The following options can be configured:
­Enabled : When you enable this setting, it prevents Control.exe and SystemSettings.exe, the program files for Control Panel and PC settings, from starting.
­Disabled : When disabled, users will have access to the control panel and all the items.
­Not Configured : It means the policy has no effect. The control panel is accessible to all users.
- Select Enabled to remove the Control Panel from the start screen and File Explorer for users. If users try to select a Control Panel item from the Properties item on a context menu, a message will appear explaining that a setting prevents the action.
- Click Apply and OK . Close the Group Policy Management Editor.
After the group policy object is configured, you will need to link the GPO to an OU if you haven’t already done so. You can also link it to the domain, but doing so will make the GPO applicable to every computer in the domain, so this is not advised. The best way is to choose a test OU, connect your GPO, and test the policy settings.
## How Lepide can Help
Group Policy Auditing tool , from the Lepide, will give you more visibility over the changes being made to your Group Policy Objects. Every change will be monitored and when a critical change is made, the administrator can receive a real-time alert and have the option to roll back unwanted changes to their previous state, allowing administrators to maintain a policy of least privilege and ensure the security policies of the organization remain intact.
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
Group Policy
### How to Use Group Policy to Map Network Drives on Windows
### How to Audit Group Policy Changes Using Event Logs
### How to Track Who Deleted a GPO in Active Directory

---

PAGE: How to Disable Inactive User Accounts Using PowerShell
FILE: how-to-disable-inactive-user-accounts-using-powershell.html

# How to Disable Inactive User Accounts Using PowerShell
## On this page
- Using PowerShell
- How Lepide Helps
It is essential to regularly review stale and inactive Active Directory (AD) user accounts to maintain security and eliminate any potential threats to your Active Directory environment.
Situations where user accounts become inactive might be when former employees still have active accounts long after leaving the company because nobody informed IT that their account was no longer required. Or, it may be the case that accounts may have been created for a particular purpose but were not deleted after the event. Whatever the cause of the existence of such accounts, monitoring them and having visibility over any inactive accounts will help to protect company data and mitigate the risk of a data breach.
In this article we will look at two ways to find inactive user accounts and then disable them. The first is the native method using PowerShell and the second is to look at using the Lepide Active Directory Cleaner which provides a straightforward approach to this and requires no knowledge of PowerShell scripting.
## Using PowerShell
The PowerShell module for Active Directory allows system administrators to run Active Directory queries and use the data output to generate reports.
To find inactive accounts with PowerShell you will need the Remote Server Administration Tools (RSAT) installed or run these commands on the domain controller.
To install the AD module for PowerShell:, log in as a local administrator, open a PowerShell prompt, type the code below and press ENTER:
Install-WindowsFeature RSAT-AD-PowerShell
### 1. How to Find Inactive Accounts in Active Directory
The Search-ADAccount cmdlet provides an easy way to query Active Directory for inactive user accounts:
Search-ADAccount –UsersOnly –AccountInactive
The above command lists all inactive accounts. To narrow down the results to a specific time range, you can add the –TimeSpanparameter to Search-ADAccount. In the example below, a variable defines the value for the –TimeSpan parameter, using the New-Timespan cmdlet to simplify the input:
$timespan = New-Timespan –Days 90 Search-ADAccount –UsersOnly –AccountInactive –TimeSpan $timespan
Alternatively, you can use the –DateTime parameter to return accounts that have been inactive since a given date. In the command that follows, accounts not active since October 1st 2025 are returned:
Search-ADAccount –UsersOnly –AccountInactive -DateTime ‘10/01/2025’
To get more user-friendly information about the accounts, pipe the results to the Get-ADUser cmdlet and then choose the columns to display in the output using Select:
Search-ADAccount –UsersOnly –AccountInactive | Get-ADuser -Properties Department,Title | Select Name,Department,Title,DistinguishedName
The results can also be sorted by a specified field, in this example by the LastLogOnDate attribute, which is derived from the LastLogonTimestamp and converted into a readable format:
Search-ADAccount –UsersOnly –AccountInactive | Get-ADuser -Properties Department,Title | Sort LastLogOnDate | Select Name,Department,Title,DistinguishedName
It’s worth noting that unlike the LastLogOn attribute, LastLogonTimestamp is synchronized between domain controllers, but can be 9 to 14 days out-of-date, so you should bear this in mind when processing your results.
Another way to simplify the output and count the number of inactive users is to pipe the results to the Measure cmdlet:
Search-ADAccount –UsersOnly –AccountInactive –TimeSpan $timespan | Measure
As with any other PowerShell cmdlets, the results can be piped to Out-GridView, or to a comma-delimited file so that the results can be imported into Excel.
### 2. How to Find Disable Inactive Accounts
Once you’ve got the set of results you’re looking for, all you need to do is pipe them to the Disable-ADAccount cmdlet as shown here to disable the accounts:
Search-ADAccount –UsersOnly –AccountInactive –TimeSpan $timespan | Disable-ADAccount
## How Lepide Helps
A simpler, more straightforward approach to disable inactive user accounts is to use the Lepide Data Security Platform. Lepide offers the Inactive User Reporter to find inactive accounts and the Active Directory Cleaner to disable the inactive accounts. These are explained below:
### The Lepide Inactive User Reporter Free Tool
The Lepide Inactive User Reporter is a freeware tool from Lepide. This solution will give you regular reports on stale accounts, helping you to identify and remove those that could be exploited by hackers or insiders. The steps to download and use this freeware tool are given below:
- Download the Freeware Inactive User Reporter
- Run the inactive-users.exe file and the dialog box shown below will be displayed
- Enter the Domain name , User Nam e and Password
- Click the button to Enumerate Domain Controllers
- Specify the Inactivity Period (Days)
- If required, check the box to Enable report to be sent via email
- If this option is checked, you will need to click Configure to configure the email settings and then click Save once done
- Click Scan Now and the report will be generated:
### The Active Directory Cleanup Tool
The Lepide Active Directory Cleanup Tool is part of the Lepide Data Security Platform and is designed to reduce risk from forgotten accounts. Routine cleaning of Active Directory is intricate and time consuming and the AD Cleaner included within the Lepide Solution provides the facility to automate and schedule Active Directory cleanup actions at regular intervals.
Once inactive user accounts have been identified, they can be safely remediated. This means they can be disabled, deleted, moved to an OU or the password can be reset and can be done on a schedule, so the cleanup becomes routine and straight forward.
An example of the active Directory Cleaner Settings is shown below. This shows how you can schedule and automate the tasks of setting a password, disabling, moving or deleting inactive accounts and maintain a clean and secured Active Directory.
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
Active Directory
### How to Monitor Privileged Active Directory Group Changes
### How to Change Account Lockout Policy in Active Directory
### How to Find Out Who Unlocked a User Account in AD

---

PAGE: How to Enable Active Directory Auditing: Step-by-Step Guide
FILE: how-to-enable-active-directory-security-auditing.html

# How to Enable Active Directory Auditing: Step-by-Step Guide
## On this page
- How to Enable Active Directory Auditing Using Group Policy
- Where Are Active Directory Audit Logs Stored?
- Limitations of Native Active Directory Auditing
- How Lepide Helps with Active Directory Auditing
- Frequently Asked Questions
To enable Active Directory auditing, create or edit a Group Policy Object (GPO) applied to your domain controllers and configure the required settings under Advanced Audit Policy Configuration . Enable the relevant subcategories for account management, authentication, logon activity, and directory service changes rather than enabling every audit policy. For detailed AD object change events, configure appropriate object-level auditing (SACLs). Finally, apply the GPO and use auditpol.exe to verify that the required audit policies are enabled.
Prerequisites
Before enabling Active Directory auditing, make sure:
- You have permissions to create or modify Group Policy Objects (GPOs).
- You have administrative access to the domain controllers.
- You are using a supported Windows Server version, such as Windows Server 2016, 2019, 2022, or 2025 .
## How to Enable Active Directory Auditing Using Group Policy
### Step 1: Create or Edit a GPO for Domain Controllers
Follow these steps to create and link a GPO for Active Directory auditing:
- Open Server Manager → Tools → Group Policy Management .
- Expand Forest → Domains → Your Domain .
- Locate the Domain Controllers OU.
- Right-click the Domain Controllers OU and select Create a GPO in this domain, and Link it here .
- Give the GPO a descriptive name, such as Active Directory Audit Policy .
- Right-click the GPO and select Edit .
You can also use an existing GPO that applies to your domain controllers. Using a dedicated GPO, however, can make the auditing configuration easier to identify and manage.
### Step 2: Configure the Required Advanced Audit Policies
In the Group Policy Management Editor, navigate to:
Computer Configuration → Policies → Windows Settings → Security Settings → Advanced Audit Policy Configuration → Audit Policies
Configure the audit subcategories required for the activities you want to monitor.
#### Account Logon
Under Account Logon , relevant subcategories include:
- Audit Credential Validation
- Audit Kerberos Authentication Service
- Audit Kerberos Service Ticket Operations
These subcategories can be used to audit domain authentication and credential-validation activity.
#### Account Management
Under Account Management , relevant subcategories include:
- Audit User Account Management – records user account creation, deletion, modification, password changes and resets, lockouts, and related activities.
- Audit Security Group Management – records security group and group membership changes.
- Audit Computer Account Management – records computer account creation, modification, and deletion.
#### DS Access
Under DS Access , relevant subcategories include:
- Audit Directory Service Changes – records changes to Active Directory objects. Enable Success auditing when you need to track object changes.
- Audit Directory Service Access – records access to AD objects when the activity matches auditing entries configured on those objects.
Directory Service Changes auditing can generate events such as:
- 5136 – A directory service object was modified
- 5137 – A directory service object was created
- 5138 – A directory service object was undeleted
- 5139 – A directory service object was moved
- 5141 – A directory service object was deleted
Directory Service Access auditing can generate Event ID 4662 and may produce a large volume of events, so enable it only when required.
#### Logon/Logoff
Under Logon/Logoff , configure the required subcategories, such as Audit Logon , according to the activities you need to monitor.
Audit Logon can generate:
- 4624 – An account was successfully logged on
- 4625 – An account failed to log on
To configure any required audit subcategory:
- Double-click the subcategory.
- Select Configure the following audit events .
- Enable Success, Failure , or both according to your monitoring requirements.
- Click Apply → OK .
Do not enable Success and Failure for every available audit subcategory by default. Configure only the auditing required for the activities you need to monitor.
### Step 3: Configure Object-Level Auditing
For detailed auditing of changes to specific Active Directory objects, appropriate auditing entries may also need to be configured on the objects or containers you want to monitor. These auditing entries are stored in the object’s System Access Control List (SACL) .
To configure object-level auditing:
- Open Active Directory Users and Computers .
- Select View → Advanced Features .
- Locate the object or Organizational Unit (OU) that you want to audit.
- Right-click it and select Properties .
- Select Security → Advanced → Auditing .
- Click Add , and then click Select a principal .
- Select the user or group whose activity you want to audit.
- Select the appropriate audit type, scope, and permissions.
- Click OK to save the auditing entry.
Avoid auditing every permission unless required, as broad object-level auditing can generate a large number of Security events.
Note : Enabling Audit Directory Service Changes alone does not necessarily generate detailed change events for every AD object. The appropriate SACL must be configured, and the activity must match the auditing entry.
### Step 4: Configure the Advanced Audit Policy Override
Windows includes both basic category-level audit policies and the more granular Advanced Audit Policy subcategories. To prevent the basic audit policy settings from overriding the Advanced Audit Policy settings configured above, enable the audit policy override setting.
In the same GPO, navigate to:
Computer Configuration → Policies → Windows Settings → Security Settings → Local Policies → Security Options
Locate:
Audit: Force audit policy subcategory settings (Windows Vista or later) to override audit policy category settings
Then:
- Double-click the policy.
- Select Define this policy setting .
- Select Enabled .
This helps prevent legacy category-level audit settings from overriding the Advanced Audit Policy subcategories.
### Step 5: Apply the Group Policy
After configuring the required audit settings, allow Group Policy to refresh normally or force an update for testing.
Open Command Prompt as an administrator on a domain controller and run:
gpupdate /force
Wait for Group Policy processing to complete.
### Step 6: Verify That Active Directory Auditing Is Enabled
After applying the GPO, verify the effective audit policy configuration on a domain controller.
Open Command Prompt as an administrator and run:
auditpol.exe /get /category:*
This displays the effective audit policy configuration.
To check a specific subcategory, such as Directory Service Changes, run:
auditpol.exe /get /subcategory:"Directory Service Changes"
Confirm that the subcategory shows the expected auditing setting, such as: Directory Service Changes Success
If the expected setting does not appear, verify that the GPO is linked to the correct OU and has been successfully applied to the domain controller.
## Where Are Active Directory Audit Logs Stored?
After auditing is enabled, relevant events are recorded in the Security logs on domain controllers.
To access them, open:
Event Viewer → Windows Logs → Security
You can filter the Security log using the Event IDs associated with the activities you need to investigate.
For detailed instructions on finding and interpreting these events, see How to Track Changes in Active Directory .
## Limitations of Native Active Directory Auditing
Native Active Directory auditing provides detailed information about security activity, but it has some limitations:
- Manual configuration: Audit policies and object-level auditing must be configured correctly.
- High event volume: Broad auditing can generate a large number of Security events.
- Distributed logs: Events may be stored across multiple domain controllers.
- Manual analysis: Administrators may need to filter and correlate multiple events during investigations.
- Retention depends on configuration: Security log size and retention settings determine how long events remain available.
- Limited reporting and alerting: Centralized reporting and real-time alerting require additional configuration or tools.
## How Lepide Helps with Active Directory Auditing
Lepide’s Active Directory auditing solution has many features to help you track and monitor changes being made to your Active Directory environment. It can audit following activities:
- Object creation, deletion and modifications
- Permission changes
- Security Settings
- Privileged User activities
- Track and Troubleshoot Account Lockouts
- Failed and Successful Logon/Logoff activities
- and more…
Lepide gives you complete visibility over the risks to your Active Directory security so that you can address potential vulnerabilities.
With pre-defined, compliance-ready reports, real time alerts and advanced anomaly spotting, you can identify unwanted or unauthorized changes to configurations and permissions. You can also generate real time threat response models to remediate the threats, fast.
Lepide Active Directory auditing solution allows you to simplify access rights by showing you who has privileged access and how they got it. You can also monitor often exploited attack paths by keeping track of logon/logoff activity, password resets, account lockouts and more.
## Frequently Asked Questions
Enable Audit Directory Service Changes under: Advanced Audit Policy Configuration → Audit Policies → DS Access Appropriate object-level auditing (SACLs) may also be required for detailed events.
No. Configure only the audit subcategories and Success/Failure settings required for the activities you need to monitor. Enabling unnecessary auditing can generate excessive Security events.
Run: auditpol.exe /get /category:* on a domain controller to view the effective audit policy configuration. You can also check an individual subcategory, for example: auditpol.exe /get /subcategory:”Directory Service Changes”
Relevant audit events are recorded in the Security logs on domain controllers. You can access them through: Event Viewer → Windows Logs → Security
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
SQL
### How to Enable SQL Server Auditing and View Audit Logs
Active Directory
### How to Monitor Privileged Active Directory Group Changes
### How to Change Account Lockout Policy in Active Directory

---

PAGE: How to Enable Mailbox Auditing in Office 365 (Exchange Online)
FILE: how-to-enable-mailbox-auditing-of-exchange-online.html

# How to Enable Mailbox Auditing in Office 365 (Exchange Online)
## On this page
- Steps to Enable Mailbox Auditing for Exchange Online (Office 365)
- Using Lepide Exchange Online (Office 365) Auditor to Audit Mailbox Access and Changes
In many organizations across the world, Office 365 (Exchange Online) has replaced on-premise and hosted Exchange Servers as the backbone of communication. Whether it is for regulatory compliance or for tracking unauthorized configuration changes in Office 365, enabling mailbox auditing is very important. Even though the process is complex, this guide should help enable Office 365 auditing natively via Windows PowerShell. If the process proves to be too challenging or trying, we’ve also introduced Lepide Exchange Online Auditor – an easy way to audit Exchange Online so that you can see the difference.
## Steps to Enable Mailbox Auditing for Exchange Online (Office 365)
It is a three-step process to enable auditing:
### Step 1- Connect to Exchange Online using Windows PowerShell
Launch Windows PowerShell on your computer as an administrator, and run the following command to connect to Exchange Online (Office 365)
$UserCredential = Get-Credential
The dialog box requesting for credentials of Office 365 appears on the screen. Enter username and password of a Global Admin Account of Office 365, and click OK.
Figure 1: Windows PowerShell Credential Request Window
Execute the following command
$Session = New-PSSession –ConfigurationName Microsoft.Exchange –ConnectionUri https://outlook.office365.com/powershell-liveid/ -Credential $UserCredential –Authentication Basic –AllowRedirection
Figure 2: Windows PowerShell Command
Next, execute the following command
Import-PSSession $Session
Execute the following command to confirm that you have connected to Exchange Online organization, and to get a list of all the mailboxes in your organization.
Get-Mailbox
Figure 3: List of all Office 365 mailboxes
### Step 2 – Enable Office 365 User Mailbox Auditing
After you have connected to your Exchange Online, the next step is to enable mailbox audit logging for a particular mailbox, or for all the mailboxes in your organization.
This example enables mailbox audit logging for user Lahuara1’s mailbox.
Set-Mailbox -Identity "Lahuara1" -AuditEnabled $true
Use the following command to enable mailbox audit logging for all the user mailboxes in your organization.
Get-Mailbox -ResultSize Unlimited -Filter {RecipientTypeDetails -eq "UserMailbox"} | Set-Mailbox -AuditEnabled $true
### Step 3- Confirm Whether the Audit Has been Enabled or Not
To confirm whether you have successfully enabled the audit or not, you have to run the “Get-Mailbox” command. AuditEnabled property’s “True” value confirms that you have successfully enabled mailbox audit logging.
Get-mailbox | select UserPrincipalName, auditenabled, AuditDelegate, AuditAdmin
Figure 4: Office 365 mailboxes with audit enabled
### Issue with Native Auditing
Sometimes users can find it difficult to enable auditing for Exchange Online mailboxes via PowerShell, especially when encountered with an error that needs to be overcome. Pre-defined reports are also not available in the native auditing method, which can make it difficult to focus on a particular object or operation. You do not have dedicated reports that can be generated in real-time to track permissions, role, mail contact, groups, public folders, remote domain and unified messaging.
So, what are your options?
## Using Lepide Exchange Online (Office 365) Auditor to Audit Mailbox Access and Changes
Lepide Exchange Online Auditor (part of Lepide Data Security Platform) provides you a complete visibility of what is happening in your Exchange Online environment. With more than 35 pre-defined reports, you can track all changes made to particular objects and create a long audit trail. These reports can be customized using advanced filtration, search, sorting, grouping by and other functions and can be saved as CSV, PDF, or MHT files on the disk.
You can apply real-time or threshold-based alerts that can be sent as emails to recipients, updates to LiveFeed reports at the console’s Radar Tab and as push-notifications to Lepide Mobile App. You can schedule the delivery of audit reports to be sent through email or by saving as files on the shared locations.
Following is a screenshot of “All Modifications in Exchange Online” report.
Figure 5: All modifications in Exchange Online report
Lepide’s Exchange Online auditing solution makes auditing easier and faster.
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
Exchange Server
### How to Track Permission Changes on Exchange Server Mailboxes
### How to Track Exchange Server Shared Mailboxes Access using EAC
### How to Track Changes Made by Exchange Administrators

---

PAGE: How to Enable SQL Server Auditing and View Audit Logs
FILE: how-to-enable-sql-server-auditing-and-view-audit-logs.html

# How to Enable SQL Server Auditing and View Audit Logs
## On this page
- What is SQL Server Auditing?
- SQL Server Auditing Features
- How to Enable SQL Server Auditing
- How to Create a Server Audit Object
- How to Create a Database Audit Object
- How to View SQL Audit Logs
- How Lepide Auditor Helps Audit SQL Server
- Key Takeaways
- Frequently Asked Questions
Auditing SQL Server is an essential task for identifying security issues and data breaches and ensuring that the integrity and confidentiality of critical data is maintained. In addition, auditing SQL Server is a compliance requirement for many regulations including PCI DSS and HIPAA.
Applies to : SQL Server 2008 R2 and later versions. Some features, such as Common Criteria compliance, require Enterprise edition.
## What is SQL Server Auditing?
SQL Server Auditing is the process of tracking, recording, and reviewing events that occur within a SQL Server database engine to detect security issues, ensure compliance, and maintain data integrity.
It lets you create server audits containing server audit events and database audits for database level events. Server audit specifications track server-level events (such as logins and configuration changes), while database audit specifications track events within a specific database (such as table modifications).
There are several levels of auditing for SQL Server, depending on government or standards requirements for your installation. SQL Server Audit provides the tools and processes you need to enable, store, and view audits on various server and database objects. The result of the SQL Server Audit report is stored in event logs or files which can be reviewed as required to detect potential threats and vulnerabilities.
## SQL Server Auditing Features
The first step is to determine what you want to audit based on the needs of your organization. For example, you might want to audit user logins, server configuration, schema changes and data modifications. After this, you have to choose which security auditing features to use. Useful features include the following:
Feature | Description
C2 Auditing | A legacy auditing mode that records detailed security events including who triggered events, database names, server names, event types, and outcomes
Common Criteria compliance | An international security standard that enables residual information protection, login statistics viewing, and table-level DENY precedence over column-level GRANT
Login Auditing | Monitors SQL Server login activities and writes both failed and successful logins to an error log
SQL Server Audit | The modern, flexible auditing framework for creating customized server and database audit specifications
SQL Trace | An event-driven monitoring tool that captures user activity
Extended Events | A lightweight performance monitoring system for tracking SQL Server events
Change Data Capture | Records all insert, update, and delete activities in server tables
DML, DDL, and Logon Triggers | Used for auditing and regulating database operations
Any one or a combination of the above features can be chosen based on the requirements of your organization.
Among these, C2 auditing and Common Criteria compliance are the most widely used international standards for SQL auditing.
C2 Auditing is a legacy security auditing mode (now deprecated in favor of Common Criteria) that records information beyond SQL servers. For example, it would include who triggered the event and in which database, the server name, the event type, and the outcome of the event.
Common Criteria compliance is an international computer security certification standard (ISO/IEC 15408) that enables Residual Information Protection (RIP)—a security feature that overwrites memory allocations with a pattern of bits before they are used by a new resource—the ability to view login statistics, and the table-level DENY taking precedence over the column-level GRANT.
Login Auditing monitors the SQL Server login activities and writes both failed and successful logins to an error log. SQL Trace is an event-driven monitoring tool that captures user activity. Change data capture records all the insert, update, and delete activities in the server table. DML, DDL, and Logon Triggers are used for auditing and regulating database operations.
## How to Enable SQL Server Auditing
### Prerequisites
Before enabling SQL Server auditing, ensure you have:
- Permissions : CONTROL SERVER or ALTER ANY SERVER AUDIT permission
- SQL Server Edition : Any edition supports basic auditing; Enterprise edition required for Common Criteria compliance
- Disk Space : Sufficient storage for audit log files (each file can reach 200 MB)
- Access : SQL Server Management Studio (SSMS) installed and ability to connect to the database engine
### Steps to Enable Auditing
- Open the SQL Server Management Studio.
- Connect to the database engine for which you want to enable C2 auditing. In the Connect to Server dialog box, make sure that Server Type is set to Database Engine and then click Connect .
- In the Object Explorer panel, right-click your SQL Server instance and select Properties .
- In the Server Properties window, click Security under Select a Page.
- On the Security page, you can configure login monitoring. By default, only failed logins are recorded but you can choose to audit Successful logins only , or Both failed and successful logins.
- Check Enable C2 audit tracing under Options.
- If you want to enable C2 Common Criteria Compliance auditing, check the Enable Common Criteria compliance option.
Note
Common Criteria (CC) Compliance is a flexible standard that can be implemented with different Evaluation Assurance Levels (EALs)—a numerical rating (1-7) indicating the depth and rigor of the security evaluation, with higher numbers representing more thorough verification. When you check Enable Common Criteria compliance in SQL Server, you are enabling CC Compliance EAL1. It is possible to configure SQL Server manually for EAL4+.
Enabling CC Compliance changes SQL Server behavior. For example, the table-level DENY permissions will take precedence over column-level GRANT, and both successful and failed logins will be audited. In addition, Residual Information Protection (RIP) is enabled, which overwrites memory allocations with a pattern of bits before they are used by a new resource.
- Click OK .
- Based on the selected options, you might be prompted to restart SQL Server. If you get a message to restart, click OK in the warning dialog. If you have enabled C2 Common Criteria Compliance, reboot the server. Otherwise, right-click your SQL Server instance in Object Explorer again and select Restart from the menu. In the warning dialog, click Yes to confirm that you want to restart SQL Server.
## How to Create a Server Audit Object
The following steps explain how to create a server-level SQL Server audit object:
- From the SQL Server Management Studio, in the Object Explorer panel on the left, expand Security .
- Right-click Audits and select New Audit . This will create a new SQL Server Audit object for server-level auditing.
- In the Create Audit window, give the audit settings a name in the Audit name
- Specify what should happen if SQL Server auditing fails using the On Audit Log Failure. You can choose Continue or choose to shut down the server. If you select Fail operation, database operations that are not audited will continue to work.
- In the Audit destination dropdown menu, you can choose to write the SQL audit trail to a file or to audit events in the Windows Security log or Application event log. If you choose a file, you must specify a path for the file.
- You will now find the new audit configuration in Object Explorer below Audits. Right-click the new audit configuration and select Enable Audit from the menu.
- Click Close in the Enable Audit dialog.
## How to Create a Database Audit Object
To create a SQL Server audit object for database-level auditing, you need to have created at least one server-level audit object first.
- Expand Databases in Object Explorer and expand the database on which you want to configure auditing.
- Expand the Security folder, right click Database Audit Specifications and select New Database Audit Specification from the menu.
- Under the Actions section of the dialog box, use the dropdown menus to configure one or more audit action types, selecting the statements you want to audit (for example DELETE or INSERT), the object class on which the action is performed, and so on.
- When finished, click OK and then enable the audit object by right-clicking it and selecting Enable Database Audit Specification .
## How to View SQL Audit Logs
C2 Audit SQL Server audit logs are stored in the default data directory of the SQL Server instance. Each log file can be a maximum of 200 megabytes and a new file is automatically created when the limit is reached.
A native solution that is recommended to view SQL Server audit logs is called Log File Viewer. To use it, do the following:
- In SQL Server Management Studio, under the Object Explorer panel, expand Security. Right-click the audit object that you want to view and select View Audit Logs .
- In the Log File Viewer, the logs will be displayed on the right side. Regardless of whether the logs are written to a file or to the Windows Event Log, Log File Viewer will display the logs.
- At the top of Log File Viewer, you can click Filter to customize which log entries are displayed. SQL Server file logs are saved in .sqlaudit format and are not readable, so Log File Explorer allows you to click Export to save logs to a comma-delimited .log file format.
## How Lepide Auditor Helps Audit SQL Server
The Lepide SQL Server Auditor provides you with a simple means of seeing who, what, where and when changes are made to your SQL servers and automatically sends you real-time or threshold-based alerts and detailed reports when needed. It even helps you keep track of the overall health of your SQL Servers.
### To Enable SQL Server Auditing using the Lepide Solution
The native way to enable auditing is time consuming as it involves several steps as described previously in this article. Enabling SQL server auditing using the Lepide Solution is a very straightforward one step process:
- From the settings screen, under Actions select Start Audit :
SQL Server auditing will now be enabled
With the Lepide Solution implemented into your organization, all aspects of SQL server can be audited with ease. All changes made to the configuration of SQL users, permissions, logins, triggers, databases, and other SQL elements are audited. The raw logs are aggregated into meaningful audit data, saved long-term in a SQL Server database, and displayed in predefined audit reports. You can customize these reports to create a long audit-trail to understand how a change was made and to track a specific critical change.
### Lepide SQL Server Reports
Here are two examples of SQL Server Reports from the Lepide SQL Server Auditor. This first is the All Database Object Modification Report and the second is the All Server Object Modification Report.
The information these reports show includes Who made a change, When it was made, the specific Operation carried out and Where from.
The reports can be filtered, grouped, saved and exported.
## Key Takeaways
- SQL Server Auditing is the process of tracking and recording database engine events to detect security issues, ensure compliance, and maintain data integrity.
- Three main auditing methods are available: C2 Auditing (legacy), Common Criteria compliance (modern standard), and SQL Server Audit (flexible, customizable framework).
- Server audit specifications track server-level events, while database audit specifications track events within specific databases.
- Audit logs can be stored in files, Windows Security log, or Application event log, and viewed using the built-in Log File Viewer.
- Third-party solutions like Lepide SQL Server Auditor can simplify the auditing process with one-click setup and pre-built reports.
## Frequently Asked Questions
SQL Server audit logs can be stored in three locations: a file path you specify (saved as .sqlaudit files in the default data directory), the Windows Security log, or the Windows Application event log. The storage location is configured when creating the audit object.
C2 Auditing is a legacy (now deprecated) auditing mode that records detailed security events. Common Criteria compliance is the modern international security standard (ISO/IEC 15408) that provides additional security features including Residual Information Protection (RIP), login statistics, and stricter permission handling. Microsoft recommends using Common Criteria compliance instead of C2 Auditing.
Open the Log File Viewer by right-clicking your audit object and selecting View Audit Logs. In the Log File Viewer, click the Export button at the top to save the logs to a comma-delimited .log file format that can be opened in Excel or other applications.
You need CONTROL SERVER or ALTER ANY SERVER AUDIT permission to create and manage server audits. For database audit specifications, you need ALTER ANY DATABASE AUDIT permission on the database.
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
SQL
### How to Get User Permissions in SQL Server
### How to Track Login Password Changes in SQL Server
### How to View SQL Server Database File Locations

---

PAGE: PowerShell to Find a File and Check If File Exists
FILE: how-to-find-a-file-and-check-if-it-exists-with-powershell.html

# PowerShell to Find a File and Check If File Exists
## On this page
- How to Use PowerShell
- How Lepide Helps
Having visibility over files containing sensitive data is essential to ensure that security and compliance regulations are maintained.
Files that might contain sensitive data often need to be searched for and moved to a secure location. This can be done manually using Windows Explorer, but it is time consuming so is used primarily when you need to secure a single file.
To check multiple files in a more efficient manner, you can use PowerShell. However, a PowerShell script for moving files will terminate with an error if the path is invalid, so before you run it, you need to thoroughly check whether the files and folders exist.
Instead of spending time writing and running scripts, a more straightforward solution is to use the Lepide Data Security Platform where you can open prebuilt reports that show where your sensitive data is stored.
In this article we will explore both the native method for locating files with sensitive data, and a more straightforward method using the Lepide Data Security Platform.
## How to Use PowerShell
Please follow below steps:
- Open the PowerShell ISE
- Run a script similar to the following, which will return all files in the Accounting folder whose filename includes the string ‘payroll’:
$filename = '*payroll*.*'#you can use wildcards here for name and extension $searchinfolder = '\\pdc\Shared\Accounting*' Get-ChildItem -Path $searchinfolder -Filter $filename -Recurse | %{$_.FullName}
The results will show all matching files.
Once you have a list of files that might contain sensitive data, you might want to move them to a secure location. However, your processing script will terminate with an error if the file path is invalid, so before running it, you should first check for the existence of the file or folder. The following PowerShell commands will help:
Using ‘Get-Item’ to check if a file exists — You can use the Get-Item cmdlet in PowerShell to find a file by name. If the specified item path does not exist, the script will throw an error. Below is a PowerShell script that checks whether the file “Payroll 2022 – 2023.xlsx” exists using the Get-Item cmdlet. If the file exists, the script provides the file details; if not, it will display a message saying the file does not exist.
$file="C:\Shared\Accounting\Payroll 2022 - 2023.xlsx" if (Test-Path$file) { $item=Get-Item$file Write-Host"The file exists. Details:" $item } else { Write-Host"The file does not exist." }
Using ‘Get-ChildItem’ to check if a file exists — The Get-ChildItem cmdlet is typically used to retrieve a list of items in a specified location, but it can also be used to check for the existence of a specific file. The script below attempts to retrieve the file “Payment_2021.rtf”. If the file exists, the script will return the file details and a success message; otherwise, no output will be returned by Get-ChildItem and the write host cmdlet will display the message “The file does not exist.”
$file="C:\Shared\Accounting\payment_2021.rtf" $items=Get-ChildItem$file if ($items) { Write-Host"The file exists." } else { Write-Host"The file does not exist." }
Using ‘Test-Path’ to check if a file exists — You can use the Test-Path cmdlet to check whether a specific file or folder exists. It returns True if the file or folder exists and False if it does not. For example, to check whether the “Payroll 2022 – 2023” file exists, run the following script:
Test-Path-Path'C:\Shared\Accounting\Payroll 2022 - 2023.xlsx'
To determine whether there are any files in C:\Shared\Accounting\ that have the .xlsx extension, run following Test-Path cmdlet:
Test-Path-Path"C:\Shared\Accounting\*"-Include*.xlsx
You can also use Test-Path to check whether a path is a file or a directory. Add the ‑PathType with “leaf” as its value, and the cmdlet will return “true” if the path is a file.
Test-path -Path "C:\Temp\Temp*" -pathtype leaf
To validate the network path of a shared folder on a remote computer, use this cmdlet:
Test-Path -Path \\FileServer\Backup
## How Lepide Helps
As you can see, this native way to find files with sensitive data is both time consuming and complex. A more straightforward solution to this is to use the Lepide Data Security Platform .
The Lepide’s data classification software overcomes the complexity of the native method by providing a straightforward way to identify all sensitive data by setting up Data Classification and using the Classified Files Report which is shown below:
To run this report:
- Select Lepide Identify, Reports and from this screen, expand File Server Reports
- Select Classified Files
- Select Generate Report
- The report is generated and can be filtered, sorted and exported to CSV and PDF format
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
File Server
### How Can I See Who Accessed or Modified a File or Folder in Windows?
### Find Who has Access to What Data on Windows File Server
### Find Users Who Have Direct Permissions on File Shares

---

PAGE: How to Find Admin Users in Microsoft 365
FILE: how-to-find-admin-users-in-microsoft-365.html

# How to Find Admin Users in Microsoft 365
## On this page
- How Get List of Admin Users using Microsoft 365 Admin Center
- How Lepide Helps
Users who have administrative privileges are the most important users within your organization, but they also represent the biggest risk to your data security.
Administrative rights are essential to the efficient running of any IT system as they enable trusted users to perform essential tasks needed to do their job. The flip side of this, however, is that admin rights provide the user with the ‘keys to the kingdom’ and therefore present a huge risk to the security of an organization’s data. An attacker who infiltrates a business with access to these rights could do significant harm.
For this reason, particularly in today’s world of ever-increasing cyber risk, it is imperative to limit the number of user accounts with administrative privileges to the bare minimum.
The Principle of Least Privilege (PoLP) is an information security concept in which a user is given the minimum levels of access needed to perform their job functions. Applying this principle is a highly effective way to greatly reduce the chance of an attack within an organization.
To be able to do this, however, it is essential for organizations to have visibility over the complete list of users who have administrative privileges in Active Directory. But as organizations grow, and Active Directory structures evolve, being able to see and understand the complete list of Active Directory users with administrative privileges can become a complex and time-consuming task.
In this guide, we will look at two ways to see all users with admin privileges. The first is the native way using the Microsoft 365 Admin Center and the second is a more straightforward method using the Lepide Data Security Platform.
## How Get List of Admin Users using Microsoft 365 Admin Center
Please follow below steps:
- Go to the Microsoft 365 Admin Center
This will display a list of all active users
A list of all User Admins will be displayed.
## How Lepide Helps
A more straightforward method is to use the Azure Users with Administrative Privileges Report included within the Lepide Trust (a part of Lepide Data Security Platform ). This report includes information such as User Name, which group they are a Member Of, their Role, Department and Status.
To run the report:
- Select Lepide Trust
- Expand Risk Analysis from the list of reports to the left of the screen
- Select Azure Users with Administrative Privileges Report
- Select Generate Report
- The report can be filtered, sorted and exported to CSV and PDF formats
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
Microsoft 365
### How to Monitor Mailbox, Teams, and OneDrive Activity
### How to Track Permission and Configuration Changes in Microsoft 365
### How to Audit User Activities Across Microsoft 365

---

PAGE: How to Find Azure AD Sign-in Logs Using PowerShell
FILE: how-to-find-azure-ad-sign-in-logs-using-powershell.html

# How to Find Azure AD Sign-in Logs Using PowerShell
## On this page
- Why is it Important to check Azure AD Sign-In Logs?
- How to use PowerShell to Find Azure AD Sign-in Logs?
- How Lepide Helps
PowerShell has evolved into an indispensable administrative tool over the past decade, providing IT professionals with powerful command-line capabilities for managing Windows, macOS, and Linux environments. One particularly valuable application is its ability to retrieve and analyze Azure AD sign-in logs, giving administrators visibility into user authentication activities across their organization. This guide walks through the complete process of accessing, filtering, and analyzing these sign-in logs using PowerShell’s scripting capabilities.
## Why is it Important to check Azure AD Sign-In Logs?
Organizations should prioritize Azure AD sign-in log monitoring for several important reasons:
- Quickly identify suspicious login attempts, potential credential theft, and unauthorized access.
- Satisfy compliance frameworks that require comprehensive access tracking and documentation.
- Quickly diagnose and fix user login issues by examining failed authentication attempts.
- Build accurate timelines during incident response by analyzing historical access patterns.
- Spot compromised accounts by identifying unusual login locations, times, or patterns.
## How to use PowerShell to Find Azure AD Sign-in Logs?
### Prerequisites
Before you begin, ensure you have the following:
- The AzureAD and AzureADPreview modules are installed.
- The necessary permissions to access Azure AD sign-in logs.
### Step-by-Step Guide to Use PowerShell
- Open PowerShell as an administrator.
- Run the following command to install the AzureADPreview module: Install-Module AzureADPreview -AllowClobber
- Connect to your Azure AD tenant by running the following command: AzureADPreview\Connect-AzureAD
- Use the Get-AzureADAuditSignInLogs cmdlet to fetch sign-in logs for the past 45 days: $startDate = (Get-Date).AddDays(-45).ToString("yyyy-MM-ddTHH:mm:ssZ") Get-AzureADAuditSignInLogs -Filter "createdDateTime ge $startDate"
$startDate = (Get-Date).AddDays(-45).ToString("yyyy-MM-ddTHH:mm:ssZ") Get-AzureADAuditSignInLogs -Filter "createdDateTime ge $startDate"
- To filter sign-in logs by a specific user, use the userPrincipalName or userDisplayName attribute: Get-AzureADAuditSignInLogs -Filter "userPrincipalName eq 'user@domain.com'"
- To filter sign-in logs by a specific application, use the appDisplayName attribute: Get-AzureADAuditSignInLogs -Filter "appDisplayName eq 'Application Name'"
- To retrieve only successful sign-in logs (errorCode eq 0) Get-AzureADAuditSignInLogs -Filter "status/errorCode eq 0" -All $true
- To retrieve only failed sign-in logs (errorCode ne 0) Get-AzureADAuditSignInLogs -Filter "status/errorCode ne 0" -All $true
- To export all sign-in logs to a CSV file Get-AzureADAuditSignInLogs -All $true | Export-CSV "C:\AzureADAuditSignInLogs.csv" -NoTypeInformation -Encoding UTF8
Get-AzureADAuditSignInLogs -All $true | Export-CSV "C:\AzureADAuditSignInLogs.csv" -NoTypeInformation -Encoding UTF8
- You can use Windows Task Scheduler to run your PowerShell script at a specific time of day or week. Here is an example script that gets today’s sign-in logs and exports them to a CSV file: # Connect to Azure AD Connect-AzureAD # Get today's date $today = Get-Date # Fetch sign-in logs $signInLogs = Get-AzureADAuditSignInLogs -Filter "createdDateTime ge $today" # Export logs to CSV $signInLogs | Export-Csv -Path "C:\Path\To\Export\SignInLogs.csv" -NoTypeInformation
# Connect to Azure AD Connect-AzureAD # Get today's date $today = Get-Date # Fetch sign-in logs $signInLogs = Get-AzureADAuditSignInLogs -Filter "createdDateTime ge $today" # Export logs to CSV $signInLogs | Export-Csv -Path "C:\Path\To\Export\SignInLogs.csv" -NoTypeInformation
## How Lepide Helps
Lepide Auditor for Azure AD simplifies Azure AD sign-in log monitoring by providing real-time visibility into user authentication activities across your environment. It automatically captures and consolidates sign-in events, including successful and failed logins, enabling you to quickly spot suspicious behavior such as unusual login times or locations. This proactive monitoring helps prevent security breaches and supports faster incident response.
The tool offers detailed, easy-to-understand reports that show who logged in, when, and from where, giving you clear insights without the complexity of manual PowerShell scripting. These reports can be scheduled or generated on demand, making compliance audits and security reviews more efficient.
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
File Server
### Find Users Who Have Direct Permissions on File Shares
### PowerShell to Find a File and Check If File Exists
### How to View or Check Netapp Logs

---

PAGE: Find Source of Failed Logon Attempts in Active Directory
FILE: how-to-find-failed-logon-attempts-source-in-active-directory.html

# Find Source of Failed Logon Attempts in Active Directory
## On this page
- Step 1. Enable Auditing for Logon Failure
- Step 2. Search Event ID 4625 to Find Failed Logon Attempts Source
- How Lepide Auditor Can Help
Having visibility over user activity in your critical systems is a crucial part of identifying potential suspicious behavior which may lead to security breaches. Tracking user activity provides the necessary information to spot malicious activity and stop an organization falling victim to a potential cyberattack.
The auditing of logon events in Active Directory (AD) is a mandatory task to help with the detection of malicious activity. Any anomaly in the audit report will help to detect security risks in multiple ways; for example, an employee’s account becoming locked out after multiple logon failures is a potential threat to a company’s data security.
A login failure could just be an employee who has forgotten their credentials. However, in a different scenario, it could be a hacker trying to enter the network through an employee’s legitimate account. So, any failed login attempt needs to be monitored to mitigate any security risk.
Logon activity can be monitored using native Active Directory auditing tools, but it is a time consuming and often complex task. The Lepide Auditor for Active Directory overcomes the limitations of native auditing by giving you the visibility you need to detect and react to insider threats quickly and efficiently.
In this article, we will look at two methods for tracking failed logon attempts: the native method and a more straightforward solution using the Lepide Auditor.
Please follow below steps to track source of Failed Logon Attempts using Event Logs
## Step 1. Enable Auditing for Logon Failure
- Logon to your domain controller with administrative privileges and launch the Group Policy Management console
- Right-click the appropriate Group Policy Object linked to the Domain Controllers container and select Edit
- Expand Computer Configuration, Windows Setting, Security Settings, Local Policies, Audit Policy node
­ Audit account logon events : Failure
Audit logon events : Failure
## Step 2. Search Event ID 4625 to Find Failed Logon Attempts Source
Once auditing is enabled, you can use the Event Viewer to see the logs and review events.
Follow the steps below to view and filter event logs:
- Open Event Viewer
- Expand Windows Logs , Security
- Filter the events to show Event ID 4625 which is the Event for login failure.
- Once filtered, double click on an event. You can view detailed information about the activity such as account name, date and time of login failure as in the example below:
## How Lepide Auditor Can Help
As you can see, this native way to find files with sensitive data is both time consuming and complex. A more straightforward solution to this is to use Lepide Auditor for Active Directory which includes many pre-defined reports including the Failed Logons Report. An example of this report is shown as follows:
To run the Failed Logons Report:
- Select Lepide Auditor, Reports. From this screen, expand Active Directory and select Failed Logons
- Specify a date range
- Select Generate Report
- The report is generated and can be filtered, sorted and exported to CSV and PDF format
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
Active Directory
### How to Change Account Lockout Policy in Active Directory
### How to Disable Inactive User Accounts Using PowerShell
### How to Find Out Who Unlocked a User Account in AD

---

PAGE: How to Find Out Who Unlocked a User Account in AD
FILE: how-to-find-out-who-unlocked-a-user-account-in-ad.html

# How to Find Out Who Unlocked a User Account in AD
## On this page
- Native Method
- How Lepide can Help
Account lockouts are a common problem experienced by Active Directory (AD) users. They arise because of Account Lockout Policies configured in the default domain policy for the Active Directory domain.
The automatic locking out of accounts after several unsuccessful logon attempts is a standard security practice as failed logon attempts can be a sign of a potential data breach. Because of this, before unlocking an account, it is crucial to determine why incorrect passwords were repeatedly provided to cause the account lockout. Doing this will help to keep your system secure and avoid the risk of unauthorized access to your sensitive data.
It is essential to continuously monitor those accounts which get unlocked and by whom so that you can identify any that were unlocked without appropriate approval and respond quickly to protect your systems and data.
In this guide, we will look first at the native way to identify who has unlocked an account and then look at a more straightforward approach using the Lepide Auditor.
## Native Method
The native method to unlock an account is as follows:
- Run gpmc.msc and create a new GPO
Edit the GPO as follows:
- Go to Computer Configuration > Policies > Windows Settings > Security Settings > Advanced Audit Policy Configuration > Audit Policies > Account Management
- From here, select Audit User Account Management , and set to Success and Failures
­- Set the maximum security log size to 4GB ­- Set the retention method for security log to Overwrite events as needed
Link the new GPO:
- Go to Group Policy Management , right-click domain or OU , choose Link an Existing GPO , choose the GPO that you created
- Force the group policy update as follows: In Group Policy Management , right click on the defined OU, click Group Policy Update
- Open Event Viewer , search the security log for Event ID 4767 (This is the event id for a user account was unlocked) .
The Subject field, which will contain the name and security ID of the user who unlocked the account.
## How Lepide can Help
A more straightforward solution to using the native method is to use the Lepide Auditor for Active Directory .
Lepide’s Active Directory Auditing tool provides a straightforward way to list all accounts which have been unlocked and who has unlocked them by running the User Status Changes Report. This report is one of hundreds of pre-defined reports included within the Lepide solution and an example is given below:
This report includes information showing the account User Name, Who made the change, When it was changed and the Status of the change.
To run this report:
- From Lepide Auditor, expand Active Directory and select the User Status Changes Report
- Specify a date range if required
- Generate the Report
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
Active Directory
### How to Monitor Privileged Active Directory Group Changes
### How to Change Account Lockout Policy in Active Directory
### How to Disable Inactive User Accounts Using PowerShell

---

PAGE: Find Users Who Have Direct Permissions on File Shares
FILE: how-to-find-users-who-have-direct-permissions-on-file-shares.html

# Find Users Who Have Direct Permissions on File Shares
## On this page
- Using PowerShell
- Using the Lepide Data Security Platform
Understanding and properly configuring file server permissions is crucial for permissions management, access control, and ensuring data security within an organization.
Best practice recommends managing permissions through group membership rather than assigning them directly to individuals. This ensures that sensitive information is protected, unauthorized access is prevented, and users can perform their tasks without compromising data integrity.
By determining how permissions are assigned and identifying users who have been granted direct file server permissions, you can remove inappropriate access and strengthen both your IT systems and your permissions management strategy.
In this guide, we will look first at the native way of using PowerShell to find users who have direct permissions on file shares and then look at a more straightforward approach using the Lepide Data Security Platform.
## Using PowerShell
Open the PowerShell ISE on your file server and create a new script with the following code: $search_folder = "\\share\path\" $out_file = "C:\temp\directpermissionsexport.csv" $out_error = "C:\temp\errors.csv" $items = Get-ChildItem -Path $search_folder -recurse $found = @() $errors = @()
$search_folder = "\\share\path\" $out_file = "C:\temp\directpermissionsexport.csv" $out_error = "C:\temp\errors.csv" $items = Get-ChildItem -Path $search_folder -recurse $found = @() $errors = @()
ForEach ($item in $items) {
try { $acl = Get-Acl $item.fullname
ForEach ($entry in $acl.access) { If (!$entry.IsInherited) { $found += New-Object -TypeName PSObject -Property @{ Folder = $item.fullname Access = $entry.FileSystemRights Control = $entry.AccessControlType User = $entry.IdentityReference Inheritance = $entry.IsInherited
} } } } catch {
$errors += New-Object -TypeName PSObject -Property @{ Item = $item.fullname Error = $_.exception }
} }
$found | Select-Object -Property Folder,User,Control,Access,Inheritance | Export-Csv -NoTypeInformation -Path $out_file
$errors | Export-Csv -NoTypeInformation -Path $out_err
Specify the parameters below and run the script: $search_folder: enter a path to a shared folder you want to inspect for direct permissions $out_file: enter a path to a file with results $out_error: enter a path to an error log file
## Using the Lepide Data Security Platform
A more straightforward approach, which requires no knowledge of PowerShell scripting, is to use one of the many pre-defined reports included within the Lepide Data Security Platform . The following is an example of the Permissions by Object Report which shows how permissions have been derived:
To run this report:
- Select Lepide Trust, Reports
- From here, expand Current Permission Analysis
- Select Permissions by Object
- Select Generate Report
- Expand the File Server icon and permissions for the selected folder will be displayed
The report can be filtered, sorted and exported to CSV and PDF formats.
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
File Server
### How Can I See Who Accessed or Modified a File or Folder in Windows?
### Find Who has Access to What Data on Windows File Server
### PowerShell to Find a File and Check If File Exists

---

PAGE: How Can I See Who Accessed or Modified a File or Folder in Windows?
FILE: how-to-find-who-accessed-or-modified-a-file-or-folder-in-windows.html

# How Can I See Who Accessed or Modified a File or Folder in Windows?
## On this page
- Why Tracking File and Folder Activity Matters
- Native Method: How to See Who Accessed or Modified a File or Folder
- How Lepide Helps You See Who Accessed or Modified a File or Folder
- Frequently Asked Questions
Have you ever had to identify a specific person who accessed or changed a file or folder and discovered that there was no simple solution? File and folder activity tracking provides the proof you need, whether you are looking into a suspected security incident, monitoring insider threats, satisfying a compliance auditor, or just trying to figure out why a crucial file disappeared.
File and folder access and modification events can be recorded by Windows’ built-in auditing feature; however, auditing needs to be turned on before the action takes place. If auditing was not configured beforehand, Windows generally has no native audit record of the earlier file access or modification. Because of this, proactive configuration is necessary rather than optional for anyone who is concerned about file system visibility.
In this guide, you will learn:
- Step-by-step instructions for turning on and configuring native Windows file auditing
- Which Event IDs to search for and their significance
- Why large-scale native auditing fails
- A faster, more reliable way to see who did what, when, and where using Lepide file server auditing software.
## Why Tracking File and Folder Activity Matters
It’s crucial to comprehend the significance of this capability before getting into the how-to:
- Security Investigations: Determine whether an unauthorized account accessed sensitive files. Additional evidence may be required to establish whether files were copied or exfiltrated.
- Insider Threat Detection: Detect employees accessing files outside their role or downloading unusual volumes of data.
- Compliance Reporting. Regulations like HIPAA, PCI DSS, GDPR, and SOX often require organizations to demonstrate who can access and modify sensitive data.
- Troubleshooting: Find out quickly who deleted, moved, or changed a file that a team is now unable to locate.
## Native Method: How to See Who Accessed or Modified a File or Folder
### Step 1: Enable Object Access Auditing
Windows will not generate the required file-access events unless the Audit File System is enabled and a matching auditing entry is configured on the file or folder. First, enable the Audit Object Access policy through Group Policy (domain environments) or Local Security Policy (Standalone machines).
- Open the Group Policy Management Editor (or Local Security Policy via secpol.msc).
- Navigate to Computer Configuration → Windows Settings → Security Settings → Advanced Audit Policy Configuration → Object Access.
- Enable Audit File System for both Success and Failure events. Success shows what happened, Failure can reveal unauthorized access attempts.
- Run gpupdate /force to refresh Group Policy immediately, or wait for the next automatic refresh.
### Step 2: Configure Auditing on the Target File or Folder
Enabling the policy alone doesn’t tell Windows what to audit. You need to add a specific auditing entry:
- Right-click the file or folder → Properties → Security tab → Advanced .
- Open the Auditing tab, and click Add .
- Choose the users or groups to monitor (or select “Everyone” for full visibility).
- Select which events to audit: Read, Write, Modify, Delete, Change Permissions, etc.
- Apply the setting, and confirm propagation to subfolders/files if required.
### Step 3: Search relevant Event IDs in Event Viewer
The following Event IDs are relevant for tracking file and folder access and modifications on a Windows File Server.
Event ID | Description
4656 | A handle to an object (file/folder) was requested
4663 | An attempt was made to access an object (read, write, modify)
4660 | An object was deleted
4670 | Permissions on an object were changed
Follow these steps to identify the account that accessed a file:
- Open Windows Event Viewer .
- Navigate to Windows Logs → Security .
- Select Filter Current Log from the right-hand pane.
- Enter 4663 in the Event IDs field and select OK.
- Object Name: Confirm that it shows the relevant file path.
- Accesses: Look for a read-related permission, such as ReadData.
- Account Name: Shows the account that accessed the file.
- Logged: Shows when the event was recorded by Windows.
Note: Native Windows auditing only records events after auditing has been properly configured, and it can become difficult to manage in environments with many users, shared folders, and file servers. Security logs fill up quickly, event details are scattered across raw log entries, and correlating activity across multiple servers requires significant manual effort.
## How Lepide Helps You See Who Accessed or Modified a File or Folder
Although Windows Event Viewer can provide file-access information, reviewing individual Security log events can be time-consuming, particularly when activity is distributed across multiple Windows file servers. Lepide File Server Auditor centralizes this information and presents it through searchable reports and dashboards.
- Identify Who Accessed or Modified a File: Lepide records file and folder access, modification, creation, copying, and deletion events. Its audit reports show which account performed the action, what object was affected, when the event occurred, and where the activity originated.
- Search and Filter File Activity: Administrators can search, sort and filter audit data to investigate activity involving a particular file, folder, user, or time range without manually correlating individual Windows event logs.
- Monitor Failed Access Attempts: Lepide records failed file and folder access attempts, helping administrators identify accounts that tried to access data without the required permissions.
- Track File and Folder Permission Changes: Lepide reports changes to file and folder permissions and shows which users have access, their level of access, and where that access was granted.
- Receive Real-Time Alerts: Administrators can configure alerts for events such as unexpected file access, file modifications, deletions, copying, and permission changes, enabling them to investigate suspicious activity promptly.
Figure: “Read Successful” report
By centralizing Windows file server activity, Lepide provides a more direct way to determine who accessed or modified a file or folder without searching each server’s security log separately.
## Frequently Asked Questions
Yes, but only if the file or folder had a corresponding auditing entry set up before it was opened and Object Access Auditing was enabled. Once configured, “Read” access events will show up in Event Viewer’s Security log.
No, Windows does not retroactively log file activity. There won’t be a record of who made the change using native tools if auditing wasn’t activated and set up prior to the changes.
File and folder access and modification events appear under Event Viewer → Windows Logs → Security , provided Object Access Auditing has been enabled and applied to the relevant files or folders.
In the Security log, look for Event ID 4660 (object deletion), frequently in conjunction with Event ID 4663 (access attempt). Correlate Event ID 4660 with Event ID 4663, typically by using the Handle ID, to identify the deleted item and the account that performed the deletion.
Yes, to record NTFS activity on files in a shared folder, enable Audit File System on the server hosting the files and configure auditing entries on the underlying files or folders. To audit access at the SMB share layer, enable Audit Detailed File Share.
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
File Server
### Find Who has Access to What Data on Windows File Server
### Find Users Who Have Direct Permissions on File Shares
### PowerShell to Find a File and Check If File Exists

---

PAGE: How to Check Who Deleted a File on SharePoint
FILE: how-to-find-who-deleted-a-file-on-sharepoint.html

# How to Check Who Deleted a File on SharePoint
## On this page
- Using the Native Method
- How Lepide Auditor Helps
- Frequently Asked Questions
What is SharePoint file deletion auditing? SharePoint file deletion auditing tracks when files are removed and identifies the account responsible. This capability is essential for security investigations, compliance requirements, and protecting sensitive data from unauthorized deletion.
Deletion of a file from your SharePoint site by an authorized user or by an attacker using a compromised account can result in the loss of sensitive data. It is therefore essential to be able to monitor the deletion of files and have the ability to identify the name of the account that was used. Using this information, administrators can determine whether the deletion was legitimate, accidental, or performed through a compromised user account. Once investigated, an appropriate response can be taken. For example, it may be necessary to limit the user’s access to sensitive data stored on SharePoint or put an immediate stop to any suspicious activity.
In this guide, we will look at two methods for detecting who deleted a file on your SharePoint: using the native method and a more straightforward approach using the Lepide Auditor for SharePoint.
Note: The native auditing approach differs significantly between SharePoint Online and SharePoint Server. SharePoint Online uses Microsoft Purview’s centralized audit log, while SharePoint Server requires enabling auditing at the site collection level.
## Using the Native Method
### Check File Deletion on SharePoint Online
Audit Log Retention: Microsoft Purview Audit (Standard) retains audit records for 180 days for most Microsoft 365 enterprise subscriptions. Microsoft Purview Audit (Premium), available with eligible Microsoft 365 E5 licenses or add-ons, provides longer retention periods and additional auditing capabilities.
Please follow below steps:
- Navigate to the Microsoft Purview compliance portal at https://compliance.microsoft.com/
- In the left navigation, go to Solutions > Audit
- On the Audit page, apply filters as required (date range, activities, users)
- Click Search to generate the query
- Click a search result to view the matching audit events.
- Add further filters as needed and optionally export the search results as a CSV file for further analysis.. Here is an example of a generated query:
Note: File deletion events are recorded only after Microsoft Purview auditing is enabled for your tenant (enabled by default in most modern Microsoft 365 tenants).
### Check File Deletion on SharePoint Server
Audit Log Retention: SharePoint Server retention depends on administrator configuration. The default is zero days, meaning logs are deleted at month-end unless a retention period is specified.
- Navigate to Site Settings > Site Collection Administration > Site collection features
- Locate Reporting and click Activate
- Navigate to Site Settings > Site Collection Administration > Site collection audit settings
- Under Documents and Items, enable Deleting or restoring items , then click OK .
- Navigate to Site Settings > Site Collection Administration
- Go to Audit log reports , select Deletions
- Open the generated report in MS Excel
## How Lepide Auditor Helps
A more straightforward way to report on deleted files on SharePoint is to use the Lepide Auditor for SharePoint . Here you can run the Document Deleted report to see all documents which have been deleted over a specified time period.
Here is an example of the Document Deleted Report:
The report includes information about the File Name , Location , Who deleted it, When it was deleted, What was deleted and from Where .
To run the report:
- From the States & Behavior screen, select SharePoint Online Modification Reports , Document Deleted
- Specify a date range and click Generate Report
- The report can be grouped, sorted, filtered, exported, and saved
Here is an example of the Document Deleted Report for SharePoint On Premise/Server :
The report includes information about the Document Name , Document Location , Who deleted it, When it was deleted, What was deleted and from Where .
- From the States & Behavior screen, select Document Reports , Document Deleted
### Comparison: Native Method vs. Lepide Auditor
Feature | Native Method | Lepide Auditor
Ease of Use | Moderate – requires multiple navigation steps | Simple – pre-built reports
Setup Complexity | Requires enabling auditing and configuring settings | One-time configuration
Data Fields Available | Records deletion events but requires manual searching, filtering, and export. | Comprehensive: File Name, Location, Who, When, What, Where
Time Required | Manual filtering and export are needed | Instant report generation
Cross-Environment Support | Separate processes for Online/Server | Unified interface for both
## Frequently Asked Questions
For SharePoint Online, audit log retention depends on the Microsoft Purview Audit licensing level. Audit (Standard) provides 180-day retention for most organizations, while Audit (Premium) supports extended retention and advanced auditing capabilities. For SharePoint Server, retention depends on administrator configuration; the default is zero days, meaning logs are deleted at month-end unless otherwise specified.
Yes, deleted files can typically be recovered from the SharePoint Recycle Bin within 93 days of deletion. Site collection administrators can also restore items from the second-stage Recycle Bin if users have emptied their personal Recycle Bin.
Yes, for SharePoint Online, you need the View-Only Audit Logs or Audit Logs role in Microsoft Purview. For SharePoint Server, you must be a site collection administrator to access audit log reports.
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
SharePoint
### How to Get a SharePoint Site Permissions Report
### How to Identify Overshared SharePoint Folders
### How to Identify Overshared SharePoint Sites

---

PAGE: Find Who has Access to What Data on Windows File Server
FILE: how-to-find-who-has-access-to-what-data.html

# Find Who has Access to What Data on Windows File Server
## On this page
- Using PowerShell
- How Lepide Helps
Configuring and monitoring file server permissions is crucial for managing access control and ensuring data security within an organization. Best practice recommends assigning permissions through group membership rather than directly to individuals to ensure that sensitive information is protected, unauthorized access is prevented, and users will be able to perform their tasks without compromising data integrity.
By determining how permissions are assigned and identifying those users who have directly applied file server permissions, you can easily remove inappropriate access and thereby strengthen your IT system and data security.
In this article, we will look first at the native way of using PowerShell to track who accesses files on Windows File Servers in your organization. Then we will look at a more straightforward approach using the Lepide Data Security Platform.
## Using PowerShell
Please follow below steps:
- Open PowerShell ISE and create a new script with the code shown below.
- Specify your path on the file server and the name of user: dir -Recurse \\fs1\Shared | where { $_.PsIsContainer } | % { $path1 = $_.fullname; Get-Acl $_.Fullname | % { $_.access | where { $_.IdentityReference -like "ENTERPRISE\P.Smith" } | Add-Member -MemberType NoteProperty '.\Application Data' -Value $path1 -passthru }} | Export-Csv "C:\temp\PermissionsReport.csv"
dir -Recurse \\fs1\Shared | where { $_.PsIsContainer } | % { $path1 = $_.fullname; Get-Acl $_.Fullname | % { $_.access | where { $_.IdentityReference -like "ENTERPRISE\P.Smith" } | Add-Member -MemberType NoteProperty '.\Application Data' -Value $path1 -passthru }} | Export-Csv "C:\temp\PermissionsReport.csv"
- Run the script
- Open the file produced by the script in MS Excel
## How Lepide Helps
The Lepide Data Security Platform offers a more straightforward way to have visibility over who has access to what. The Permissions by Object report is one of the many pre-defined reports which are included within the Lepide Trust (component of Lepide Data Security Platform) and an example of this is shown below:
To run the report:
- Select Lepide Trust
- Expand Current Permission Analysis
- Select Permissions by Object
- Generate the report
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
File Server
### How Can I See Who Accessed or Modified a File or Folder in Windows?
### Find Users Who Have Direct Permissions on File Shares
### PowerShell to Find a File and Check If File Exists

---

PAGE: How to Get a SharePoint Site Permissions Report
FILE: how-to-get-a-sharepoint-site-permissions-report.html

# How to Get a SharePoint Site Permissions Report
## On this page
- How to Get a Site Permissions Report in SharePoint Online
- How to Check Permissions for a Single SharePoint Online Site
- How to Get a Site Permissions Report in SharePoint Server
- How to Check Permissions for a Single SharePoint Server Site
- How Lepide Helps with SharePoint Permissions Reporting
- Frequently Asked Questions (FAQs)
SharePoint site permissions determine who can access sites and what actions they can perform. As SharePoint environments grow, reviewing permissions across multiple sites becomes difficult, especially when administrators need to identify users, groups, permission levels, and inherited permissions.
Depending on the SharePoint environment they manage, administrators typically use one of the following approaches:
- SharePoint Online : Use Data access governance in the SharePoint admin center to generate an organization-wide site permissions snapshot.
- SharePoint Server (on-premises) : Use PowerShell to retrieve and export permission information across sites.
You may also use the SharePoint interface to examine permissions for a single site without creating a report that can be downloaded.
## How to Get a Site Permissions Report in SharePoint Online
Through SharePoint Advanced Management, SharePoint Online provides Data access governance (DAG) reports that help administrators identify potential oversharing and analyze permission exposure across SharePoint and OneDrive sites.
The Site permissions across your organization report is a snapshot report that provides a point-in-time view of the permission structure across SharePoint and OneDrive sites. Instead of a continuous or real-time permissions inventory, it offers an organization-wide perspective of permission exposure. The report is available through SharePoint Advanced Management. Access depends on the applicable SharePoint Advanced Management licensing and administrative permissions.
### Generate the ‘Site Permissions Across Your Organization’ Report
Microsoft provides the Site permissions across your organization snapshot report to help administrators identify sites with broad access and potential permission exposure.
- Use an account that has the necessary administrative permissions to log into the SharePoint admin center.
- In the SharePoint admin center, expand Reports in the left navigation and select Data access governance .
- Under Snapshot reports, locate Site permissions across your organization.
- Click View Reports .
- Select Create report to generate the report for the first time. After a report has been generated, it can be rerun when it becomes eligible to run again.
- Wait for SharePoint to process the report. Microsoft notes that the first report can take up to five days to complete, while subsequent reports can take up to 24 hours . The report captures data from up to 48 hours before generation.
- When the report is ready, open the report to review the results.
- Select View report under the SharePoint section to examine the sites included in the report.
- Review the sites with the highest numbers of permissioned users and use the other report metrics to identify sites with potentially broad access.
- Download the report as a CSV file for further analysis. Microsoft states that the downloaded report can contain data for up to one million sites.
### What You can View in the Report
The organization-wide permissions report provides metrics that help administrators identify potential permission exposure, including:
- Sites with Permissioned Users : Shows the number of unique users who have permissions to a site or its content.
- Items with Unique Permissions : Shows the number of items with unique permissions, where permission inheritance has been broken.
- Microsoft Entra Group Permissions : Shows the number of permissions assigned to Microsoft Entra cloud-only groups.
- Guest-User Permissions : Helps identify permission exposure involving guest users.
- Anyone Sharing Links : Includes indicators for Anyone links and People in your organization links.
- Everyone Permissions : Identifies permissions where Everyone is the recipient.
- Everyone Except External Users Permissions : Identifies permissions where Everyone except external users is the recipient.
- Other Indicators of Broadly Accessible Content : Provides additional visibility into broadly accessible content.
### Report Considerations
When using the native SharePoint Online report, keep the following points in mind:
- The report is not a real-time permissions monitoring tool; it provides a point-in-time snapshot .
- Very recent permission changes might not appear immediately because the report can include data from up to 48 hours before generation.
- It may take up to five days to finish the initial report, and up to twenty-four hours to do subsequent reports. Reports can be rerun once every 30 days.
- Availability depends on the applicable SharePoint Advanced Management/Microsoft 365 licensing and permissions.
## How to Check Permissions for a Single SharePoint Online Site
If you only need to check permissions for one site, you don’t need to generate an organization-wide report.
Open the SharePoint site and go to Settings → Site permissions → Advanced permissions settings . From there, you can review users, SharePoint groups, and other principals with permissions at the site level and their assigned permission levels. You can also use Check Permissions to investigate how a particular user or group has access to the site.
This is useful for a quick, site-specific permissions check, but it is a manual review rather than a downloadable permissions report .
## How to Get a Site Permissions Report in SharePoint Server
SharePoint Server does not provide the SharePoint Online Data access governance reporting workflow. For an exportable permissions report, administrators can use SharePoint Management Shell/PowerShell .
Applies To:
- SharePoint Server 2019
- SharePoint Server Subscription Edition
SharePoint Server provides administrative PowerShell cmdlets through the SharePoint Management Shell , which can be used with the SharePoint server-side object model to retrieve permission information. The necessary SharePoint and server permissions must be granted to the account executing SharePoint PowerShell commands.
### Prerequisites for Generating a SharePoint Server Site Permissions Report Using PowerShell
Before running the script:
- Run the script on a SharePoint Server in the farm using SharePoint Management Shell .
- Use the SharePoint Management Shell with the required privileges.
- Ensure that the account has access to the target site collection and the permissions required to run SharePoint PowerShell cmdlets.
- Have the site collection URL ready.
- Create or select a location where the CSV report will be saved.
### PowerShell Script
The following script reports site and subsite permission assignments within a SharePoint site collection. It does not recursively crawl every file, folder, list, or library item.
$SiteUrl = "https://sharepoint.contoso.com/sites/Finance" $ExportPath = "C:\Reports\SharePoint-Site-Permissions.csv" $Results = New-Object System.Collections.Generic.List[object] $Site = Get-SPSite $SiteUrl try { # Store the root web URL once $RootWeb = $Site.RootWeb try { $RootWebUrl = $RootWeb.Url } finally { $RootWeb.Dispose() } foreach ($Web in $Site.AllWebs) { try { # Identify whether this is the root site or a subsite $SiteLocation = if ($Web.Url -eq $RootWebUrl) { "Root Site" } else { "Subsite" } # Determine whether permissions are unique or inherited $Inheritance = if ($Web.HasUniqueRoleAssignments) { "Unique" } else { "Inherited" } # If permissions are inherited, find the nearest parent # that has unique role assignments $PermissionSourceWeb = $Web if (-not $Web.HasUniqueRoleAssignments) { $CurrentWeb = $Web while (-not $CurrentWeb.HasUniqueRoleAssignments) { $ParentWeb = $CurrentWeb.ParentWeb if ($null -eq $ParentWeb) { break } # Dispose intermediate parent objects when no longer needed if (($CurrentWeb.ID -ne $Web.ID) -and ($CurrentWeb.ID -ne $PermissionSourceWeb.ID)) { $CurrentWeb.Dispose() } $CurrentWeb = $ParentWeb } $PermissionSourceWeb = $CurrentWeb } try { foreach ($RoleAssignment in $PermissionSourceWeb.RoleAssignments) { $Principal = $RoleAssignment.Member $PermissionLevels = @( $RoleAssignment.RoleDefinitionBindings | Where-Object { $_.Name -ne "Limited Access" } | ForEach-Object { $_.Name } ) -join "; " # Skip rows containing only Limited Access if ([string]::IsNullOrWhiteSpace($PermissionLevels)) { continue } $Results.Add( [PSCustomObject]@{ SiteTitle = $Web.Title SiteURL = $Web.Url SiteLocation = $SiteLocation UserOrGroup = $Principal.Name LoginName = $Principal.LoginName PrincipalType = $Principal.GetType().Name PermissionLevels = $PermissionLevels Inheritance = $Inheritance PermissionSourceURL = $PermissionSourceWeb.Url } ) } } finally { # Only dispose PermissionSourceWeb when it is a separately # opened parent web rather than the web being processed if ($PermissionSourceWeb.ID -ne $Web.ID) { $PermissionSourceWeb.Dispose() } } } finally { $Web.Dispose() } } } finally { $Site.Dispose() } $Results | Export-Csv -Path $ExportPath -NoTypeInformation -Encoding UTF8 Write-Host "Permissions report exported to $ExportPath"
### What Does the Script Report?
The exported CSV includes information such as the following:
Field | Description
SiteTitle | Name of the site or subsite
SiteURL | URL of the site being reported
SiteLocation | Indicates whether it is the root site or a subsite
UserOrGroup | User or group receiving the permission
LoginName | Login name or identifier of the SharePoint principal
PrincipalType | Type of SharePoint security principal
PermissionLevels | Assigned permission levels, such as Full Control, Edit, Contribute, or Read
Inheritance | Indicates whether the site’s permissions are Unique or Inherited
PermissionSourceURL | URL of the site from which the reported permissions originate
The script excludes the Limited Access role from the displayed permission levels so that the report focuses on the other role definitions assigned to the principal.
### Run and Review the Report
- Open SharePoint Management Shell with the appropriate privileges.
- Save the script as a .ps1 file.
- Replace $SiteUrl with the target site collection URL
- Replace $ExportPath with the required CSV output location.
- Run the script.
- Open the generated CSV in Excel.
- Filter the results by site, user/group, permission level, or inheritance.
Use these filters to identify sites or subsites with unique permissions, review users and groups with assigned access, and compare permission assignments across the site collection.
Technical Note : Permissions at the site and subsite levels are reported by this script. Unique permissions assigned to individual lists, libraries, folders, files, or list items are not recursively enumerated. To create a comprehensive item-level permissions inventory, additional scripting is needed if your environment uses extensive item-level permission assignments.
## How to Check Permissions for a Single SharePoint Server Site
For a quick permissions check without PowerShell, open the SharePoint Server site and go to Settings → Site settings → Users and Permissions → Site permissions .
You can review the site’s users, groups, and permission levels or use Check Permissions to investigate access for a specific user or group.
Note: As with SharePoint Online, this is useful for an individual site but does not provide a convenient downloadable permissions report for centralized analysis.
### Limitations of Native SharePoint Permissions Reporting
Native SharePoint reporting can provide useful visibility, but administrators should understand its limitations:
- Instead of ongoing permission monitoring, SharePoint Online data access governance reports are snapshots.
- The availability of Data access governance reporting depends on the applicable Microsoft 365 licensing and administrative permissions .
- The Site Permissions page is useful for reviewing individual sites but does not provide centralized permissions reporting across the SharePoint environment.
- SharePoint Server PowerShell scripts require administrative access and additional scripting when permissions need to be analyzed recursively at the list, library, folder, file, or item level.
These limitations become more significant in large environments where administrators may need both visibility into current permissions and an audit trail showing who changed permissions, what changed, and when.
## How Lepide Helps with SharePoint Permissions Reporting
Lepide Auditor for SharePoint provides centralized auditing and reporting for SharePoint Online and SharePoint Server, helping administrators overcome some of the limitations of native SharePoint reporting.
Security teams can determine who has access to SharePoint files and folders and track permission changes over time. Lepide maintains a granular record of changes to user permissions, group memberships, and access levels, helping administrators investigate who made a change, what changed, and when it occurred.
Lepide can also help identify users with unnecessary or elevated permissions and provides predefined and custom reports for investigating SharePoint activity and permission changes. Real-time alerts can help teams detect potentially damaging changes that require further investigation.
The key distinction is that permissions analysis helps administrators understand who currently has access, while permission auditing records changes to permissions over time. Together, they provide better visibility into SharePoint access and potentially risky permission changes.
Schedule a demo to see how Lepide can help you analyze SharePoint access, track permission changes, identify excessive permissions, and simplify SharePoint auditing.
## Frequently Asked Questions (FAQs)
Yes, in SharePoint Online, the Site permissions across your organization Data access governance report can be downloaded as a CSV file for further analysis. In SharePoint Server , PowerShell can be used to collect site and subsite permission assignments and export the results to CSV.
To review permissions assigned at the site level, open Site permissions . To investigate a particular user’s access, use Check Permissions . For broader analysis, the Site permissions across your organization report provides visibility into permission exposure across SharePoint and OneDrive sites. The Site permissions for users report can be used to identify which sites a specific user can access and whether access is granted directly, through groups, or to specific items.
This depends on the reporting technique. IInstead of providing a comprehensive row-by-row effective permissions listing, the SharePoint Online organization-wide Data access governance report provides metrics that help identify sites and content with unique permissions and potential permission exposure. The SharePoint Server PowerShell script above identifies whether each site or subsite uses unique permissions or inherits permissions from a parent site and identifies the source of inherited permissions.
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
SharePoint
### How to Identify Overshared SharePoint Folders
### How to Identify Overshared SharePoint Sites
### How to See Who Accessed or Downloaded SharePoint Files

---

PAGE: How to Get an Access Control List (ACL) for Folders and Subfolders
FILE: how-to-get-acl-for-folders-and-subfolders.html

# How to Get an Access Control List (ACL) for Folders and Subfolders
## On this page
- What is Get-ACL?
- How to Use Get-ACL for folders and subfolders?
- How Lepide Data Security Platform Helps
Access control is an essential element of data security that determines who has access to certain data, apps, and resources and in what situation. Controlling access keeps confidential information—such as customer data and intellectual property from being stolen by unauthorized users. Most organizations use identity and access management solutions to implement access control policies rather than manage permissions manually,
An ACL, or Access Control List, is a data structure that specifies the permissions and security settings associated with a particular object, such as a file, folder, or network resource. It specifies which users have access to folders and files on file servers and the actions that they can perform on those objects, i.e. read, write, execute, modify or full access.
Permissions should be assigned using the principle of least privilege whereby users are given the bare minimum access they require to do their job. Setting permissions in this way and monitoring them regularly is critical to data security in a Windows file system.
ACL share permissions can be listed using PowerShell, however, there is a more straightforward way to have visibility over your access control list configuration, with no PowerShell scripting and that is to use the Lepide Data Security Platform.
In this article we will look first at how to use the PowerShell Get-ACL cmdlet to list ACL share permissions and will then look at using the Lepide Data Security Platform. The Lepide Solution includes several pre-defined permissions reports which can be run without needing any expertise in PowerShell.
## What is Get-ACL?
Get-ACL is the PowerShell cmdlet used to list ACL share permissions. It is an invaluable tool for viewing and managing permissions on files, folders, and registry keys. It retrieves the ACL information for a specified file or folder object and this object can be at a local or network location. The ACL contains a list of Access Control Entries (ACEs) that define the permissions associated with the object.
The syntax for Get-ACL is as follows
Get-ACL -Path C:\Path\To\FileOrFolderCopy
## How to Use Get-ACL for folders and subfolders?
Please follow below given steps:
$path = "\\pdc\Shared\Finance" #define path to the shared folder $reportpath ="C:\data\ACL.csv" #define path to export permissions report #this script scans for folders under shared folder and gets acl(permissions) for all of them dir -Recurse $path | where { $_.PsIsContainer } | % { $path1 = $_.fullname; Get-Acl $_.Fullname | % { $_.access | Add-Member -MemberType NoteProperty '.\Application Data' -Value $path1 -passthru }} | Export-Csv $reportpath
- Specify the path to the required folder and the path where the results should be saved
- Run the script
- Open the file created by the script in Microsoft Excel
## How Lepide Data Security Platform Helps
The Lepide Solution provides a straightforward way to list all permissions for objects using the Permissions by Object Report. This report is one of hundreds of pre-defined reports included within the Lepide Data Security Platform and an example is given below:
To run this report:
- Select Lepide Trust, Reports
- From here, expand Current Permission Analysis
- Select the Permissions by Object Report
- Select Generate Report
- Expand the required folder to see related permissions
The report is generated and can be filtered, sorted and exported to CSV and PDF format.
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
PowerShell
### How to Check AD User Account Status using PowerShell
### How to List and Filter Users in Entra ID using PowerShell
### How to Use Remove-Item PowerShell cmdlet to Delete Files

---

PAGE: How to Get AD User Group Membership using PowerShell
FILE: how-to-get-active-directory-users-group-membership.html

# How to Get AD User Group Membership using PowerShell
## On this page
- 1. Using Get-ADPrincipalGroupMembership Cmdlet
- 2. Using Active Directory Users and Computers (ADUC)
- How Lepide Helps
Accounts with privileged credentials give potential attackers the permissions they need to get inside critical systems. To reduce this risk, it is essential to remove unnecessary permissions by following the Principle of Least Privilege (PoLP).
The Principle of Least Privilege is the practice of limiting user profile privileges to the bare minimum of what is necessary for the user’s specific job requirements. When done correctly, following the PoLP can successfully reduce the risk of privilege abuse and insider threats by limiting the potential attack surface.
To implement this approach, you can either use Active Directory Users and Computers (ADUC) to manually review user object properties or use PowerShell scripts to generate reports that list specific domain local group names (such as Enterprise Admins and Domain Administrators) and then manually check which groups a particular user account belongs to.
However, both of these options are time consuming and can be complex; and if you want to filter your report or add more details, you will need more expertise in PowerShell scripting and cmdlet parameters.
In this article, we will look at two native methods, ADUC and PowerShell, for finding Active Directory User’s Group Membership. We will then look at a more straightforward solution using the Lepide Auditor.
## 1. Using Get-ADPrincipalGroupMembership Cmdlet
Please below given steps
You will need to download the correct Remote Server Administration Tools (RSAT) package for your OS if you don’t have the Active Directory module installed on your Windows machine
To activate the module, use the import-module ActiveDirectory command from an elevated PowerShell prompt
This report will output the user group list with group categories and scope:
Import-Module ActiveDirectory $UserName = “T.Simpson[SO1]“ | Get- groupcategory, groupscope | ADPrincipalGroupMembership $Username
Add-ADPrincipalGroupMembership -Identity Admin -MemberOf DC_Admin
### 1. Using Parameters with the Get-ADPrincipalGroupMembership
The following parameters can be used with the Get-ADPrincipalGroupMembership cmdlet:
- AuthType
- Credential
- Identity
- Partition
- ResourceContextPartition
- ResourceContextServer
- Server
### Get-ADPrincipalGroupMembership Cmdlet Examples
The following examples illustrate the use of the Get-ADPrincipalGroupMembership cmdlet:
- Get the Group Memberships for the Domain Administrator
To view the group membership of the built-in administrator of a domain, use the following cmdlet: Get-ADPrincipalGroupMembership administrator
By default, the built-in administrator is a member of commonly known security groups such as Administrators, Backup Operators, Schema Admins, Enterprise Admins and Domain Admins.
- View Group Membership Information in Tabular Form
If you prefer to view this information in a tabular form, use the command below.
The first step is the Get-ADPrincipalGroupMembership gets the group memberships of the user specified in the Identity parameter. That result is passed to Get-ADGroup, which gets the details about the groups. That information is passed to the third cmdlet, Select, which prints the name and description of each group that the user is a member of.
Get-ADPrincipalGroupMembership -Identity administrator | Get-ADGroup -Properties Description | Select Name, Description
- Filter Groups using Get-ADPrincipalGroupMembership
To filter the groups that the user is a member of, run the following command: Get-ADPrincipalGroupMembership -Identity Akash | Select Name | Sort Name
### 2. Using the Whoami Cmdlet
An alternative option is for a logged-on user to use the following command to see their group memberships: Whoami /groups
## 2. Using Active Directory Users and Computers (ADUC)
ADUC remains the most common way to investigate a user’s group memberships. Simply launch the console, open the user’s properties, and go to the MemberOf tab, as shown below:
## How Lepide Helps
An alternative, more straightforward, solution to this native method, which requires no knowledge of PowerShell, is to use the User’s Group Membership Report included as part of the Lepide Active Directory Auditor . This report lists all users alongside the groups to which they belong. This report can be exported to CSV, PDF or MHT format:
Please follow below steps to run the report:
- Click the ‘User & Entity Behavior Analytics’ icon and select Active Directory Reports , Active Directory State Reports , User’s Group Membership
- Click Generate Report
- The report will run and can be sorted, filtered, grouped, saved, and exported
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
File Server
### How to Check Who Last Modified a File in Windows?
Group Policy
### How to Disable Control Panel using Group Policy
### How to Use Group Policy to Map Network Drives on Windows

---

PAGE: How to Get an External Sharing Report in SharePoint Online
FILE: how-to-get-an-external-sharing-report-in-sharepoint-online.html

# How to Get an External Sharing Report in SharePoint Online
## On this page
- Native Method
- Using the Lepide SharePoint Auditor
- Frequently Asked Questions
External sharing in SharePoint Online allows users outside your organization to access content through direct invitations or anonymous links. SharePoint is a very powerful solution when used correctly. It enables teams to collaborate efficiently and provides an invaluable platform for sharing and storing internal data. External sharing in SharePoint Online is very easy as well. Depending on your organization’s external sharing settings, access can be provided to specific external users or through Anyone links, which allow anyone with the link to access the content without signing in. However, to minimize serious security risks, including leaks of sensitive data, SharePoint administrators must carefully monitor all external sharing to ensure that content is protected and compliance regulations are not breached.
Unmonitored external sharing can expose your organization to significant security risks and compliance violations, particularly for regulations like GDPR and HIPAA that require strict control over data access and sharing.
Key Limitation: There is no SharePoint Online external sharing report available natively at the tenant level. To achieve this, you must generate the Shared with external users report from each SharePoint site individually. But to get a full view of external sharing across your Office 365 tenant, you’ll need to generate this summary for each site collection separately, combine the results, and then manually filter out External and Anonymous shares.
If you use Microsoft Purview Audit logs to investigate sharing activity, a single sharing action may generate multiple audit events, requiring additional correlation during investigations.
## Native Method
As it is not possible to generate a report on external sharing across your entire tenant, you will have to generate and download a report for each SharePoint site collection separately. The steps to do this are as follows:
- Open the site you want to report on.
- Click the cog icon to open the Settings menu .
- Select Site usage .
- Scroll down to the Shared with external users section.
- Click Run report .
- Pick a location to save the report and click Run report .
- Browse to the SharePoint Online location where you chose to save the report.
- Review the CSV report in Excel. If necessary, filter out internal groups such as Owners, Members, and Visitors to focus on externally shared content.
The report includes information such as the shared item, recipient, permission level, sharing link (where applicable), and sharing date. The exact columns may vary over time as Microsoft updates the report.
Outcome: This produces a CSV file listing all externally shared files, recipients, and sharing dates for that specific site collection.
## Using the Lepide SharePoint Auditor
A more straightforward way to get a SharePoint Online external sharing report is to use Lepide Auditor for SharePoint . Here you can run the External Data Sharing in Office 365 report to see all external sharing across your Office 365 tenant:
The report includes information about the Component Name , What was shared, who it was Shared With , who it was Shared By , When it was shared and Where .
To run the report:
- From the Permissions & Privileges screen, select External Data Sharing O365
- Specify a date range in the When filter and click Generate Report
- The report can be sorted, filtered, exported, and saved
### Native Method vs. Lepide Auditor Comparison
Feature | Native Method | Lepide Auditor
Scope | Per site collection | Tenant-wide
Effort Level | High (manual aggregation required) | Low (single report)
Output Format | CSV (per site) | Sortable, filterable report with export options
Key Limitations | No tenant-wide view; requires manual combining | Requires a third-party solution
## Frequently Asked Questions
No. Microsoft does not provide a native tenant-wide external sharing report. You must generate the report for each SharePoint site and manually consolidate the results if you need a tenant-wide view.
Information about shared items, recipients, permission levels, and sharing dates. The exact fields may vary depending on Microsoft updates.
To prevent data leaks, maintain security, and ensure compliance with regulations like GDPR and HIPAA.
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
SQL
### How to Track Login Password Changes in SQL Server
### How to View SQL Server Database File Locations
### How to List User Roles in SQL Server

---

PAGE: PowerShell to Get NTFS Permissions Report on Folders & Files
FILE: how-to-get-an-ntfs-permissions-report-using-powershell.html

# PowerShell to Get NTFS Permissions Report on Folders & Files
## On this page
- How to use Get-Acl to find NTFS Permissions
- How Lepide Helps
- Frequently Asked Questions
In this post, I’ll show you how to use PowerShell to generate an NTFS permissions report, an essential part of effective permissions management. If you’re responsible for managing permissions across files and folders, especially in enterprise environments, understanding how to extract and analyze access control data is important. This guide demonstrates how the Get-Acl cmdlet can be used to retrieve detailed permission information.
### Key Definitions
NTFS permissions are access control settings applied to files and folders on Windows NTFS-formatted drives that determine which users or groups can read, write, modify, or execute resources.
Get-Acl is a PowerShell cmdlet that retrieves the security descriptor (access control list) for a specified resource, returning detailed information about who has access and what level of permissions they hold.
### Prerequisites
Before running these commands, ensure you have:
- Windows PowerShell 3.0 or later (PowerShell 5.1+ recommended)
- You must have sufficient permissions to read the security descriptors of the target files and folders. Administrative privileges may be necessary for protected resources.
- Administrative privileges may be required for certain protected directories
## How to use Get-Acl to find NTFS Permissions
The PowerShell Get-Acl cmdlet can be used to return permissions on objects like files, folders, and registry keys. The example below gets the permissions set on the C:\temp folder and all the available properties.
(Get-Acl -Path C:\temp).Access
### What Get-Acl Returns
The Get-Acl cmdlet returns the following key properties:
Property | Description
IdentityReference | The security principal (user/group) with access
FileSystemRights | The permission level assigned (Read, Modify, FullControl, etc.)
IsInherited | True if inherited from parent; False if explicitly set
AccessControlType | Allow or Deny access control entry type
Figure 1
### Limitation
Important : Get-Acl alone cannot recursively return permissions for all folders in a hierarchy. You must combine it with Get-ChildItem -Recurse to enumerate folders and then pass each result to Get-Acl.
If you want to know the permissions set on all folders in a directory tree, you need to use the Get-ChildItem cmdlet with the -Recurse parameter to list all the folders in the tree and then pass the results to Get-Acl using a ForEach loop.
### Step-by-Step: Recursive NTFS Permissions Script
The script below retrieves permissions for all folders in a directory tree:
- Define the folder path and retrieve all subfolders recursively using Get-ChildItem -Directory -Recurse
- Initialize an empty array to store the output results
- Loop through each folder and use Get-Acl to retrieve its access control list
- For each access control entry (ACE), extract the relevant properties into an ordered list
$RootPath = "C:\temp" $Items = @( Get-Item -LiteralPath $RootPath -ErrorAction Stop Get-ChildItem -LiteralPath $RootPath -Recurse -Force -ErrorAction SilentlyContinue ) $Output = @( foreach ($Item in $Items) { try { $Acl = Get-Acl -LiteralPath $Item.FullName -ErrorAction Stop foreach ($Access in $Acl.Access) { [PSCustomObject]@{ Path = $Item.FullName ItemType = if ($Item.PSIsContainer) { "Folder" } else { "File" } IdentityReference = $Access.IdentityReference.Value FileSystemRights = $Access.FileSystemRights.ToString() AccessControlType = $Access.AccessControlType.ToString() IsInherited = $Access.IsInherited InheritanceFlags = $Access.InheritanceFlags.ToString() PropagationFlags = $Access.PropagationFlags.ToString() } } } catch { Write-Warning "Cannot read permissions for $($Item.FullName): $_" } } ) $Output | Out-GridView $Output | Export-Csv -Path "C:\temp\NTFS-Permissions.csv" -NoTypeInformation
Important: The PowerShell script reports NTFS access control entries (ACEs), including permissions assigned directly to users and groups and permissions inherited from parent folders. It does not calculate a user’s effective permissions, which can depend on group membership, Allow and Deny entries, and other access controls. When files are accessed over a network share, share-level permissions must also be considered.
## How Lepide Helps
It’s critical that you understand both current and historic File Server permissions to help prevent privilege abuse and maintain a policy of least privilege. Our Lepide File Server Auditor can easily analyze current effective permissions held by users on files and folders, as well as changes made to permissions , inherited permissions, direct permissions and indirect permissions. Click here to know more.
The following screenshot of Lepide File Server Auditor shows current permissions by users:
Figure 2: Permissions by users report
In addition to the permissions reports shown above, you can also identify and remove excessive permissions for an object using supported Lepide remediation capabilities.
Figure 3: Remove Excessive Permissions
Apart from doing permission analysis, you can also audit changes made to your files and folders in real-time and get detailed audit reports with Lepide File Server Auditor .
## Frequently Asked Questions
After generating the NTFS permissions report, use the Export-Csv cmdlet to save the results to a CSV file: $Output | Export-Csv -Path "C:\temp\NTFS-Permissions.csv" -NoTypeInformation The CSV report includes file and folder paths, user and group accounts, assigned permissions, Allow/Deny entries, and inheritance details.
Use the Get-Acl cmdlet to view permissions assigned to users and groups on a folder. To filter the generated report for a specific account, run: $Output | Where-Object { $_.IdentityReference -like "*username*" } Replace username with the account name. This displays matching access control entries but does not calculate effective permissions, which may also depend on group memberships and other access rules.
NTFS permissions control access to files and folders on NTFS-formatted volumes, whether accessed locally or over a network. Share permissions apply only when accessing shared folders over the network. When both apply, the user’s access is determined by the combined restrictions of NTFS and share permissions. The more restrictive effective permission applies.
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
File Server
### How to Check Who Last Modified a File in Windows?
Group Policy
### How to Disable Control Panel using Group Policy
### How to Use Group Policy to Map Network Drives on Windows

---

PAGE: How to Get User Permissions in SQL Server
FILE: how-to-get-user-permissions-in-sql-server.html

# How to Get User Permissions in SQL Server
## On this page
- Using the Native Method
- How Lepide Auditor Helps
Database Administrators often have a requirement to analyze security permissions to conduct security audits and incident investigations.
SQL Server does support role-based access controls for security principals but there is no guarantee that all permissions are assigned this way and the complex layout of the SQL Server permissions structure makes investigating user permissions difficult.
Getting user permissions in SQL Server can be a complex process, as being able to list database users or server users and parsing role members takes several lines in the T-SQL select statement query. Building a query to check user privileges in SQL Server is also difficult because of the need to go through all securable scopes, starting from the server level down to schema collections and individual objects.
In this article we will look at first how to get user permissions using a T-SQL select statement query and then look at a more straightforward method using the Lepide Auditor.
## Using the Native Method
Please follow below steps:
- Start Microsoft SQL Server Management Studio (MSSMS)
- From the File menu, select Connect Object Explorer
- ­From the Server type list, select Database Engine
- ­From the Server name text box, type the name of the SQL cluster server
- ­From the Authentication list box, choose your SQL Server Authentication method and specify the user credentials. Check Remember password if required
- ­Click Connect
UNION ALL
— Collecting database-level permissions — SELECT ‘DATABASE’ AS entity_class, [name], subentity_name, permission_name FROM sys.databases CROSS APPLY fn_my_permissions(QUOTENAME([name]), ‘DATABASE’) a
— Collecting server-level permissions — SELECT ‘SERVER’ AS entity_class, @@SERVERNAME AS [name], subentity_name, permission_name FROM fn_my_permissions(NULL, ‘SERVER’) ) p;
— Grouping all effective permissions for single object — SELECT DISTINCT entity_class, entity_name, subentity_name, Permissions = perms.value(‘.’, ‘NVARCHAR(MAX)’) FROM #permsummary p1 CROSS APPLY ( SELECT permission_name + ‘, ‘ FROM #permsummary p2 WHERE p2.entity_class = p1.entity_class AND p2.entity_name = p1.entity_name AND p2.subentity_name = p1.subentity_name ORDER BY permission_name FOR XML PATH(”), TYPE ) AS perms(perms);
— Delete temporary table — DROP TABLE #permsummary;
Review the list of server-level roles and principals (member names) in the query execution results:
## How Lepide Auditor Helps
Instead of using the native method described above of writing complex scripts and having to manually analyze your reports, the Lepide Auditor for SQL Server allows you to have visibility over all effective user permissions by running one of the many pre-defined SQL server reports. This then allows you to refine your report even further by filtering specific objects and permissions.
The following is an example of the Server permissions report which includes information about Who has modified permissions, When and from which server.
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
SQL
### How to Track Login Password Changes in SQL Server
### How to View SQL Server Database File Locations
### How to List User Roles in SQL Server

---

PAGE: How to Identify Overshared SharePoint Folders
FILE: how-to-identify-overshared-sharepoint-folders.html

# How to Identify Overshared SharePoint Folders
## On this page
- For SharePoint Server
- For SharePoint Online
- How Lepide Helps
Over time, permission changes, broken inheritance, shared links, and external collaboration can result in users gaining access to SharePoint folders they no longer need. Identifying these overshared SharePoint folders requires visibility over who has access, how that access was granted, and whether it is still required. Therefore, it is essential to regularly review folder permissions to help reduce the risk of unauthorized access, strengthen data security, and ensure that sensitive information is only accessible to the right people.
In this article we will look at how to identify overshared SharePoint folders using native methods and then an alternative method of using the Lepide Data Security Platform. These methods can help identify overshared folders in both SharePoint Server and SharePoint Online environments.
## For SharePoint Server
### Method 1: Review Folder Permissions
Reviewing folder permissions is the quickest way to determine who has access to a specific folder and whether that access has been granted more widely than intended.
The steps to do this are as follows:
- Open the SharePoint site that contains the document library.
- Navigate to the document library and locate the folder you want to review.
- Select the folder and open its Permissions page .
- Depending on the SharePoint Server version and interface, select Shared With , Advanced or Manage access, Advanced.
- Review all users and groups that have access to the folder.
- Identify direct permissions and expand the relevant SharePoint, Microsoft 365, and Microsoft Entra security groups to determine their effective membership.
- Look for broad access granted to groups such as Everyone or large departmental groups.
- Determine whether all listed users and groups still require access.
### Method 2: Check for Unique Permissions
Folders with unique permissions are a common source of oversharing because they no longer inherit access from the parent library.
- Select the folder you want to review and open its Permissions page using Shared With , Advanced or Manage access, Advanced, depending on the SharePoint Server version and interface.
- Check whether the folder inherits permissions from its parent or has unique permissions.
- If the folder has unique permissions, review every user and group with access.
- Compare the folder’s permissions with those of the parent library.
- Verify that each unique permission assignment is still required.
- Remove unnecessary unique permissions or restore inheritance if appropriate.
### Method 3: Review SharePoint Groups and Active Directory Groups
Many folders are shared through SharePoint groups or Active Directory security groups rather than individual user accounts.
The steps to review these are as follows:
- Review each SharePoint group that is assigned to the folder.
- Open the group to view its members.
- If Active Directory security groups are assigned, open Active Directory Users and Computers.
- Locate each security group.
- Former employees
- ­Contractors
- ­Temporary users
- ­Large groups that provide unnecessary access
- Remove the folder’s assignment to the group if the group should not have access.
- Remove users from the group only if they no longer require access to every resource granted through that group.
## For SharePoint Online
This method shows who currently has access to a folder and whether permissions have been assigned directly or inherited.
- Open the SharePoint site .
- Navigate to the document library.
- Select the folder you want to review.
- Click the More options (…) menu.
- Select Manage access.
- Users with direct access
- ­Microsoft 365 groups
- ­SharePoint groups
- ­Users who no longer require access
- Verify whether access is appropriate for the folder’s contents.
### Method 2: Review Sharing Links
Sharing links often grant access beyond the intended audience and are a frequent cause of oversharing.
- Open the document library.
- Select the folder.
- Click Manage access.
- Review all active sharing links associated with the folder.
- ­Anyone
- ­People in your organization
- ­Specific people
- Remove links that are no longer required.
- Confirm that the remaining links follow your organization’s sharing policy.
### Method 3: Review External Sharing
External users may retain access to folders long after collaboration has ended.
- Open the folder in SharePoint Online.
- ­Review guest users and all sharing links associated with the folder, including Anyone and Specific people links.
- ­Identify external access that is no longer required.
- Remove unnecessary guest access where appropriate.
- Confirm that external sharing aligns with your organization’s security policies.
### Method 4: Use Microsoft Purview Audit
Audit logs can help identify recent sharing activity that may have resulted in oversharing.
- Sign in to the Microsoft Purview portal .
- Navigate to Solutions, Audit.
- Create a new audit search.
- Select the applicable SharePoint sharing and access activities available in the Activitie s – friendly names filter, such as activities for sharing a file, folder, or site; creating sharing links; and changing permissions
- Specify the date range and users if required.
- Run the search .
Review the results to identify unexpected sharing events or permission changes that require investigation, and then verify the folder’s current permissions in SharePoint.
### Method 5: Review Site Sharing Settings
A site’s sharing configuration determines how folders within the site can be shared. Reviewing these settings helps identify sites where oversharing is more likely.
- Sign in to the SharePoint admin center .
- Go to Sites , Active sites , select the site, open the Settings tab , and select More sharing settings.
- Anyone links
- ­New and existing guests
- ­Existing guests only
- ­Only people in your organization
- If the site permits broad sharing, review folders within the site to ensure they have not been shared more widely than intended.
## How Lepide Helps
The Lepide Data Security Platform simplifies the process of finding SharePoint folders that may be accessible to more users than necessary. Lepide Trust enables administrators to examine access at the folder level, including the users and groups with permissions, their permission levels, and how access is assigned. This information helps pinpoint folders with broad or unused access and supports decisions about which permissions should be removed.
The screenshot below shows the Excessive Permissions by Object Report available in Lepide Trust. Generate the report and examine each folder’s permission assignments to find users or groups whose access may no longer be justified. Administrators can then verify the findings with the relevant data owners before revoking unnecessary permissions.
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
SharePoint
### How to Get a SharePoint Site Permissions Report
### How to Identify Overshared SharePoint Sites
### How to See Who Accessed or Downloaded SharePoint Files

---

PAGE: How to Identify Overshared SharePoint Sites
FILE: how-to-identify-overshared-sharepoint-sites.html

# How to Identify Overshared SharePoint Sites
## On this page
- For SharePoint Server
- For SharePoint Online
- How Lepide Helps
Microsoft SharePoint is an excellent collaboration tool, enabling people to share documents, manage projects, and work together from virtually anywhere. However, although this improves productivity, it also increases the risk of oversharing sensitive information. Permissions can become complex, for example, when users are added to groups. This can result in confidential data being accessible to people who no longer need it or who should never have had access in the first place.
In this article, we will look at why oversharing in SharePoint presents a security risk, and how to identify overshared sites using both native methods and other auditing solutions.
## For SharePoint Server
### Method 1: Review Site Permissions
This method helps identify who has access to a SharePoint site and whether permissions have been assigned too broadly.
Please follow the steps below:
- Open the SharePoint site you want to review
- Click the Settings (gear) icon
- Select Site Settings
- Under Users and Permissions , click Site Permissions
- Site Owners
- Site Members
- Site Visitors
- Users who no longer require access
- Large groups that provide broad access
- Users with Full Control or Design permissions who may not need them
- Accounts that have been assigned permissions directly instead of through groups
### Method 2: Review Permission Inheritance
Oversharing often occurs when sites or libraries stop inheriting permissions and administrators forget to review the unique permissions.
The steps to check this are as follows:
- Open the SharePoint site .
- Navigate to Settings , Site Settings , Site Permissions .
- Check whether the site displays “This site inherits permissions from its parent” or “This site has unique permissions”.
- Document libraries
- Lists
- Folders (where applicable)
- Individual documents with unique permissions (where applicable)
- Verify that each unique permission assignment is still required.
### Method 3: Review SharePoint Groups
SharePoint groups are commonly used to manage permissions. Reviewing their membership can reveal excessive access.
- Go to Settings , Site Settings , People and Groups .
- Owners
- Members
- Visitors
- Custom groups
- Former employees
- Contractors
- Temporary users
- Unexpected members
- Groups containing an unusually large number of users
### Method 4: Review Active Directory Security Groups
Many SharePoint Server environments assign permissions to Active Directory groups rather than individual users.
- Identify any Active Directory security groups listed under Site Permissions.
- Open Active Directory Users and Computers .
- Locate the security group.
- Review the group’s membership.
- Inactive accounts
- Nested security groups
- Users who no longer need access
- Remove unnecessary members where appropriate.
### Method 5: Use PowerShell
PowerShell allows administrators to review permissions across multiple sites more efficiently.
- Open the SharePoint Management Shell as an administrator.
- Connect to the SharePoint farm .
- Site collections
- Sites
- ­Users
- Permission assignments
- Sites, libraries, folders, and files with unique permissions
- Export the results to CSV if required.
- Sites with excessive permissions
- Direct user permissions
- Large security groups
- Users with Full Control
## For SharePoint Online
This is the quickest way to identify who currently has access to a SharePoint Online site.
- Click the Settings (gear) icon.
- Select Site permissions .
- Select Advanced permissions settings (if available) for additional details.
- Users with direct permissions
- Large Microsoft 365 groups
- External users and guest accounts
### Method 2: Review External Sharing Settings
External sharing is one of the most common sources of oversharing in SharePoint Online.
- Sign in to the SharePoint Admin Center
- Select Sites , Active sites
- Choose the site you want to review.
- Open the Policies tab
- Review the site’s External sharing setting .
- ­Anyone links
- ­New and existing guests
- ­Existing guests only
- ­Internal users only
- Compare the site’s sharing configuration with your organization’s sharing policy.
### Method 3: Review Site Access in the SharePoint Admin Center
The SharePoint Admin Center provides a centralized view of site ownership and sharing settings.
- Open the SharePoint Admin Center
- Go to Sites , Active sites
- Select a site
- Site owners
- Site administrators
- ­Connected Microsoft 365 Group
- ­Site sharing settings
- Verify that ownership and administrative access are appropriate.
### Method 4: Review Microsoft Purview Audit Logs
Audit logs help identify recent sharing activities and permission changes that may have resulted in oversharing.
- Sign in to the Microsoft Purview portal
- Navigate to Solutions , Audit
- Create a new audit search
- ­Shared file
- ­Shared folder
- ­Sharing link created
- ­Sharing settings changed
- Specify the desired date range and users (optional)
- Run the search
Review the results for unexpected sharing events or permission changes that may require investigation. Note that Microsoft Purview Audit records sharing and permission change events but does not provide a complete inventory of current site permissions, so it should be used alongside permission reviews.
These methods provide a practical workflow for identifying potentially overshared SharePoint sites using native capabilities in both SharePoint Server and SharePoint Online. However, because permissions, inheritance, sharing settings, and audit logs must be reviewed separately, identifying overshared sites across large environments can be time-consuming.
## How Lepide Helps
A more efficient way to identify overshared SharePoint sites is to use the Lepide Data Security Platform . Lepide provides a centralized view of SharePoint permissions, enabling you to see who has access to sites, files, and folders, identify users with excessive permissions and uncover overexposed data that may increase security risk. AI-powered permissions analysis helps detect unnecessary or elevated access, making it easier to enforce least privilege and reduce the risk of unauthorized data exposure.
The screenshots below show examples of Lepide’s predefined permissions reports, which help administrators review SharePoint permissions and identify excessive access. These reports are generated from Lepide Trust . Simply select a date range and click Generate Report to produce the reports.
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
SharePoint
### How to Get a SharePoint Site Permissions Report
### How to Identify Overshared SharePoint Folders
### How to See Who Accessed or Downloaded SharePoint Files

---

PAGE: Identify Suspicious Insider Activity using Active Directory
FILE: how-to-identify-suspicious-insider-activity-using-active-directory.html

# Identify Suspicious Insider Activity using Active Directory
## On this page
- Identify Suspicious Insider Activities Using Event Logs
- Identify Suspicious Insider Activities Using Lepide Auditor
Insider threats often prove to be more difficult to defend against than external ones as often insider threats are completely unintentional. However, monitoring events such as user logons, critical files access, privileged accounts, and so on can be an effective way to detect suspicious user activity.
Native Active Directory auditing tools can be used to monitor logon activity, but it is a time-consuming and often complex task. Lepide Auditor overcomes the limitations of native auditing by giving you the visibility you need to detect and react to insider threats quickly and efficiently. This article looks at two ways to identify suspicious insider activity by monitoring logon activity and identifying privileged user accounts and explains two methods to do this:
## Identify Suspicious Insider Activities Using Event Logs
### Monitoring Active Directory Logon Activities
- Open Server Manager on Windows server.
- From the Tools menu, open the Group Policy Management console.
- Go to Forest, Domain, Your Domain, Domain Controllers .
- You can either edit an existing group policy object or create a new one.
- In the Group Policy Editor, navigate to Computer Configuration, Policies, Windows Settings, Security Settings, Local Policies, and Audit Policy .
- In Audit Policy, select Audit logon events and enable Success and Failure auditing .
- Go back to Computer Configuration. Navigate to Windows Settings, Security Settings, Advanced Audit Policy Configuration, Audit Policies, Logon/Logoff .
- Next, enable Success and Failure auditing for Audit Logon, Audit Logoff, and Audit Special Logon .
- Open the Group Policy Management console and select the GPO that you have edited or created. Under Security Filtering, add the users whose logons need to be tracked. You can also choose to audit every domain user’s logon by selecting All Users. To audit, a group of domain users, the specific group(s) can be added.
- Open Event Viewer and navigate to Windows logs, Security .
- Look for the event IDs: Event ID Description 4624 Account was successfully logged on 4634 Account was successfully logged off 4647 User initiated logoff 4672 Special logon 4800 Workstation was locked 4801 Workstation was unlocked
Event ID | Description
4624 | Account was successfully logged on
4634 | Account was successfully logged off
4647 | User initiated logoff
4672 | Special logon
4800 | Workstation was locked
4801 | Workstation was unlocked
- Click Filter Current Log on the right side to filter the logs based on event IDs or the time range for which the information is required.
- System admins then need to search through the list of logon times and identify any suspicious patterns. This is a tedious and error-prone process as there are high chance that some logs may be overlooked.
### Audit Privileged User Accounts Activities
- ­Users/groups who are members of any of the administrative groups.
- ­Users/groups who inherit administrative privileges through their Organizational Unit.
- ­Local user accounts and service accounts that may have received administrative privileges locally on domain controllers.
- ­Users who have the privileges to reset passwords and unlock the accounts of domain users.
- ­Users who have administrative privileges through which they can access Service Accounts.
- ­Users who have ‘write’ access to Group Policy Objects related to domain controllers.
- ­Users who have access to any application that manages Active Directory.
- ­Users who are administrators of the Virtual System Environment.
- You can list all the privileged users by using Active Directory Users and Computers, and the Group Policy Management Console.
- Under the Manage tab, open the Group Policy Management console.
- In the Group Policy Editor, navigate to Computer Configuration, Policies, Windows Settings, Security Settings, Local Policies, Audit Policy .
- The Audit Policy lists all its sub-policies on the right-hand side of the screen, as shown in the example below.
- Select the policies you want to enable for both its successful and failure events. In the event of multiple failures, the organization can initiate security protocol, if necessary.
- Click Apply and OK to close Properties window
- Launch Server Manager in your Windows Server instance.
- Under Manage , select Group Policy Management to launch the Group Policy Management console.
- Navigate to Computer Configuration, Windows Settings, Security Settings, Advanced Audit Policy Configuration, and System Audit Policies .
- Select the required Audit Policies you want to enable and select both Success and Failure events.
- Force audit policy subcategory settings to override audit policy category settings in Group Policy to make sure that basic auditing is disabled.
- Search using the Find option or create a custom view to display the events generated by a specific privileged account.
## Identify Suspicious Insider Activities Using Lepide Auditor
Lepide Auditor for Active Directory overcomes the complexity of the native method by providing a straightforward way to identify suspicious insider activity using Active Directory by using Logon/Logoff Reporting and the Object Modifications Report.
### Audit Logon Activities
Below are the steps to run the Failed Logon Report in Lepide Auditor:
- Click the User & Entity Behavior Analytics icon and select Active Directory Reports, Logon/Logoff Reports, Failed Logon
- Select a Date Range and click Generate Report
- The report is generated and can be sorted, filtered, grouped, saved, and exported.
### Privileged Account Monitoring
Follow the below-given steps to run the Object Modifications Report in Lepide Auditor
- Click the User & Entity Behavior Analytics icon and select Active Directory Reports, Active Directory Modification Reports, Object Modifications
- To see further detail about a specific object, click Details and the Details Window will be displayed
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
SQL
### How to Get User Permissions in SQL Server
### How to Track Login Password Changes in SQL Server
### How to View SQL Server Database File Locations

---

PAGE: Find Active Directory Account Lockout Source and Cause
FILE: how-to-identify-the-source-of-account-lockouts-in-active-directory.html

# Find Active Directory Account Lockout Source and Cause
## On this page
- How to Find Out the AD Account Lockout Source?
- How to Find Out the Cause of Account Lockout?
- Troubleshooting Tips
- How Lepide Account Lockout Examiner (Free Tool) Helps
- Frequently Asked Questions
An Active Directory account lockout occurs when failed authentication attempts reach the account lockout threshold configured in the applicable account lockout policy. The account remains locked until it is automatically unlocked after the configured duration or manually unlocked by an administrator, depending on the policy.
Quick Reference: Key Event IDs
Event ID | Description | Key Fields to Check
4740 | Account Lockout | Account That Was Locked Out, Caller Computer Name
4625 | Failed Logon | Account Name, Logon Type, Status, Sub Status, Source Network Address
4771 | Kerberos Pre-Authentication Failed | Account Name, Client Address, Failure Code
4776 | NTLM Credential Validation | Logon Account, Source Workstation, Error Code
Why Does an AD Account Get Locked Out Frequently?
Below are some of the common causes of frequent AD account lockouts:
- Cached Credentials – Outdated passwords stored in Windows Credential Manager or other applications that repeatedly attempt authentication against Active Directory.
- Service Accounts – Windows services configured with a user account that has an expired or changed password
- Scheduled Tasks – Automated tasks running with saved credentials that no longer match the current password
- Mobile Devices – Smartphones or tablets with saved Exchange/email credentials attempting to sync with old passwords
- Terminal Service Sessions – Disconnected RDP sessions that remain active with stale credentials
- Password Changes – Passwords changed in Active Directory but not updated in applications, services, or devices that continue attempting authentication with old credentials.
- Misconfigured Applications – Applications or authentication integrations repeatedly submitting invalid credentials, potentially triggering account lockouts.
- Brute-Force Attacks – Malicious attempts to guess passwords by systematically trying multiple combinations
Read more about common account lockout causes in detail.
Prerequisites
Before starting the troubleshooting process, ensure you have:
- An account with permission to read the Security event logs on the relevant domain controllers
- Access to Event Viewer on the domain controllers
- Advanced Audit Policy Configuration → Account Management → Audit User Account Management enabled for Success auditing on the domain controllers
## How to Find Out the AD Account Lockout Source?
If you already know which account is locked out, you can use its name to locate the relevant Event ID 4740 after completing Steps 1–3.
### Step 1: Identify the PDC Emulator
The domain controller holding the PDC Emulator role is the recommended starting point for investigating account lockouts using Event ID 4740. If the expected event is unavailable, check the Security logs on other domain controllers that may have processed the lockout.
To identify the PDC Emulator, run the following PowerShell command:
Get-ADDomain | Select-Object PDCEmulator
### Step 2: Open the Security Logs
On the identified domain controller, open Event Viewer and navigate to Windows Logs → Security .
### Step 3: Search for Event ID 4740
In Event Viewer, select Filter Current Log , enter 4740 in the Event IDs field, and click OK .
You can also specify a time range, such as the last hour, to narrow the results.
### Step 4: Find Out the Locked Account Whose Information is Required
Use the Find option in Event Viewer to search for the account name associated with the lockout.
### Step 5: Identify the Account Lockout Source
Open the relevant Event ID 4740 and review the Account That Was Locked Out section to identify the affected user.
The Caller Computer Name field identifies the computer reported in the lockout event. This may indicate the source of the failed authentication attempts, but further investigation may be required to identify the actual device, service, or application responsible.
## How to Find Out the Cause of Account Lockout?
To investigate the cause of an account lockout, examine related failed authentication events on the relevant domain controllers and, where necessary, the source computer.
- In Event Viewer, check for Event ID 4625 (failed logon). Also review Event ID 4771 (Kerberos pre-authentication failure) and Event ID 4776 (NTLM credential validation) on the relevant domain controllers, depending on the authentication method.
- In the Actions pane, click Find , enter the locked-out account name, and click Find Next to locate related authentication events.
- Look for failed authentication events recorded immediately before and around the account lockout time. Open the relevant events to examine their details.
- Review the Logon Type, Failure Reason, Status, Sub Status, Workstation Name, and Source Network Address fields in Event ID 4625, where available. The Caller Process Name field may help identify the process involved on the computer that recorded the event. Correlate these details with Event IDs 4771 or 4776 and investigate the identified device, service, or application to determine the underlying cause.
## Troubleshooting Tips
- If Event ID 4740 is missing: Verify that Audit User Account Management (Success) is enabled under Computer Configuration > Policies > Windows Settings > Security Settings > Advanced Audit Policy Configuration > Account Management. Also check the Security logs on other relevant domain controllers.
- If Caller Computer Name is blank or unknown: The originating device may not have been identified in the lockout event. Correlate Event IDs 4625, 4771, and 4776 with the lockout time and check relevant VPN, RADIUS, or application logs where applicable.
- If lockouts continue after password reset: Clear cached credentials in Windows Credential Manager and check for scheduled tasks or services using the old password.
## How Lepide Account Lockout Examiner (Free Tool) Helps
Lepide Account Lockout Examiner Free Tool generates Account Lockout Reports where complete information about the event is displayed in a single row. When you right-click on any event, the context menu will give you the following options; “Unlock”, “Reset Password” and “Investigate”.
To run the Account Lockout Report:
- From the States & Behavior screen, expand the Active Directory component and click on Account Lockout Report
- Select a date range and click Generate Report
- The report is generated and can be grouped, filtered, saved and exported
### Unlock Account
Click on this option to unlock the chosen user account. Once done, it shows the following message.
### Reset Password
If you want to reset the users’ password, click on the “Reset Password” option. Enter the new password and then confirm it. Select the “User must change password at the next logon” option to force the user to change the password on the next logon.
### Investigate
In order to investigate how the user account was locked out click on the “Investigate” option in the context menu. After clicking on the “Investigate” button, “Lockout Investigator” window opens up. In this window, you can click on the “Generate Report” button to generate the report to view the reason behind the account lockout.
### The Security Implications of Account Lockouts
Account lockouts are generally a harmless and completely common occurrence. Users forget their passwords frequently. A lot is often made of the operational effects of account lockouts, including downtime, disruption, and consumption of IT resources. However, account lockouts can be a symptom of something more sinister.
Often, if there are a large number of account lockouts over a very small period of time it can be an indication of a brute force attack, where attackers might be using password-spreading techniques to gain access to resources.
So, account lockouts are not to be brushed off completely. And it’s worth making sure that you have a way of knowing whether the account lockouts you’re seeing are normal everyday behavior for your employees or the symptom of something darker at work.
With Lepide, you can learn what the normal behavior for your employees looks like, and receive real-time alerts whenever behavior deviates from this norm. You can also deploy any number of pre-defined threat models to automatically detect and react to threats such as brute force attacks, or password spraying.
## Frequently Asked Questions
Event ID 4740 records an Active Directory account lockout. The Caller Computer Name field may identify the computer associated with the lockout, but additional investigation may be required to confirm the actual source.
Check Event ID 4740 in the Security log on the PDC Emulator domain controller. The Caller Computer Name field may identify the source computer. If the information is missing or unclear, investigate related authentication events.
Event ID 4625 records failed Windows logon attempts. For Active Directory authentication failures, also check Event ID 4771 for Kerberos pre-authentication failures and Event ID 4776 for NTLM credential validation.
The PDC Emulator is the recommended starting point for investigating account lockouts. However, Event ID 4740 may also be recorded on other domain controllers involved in processing the lockout.
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
SharePoint
### How to See Who Accessed or Downloaded SharePoint Files
### How to Check Who Deleted a File on SharePoint
### How to Audit SharePoint Permissions and Access Changes

---

PAGE: Active Directory Users & Computers (ADUC) Installation Guide
FILE: how-to-install-active-directory-users-and-computers-aduc.html

# Active Directory Users & Computers (ADUC) Installation Guide
## On this page
- What is Active Directory Users and Computers (ADUC)?
- How to Enable AD Users and Computers
- How to Install ADUC on a Windows Member Server
- How Lepide can Help with Active Directory Auditing
## What is Active Directory Users and Computers (ADUC)?
The Active Directory Users and Computers (ADUC) Microsoft Management Console (MMC) snap-in is one of the main tools used for managing Active Directory domains. The ADUC snap-in is used to perform typical domain administration tasks and manage users, groups, computers, and Organizational Units in the Active Directory domain.
### Basic Functionalities of Active Directory Users and Computers (ADUC):
- Reset user accounts
- Add users to security groups
- Create and delete organizational units (OUs)
- Change passwords
- Create and manage computers, groups and users together with their attributes
- Assign FSMO roles like RID Master, PDC Emulator and Infrastructure Master to domain controllers
- Delegate control of objects
- Define advanced security and auditing in Active Directory
## How to Enable AD Users and Computers
Please note: Active Directory domain controllers (DCs) will have ADUC installed by default.
To manage servers and other computers remotely, Remote Server Administration Tools (RSAT) for Windows, which includes ADUC, will need to be installed. Note that RSAT can only be installed on computers that are running either the Professional or Enterprise versions of Windows.
RSAT enables administrators to run snap-ins and tools to control features, roles and role services on a remote server or other computer. RSAT comes bundled with the operating system starting with Windows Server 2008 R2. For earlier versions of Windows Server, as well as Windows 7 and Windows 8, RSAT is available as a package for download with installation instructions.
The remote administration tools included in the RSAT package include the following:
- Active Directory Users and Computers (ADUC) – widely used by system administrators to create and manage Active Directory objects
- Active Directory Administrative Center – used to manage the AD trash can and password policies and to display PowerShell history
- Active Directory Module for Windows PowerShell – provides PowerShell cmdlets for administering AD
- Active Directory Domains and Trusts – allows you to manage functional level, forest functional level and user principal names (UPNs), as well as trusts between forests and domains
- Active Directory Sites and Services – lets you view and manage your sites and services
- ADSI Edit – provides some functionality for managing AD objects, though most experts recommend using ADUC
## How to Install ADUC on a Windows Member Server
To install ADUC, use the wizard in Server Manager, a management tool included with Windows Server. The steps to run the wizard are as follows:
- Click the Windows Start button and enter Server Manager in the search box. Then click the Server Manager icon
- To open the Wizard, click Add roles and features from the Manage menu
- The first page explains what the Wizard can do together with the prerequisites. Click Next to continue.
- Here, select Role-based or feature-based installation and click Next
- Select either a server from the server pool or a virtual hard disk. Click Next
- The next page lists the roles you could install. We can skip this and click Next
- On the next page, select Remote Server Administration Tools and AD DS and AD LDS Tools , which will automatically select the other Active Directory management tools. Click Next
- The next page displays a summary of the tools being installed. Select the Restart the destination server automatically if required checkbox because some of the roles and features require a server restart
- Click Install to start the installation
- After the installation is complete, open Server Manager and click the Tools menu to see the installed tools. The following screenshot shows Active Directory Users and Computers along with other management tools
### Installing ADUC for Windows 10 Version 1809 and Above
- Click the Start menu and then click Settings , Apps
- Click Optional Features and then click Add a feature
- Click RSAT: Active Directory Domain Services and Lightweight Directory Services Tools
- Click Install
When the installation is complete, you will see a new item in the Start menu under Windows Administrative Tools.
### Install ADUC using the command line
Alternatively, if you’re using Windows 10 version 1809 or later, you can install ADUC from the command line as follows:
- Click Start , type cmd and press Enter
- Run the following commands: dism /online /enable-feature /featurename:RSATClient-Roles-AD dism /online /enable-feature /featurename:RSATClient-Roles-AD-DS dism /online /enable-feature /featurename:RSATClient-Roles-AD-DS-SnapIn
### Installing ADUC for Windows 8 and Windows 10 Version 1803 and Below
- Download Remote Server Administrator Tools for Windows 10 version 1803 and below from the Microsoft Download Center and install it.
- From the Windows Start menu, click Control Panel , Programs .
- From Programs and Features , click Turn Windows features on or off .
- Scroll down in the list of features and expand Role Administration Tools , AD DS and AD LDS Tools . Check the AD DS Tools box and click OK .
- Once the system has installed the tools, click Restart now .
- When the installation is complete, the folder Windows Administrative Tools will appear in the Start menu, and ADUC will be in this folder.
## How Lepide can Help with Active Directory Auditing
Lepide Auditor for Active Directory provides a scalable way of auditing changes made to configurations and permissions. The Lepide Solution provides answers to the important “who, what, where, and when” Active Directory auditing questions to help you bolster security, speed up investigations, mitigate the risks of privilege abuse and meet compliance requirements.
If you’d like to see how the Lepide Data Security Platform can audit Active Directory, schedule a demo with one of our engineers today.
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
Microsoft 365
### How to Investigate Risky Sign-ins in Microsoft Entra ID
### What is Entra ID Sign-in Error Code 50126?
### How to Find Admin Users in Microsoft 365

---

PAGE: How to Investigate Risky Sign-ins in Microsoft Entra ID
FILE: how-to-investigate-risky-sign-ins-in-microsoft-entra-id.html

# How to Investigate Risky Sign-ins in Microsoft Entra ID
## On this page
- What Counts as a Suspicious Sign-In in Microsoft Entra ID?
- Native Methods to Investigate Suspicious Sign-Ins in Microsoft Entra ID
- How Lepide Helps You Investigate Suspicious Sign-Ins Faster
- Frequently Asked Questions
Have you noticed risky sign-ins in your Microsoft Entra ID (Microsoft 365 environment) coming from unexpected locations, new devices, or at unusual times?
These aren’t simply anomalies hidden in a log file; in fact, they can be the first and only indication that an account has been compromised.
As a result, your data might be at risk.
Investigating suspicious sign-ins helps administrators distinguish between legitimate authentication attempts and those that require immediate action to prevent unauthorized access.
- What counts as a risky sign-in in Microsoft Entra ID
- Two native methods for investigating suspicious sign-ins using the Microsoft Entra Admin Center and PowerShell
- Where native tools fall short during a thorough investigation
- How Lepide helps detect, investigate, and respond to suspicious sign-ins faster with real-time alerts and complete audit trails.
## What Counts as a Suspicious Sign-In in Microsoft Entra ID?
Microsoft Entra ID Protection evaluates sign-ins against a set of risk signals, including:
- Anonymous IP Address: Logins originating from IP addresses related to anonymizing proxy servers, virtual private networks (VPNs) used to hide a login’s identity, or Tor exit nodes.
- Impossible Travel: A user signs in from two geographically distant locations within a timeframe that makes legitimate travel impossible.
- Leaked Credentials: Microsoft detects that the user’s credentials have been exposed in known credential leak datasets.
- Password Spray Activity: Repeated attempts to authenticate to multiple accounts using commonly used passwords.
- Malicious IP Address: IPs previously linked to high volumes of failed authentication attempts.
## Native Methods to Investigate Suspicious Sign-Ins in Microsoft Entra ID
Microsoft Entra ID provides two native methods for investigating Microsoft 365 sign-in activity: the Microsoft Entra Admin Center and PowerShell.
### Method 1: Using the Microsoft Entra Admin Center
The Microsoft Entra Admin Center provides the quickest way to review sign-in activity and identity risk information, making it the first place administrators typically investigate suspicious authentication events.
Permissions Required: Appropriate Microsoft Entra role (such as Security Reader or Security Administrator) and Microsoft Graph permissions (for example, AuditLog.Read.All and, where applicable, IdentityRiskyUser.Read.All or IdentityRiskEvent.Read.All).
Steps to Investigate Suspicious Sign-In Activity:
- Sign in to the Microsoft Entra Admin Center
- Navigate to Identity > Monitoring & Health > Sign-In logs to view every sign-in attempt, including its status, IP address, location, device, and application used.
- For risk-specific data , go to Identity > Protection > Risky users to see full details, such as IP address, location, device, application, Conditional Access Status, and the exact risk detection that triggered the flag.
- Confirm Compromised: Select this option if the sign-in was not performed by the legitimate account owner. This confirms the account has been compromised and updates Microsoft Entra ID’s risk assessment.
- Confirm Safe: Select this option if the sign-in was legitimate. This mitigates the associated risk and helps improve Microsoft’s future risk-detection accuracy.
- From the Risky users report, you can also reset the password , block sign-in , or dismiss user risk , depending on your findings.
### Method 2: Using PowerShell
For administrators who prefer scripting, need to automate investigations, or want to integrate sign-in data with external tools such as SIEM platforms, the Microsoft Graph PowerShell SDK offers a faster, more flexible approach.
Permissions Required: Global Administrator, Security Administrator, Security Reader, Global Reader, or Reports Reader (with the appropriate Microsoft Graph API permissions).
Steps to Investigate Suspicious Sign-In Activity
- Install and Connect to Microsoft Graph: Install the required Microsoft Graph PowerShell modules and connect to Microsoft Graph.
- Retrieve Sign-In Logs: Retrieve risky sign-in data using the Microsoft Graph Identity Protection API (for example, Get-MgRiskyIdentityProtectionRiskySignIn)
- Retrieve Risky Sign-In: Retrieve risky sign-in logs to view sign-in events that Microsoft Entra ID has identified as potentially risky. These logs include risk detections and help investigators identify suspicious authentication attempts, such as sign-ins from unfamiliar locations, anonymous IP addresses, or other indicators of compromise.
## How Lepide Helps You Investigate Suspicious Sign-Ins Faster
While Microsoft Entra ID Protection identifies risky sign-ins, security teams often need additional context to determine whether an event represents a genuine threat or legitimate user activity. Lepide Entra ID Auditor simplifies this investigation by presenting successful and failed sign-ins in searchable, centralized reports that capture the who, what, when, and where of every authentication event.
Using Lepide, administrators can quickly review sign-in activity, identify failed login attempts, view the originating IP address, and filter authentication events by user, time period, operation, or criticality. This makes it easier to investigate suspicious sign-ins without manually searching through multiple native audit logs.
With Lepide, organizations can:
- View successful and failed sign-in events in centralized, searchable reports.
- Filter authentication events by user, date, operation, IP address, and criticality to accelerate investigations.
- Receive real-time alerts for suspicious authentication activity.
- Search historical sign-in data to support incident response and forensic investigations.
- Generate compliance-ready reports for security audits and post-incident reviews.
- Correlate suspicious sign-ins with identity changes, privilege modifications, and other Microsoft Entra ID audit events for additional investigation context.
Beyond sign-in investigations, Lepide also provides comprehensive auditing for Microsoft Entra ID, enabling organizations to monitor user and group changes, role assignments, administrative activities, and other identity events from a single console.
## Frequently Asked Questions
Administrator roles such as Global Administrator,Security Administrator, Security Reader, Reports Reader, or Global Reader are usually needed, along with the appropriate Microsoft Entra ID Protection licensing.
No. Risky sign-ins reports are strictly for administrators who have the necessary permissions in Microsoft Entra ID, so users cannot see their own.
Yes, the Microsoft Graph PowerShell module enables administrators to retrieve risky users and sign-in records not only for automating tasks but also for reporting and conducting large-scale investigations.
Native tools provide valuable visibility but often require administrators to switch between multiple reports, manually correlate authentication events with configuration changes, and work within audit log and risk data retention limits based on licensing.
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
Microsoft 365
### How to Monitor Mailbox, Teams, and OneDrive Activity
### How to Track Permission and Configuration Changes in Microsoft 365
### How to Audit User Activities Across Microsoft 365

---

PAGE: How to List and Filter Users in Entra ID using PowerShell
FILE: how-to-list-and-filter-users-in-entra-id-using-powershell.html

# How to List and Filter Users in Entra ID using PowerShell
## On this page
- Using PowerShell
- How Lepide Auditor Helps
It is a crucial requirement for administrators to regularly monitor and track Active Directory account activity for Microsoft 365 to maintain security, compliance, and operational control. This can include retrieving a list of all users from a tenant based on filter conditions like, “job title” or “department” or it could be to prevent malicious users causing a data breach. In this case it is essential to always be looking for any activity that deviates from normal as this could be indicative of an attack. Users with sufficient administrative rights can create any number of user accounts and these accounts can then be used to manipulate or steal sensitive data.
While the Microsoft 365 Admin Center or Entra portal can provide a list of all users, these options currently lack the feature to apply filters based on specific requirements.
So, if you need a list of all users belonging to the Finance department, you would need to export all users to a spreadsheet and apply a filter on the “Department” column there. This is quite laborious, especially when dealing with many users.
This article will guide you on how to retrieve users based on specific filter conditions firstly using PowerShell and then looking at a more straightforward approach using Lepide Auditor.
## Using PowerShell
To retrieve Microsoft Entra ID users based on specific filter conditions, you can use the Microsoft Graph PowerShell module. First, ensure that the Microsoft.Graph module is installed and active by running the following:
Install-Module Microsoft.Graph Import-Module Microsoft.Graph Connect-MgGraph
Once connected to Microsoft Graph, you can use various cmdlets to find and manage Entra ID users:
To display a full list of user accounts: Get-MgUser
To retrieve all users whose job title starts with ‘Accounts, such as Accounts Manager and Accounts Assistant: Get-MgUser -Filter "startsWith(jobTitle, 'Accounts')"
To retrieve all users whose department is Finance: Get-MgUser -Filter "department eq 'Finance'"
To get all users whose country equals UK: Get-AzureADUser -Filter "Country eq 'UK'"
## How Lepide Auditor Helps
Generating a list of user accounts in this way by running PowerShell cmdlets can be complex and time consuming and requires a good knowledge of PowerShell scripting. An alternative solution is to use Lepide Auditor for Entra ID and run the All Users Report.
To run this report:
- From the Web Console Home Screen, select Lepide Auditor
- From the list of reports, expand Azure AD, then expand State in Time Reports
- Select the All Users Report
- Apply any filters as required
- Click Generate Report
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
PowerShell
### How to Check AD User Account Status using PowerShell
### How to Use Remove-Item PowerShell cmdlet to Delete Files
### How to Get an Access Control List (ACL) for Folders and Subfolders

---

PAGE: PowerShell to List Scheduled Tasks on Windows Machines
FILE: how-to-list-scheduled-tasks-on-windows-machines-with-powershell.html

# List Scheduled Tasks on Windows Machines with PowerShell
## On this page
- How to Use PowerShell
- How Lepide Helps
The Active Directory account lockout policy is designed to safeguard user accounts from unauthorized access by disabling them if an incorrect password is entered repeatedly within a specific period. However, scheduled tasks and services that use domain user credentials to perform actions are one of the main causes of Active Directory account lockouts.
Trying to track the causes of these issues using Task Manager can be a very difficult process as services and scheduled tasks are stored and displayed separately.
A solution to this is to use command line tools with PowerShell to list scheduled tasks. The Get-ScheduledTask cmdlet from the scheduledtasks module will list all task names and other general information depending on the parameters used. Combining this with the Get-ScheduledTaskInfo cmdlet will provide information, such as last and next run times. However, neither of these cmdlets shows you the username; to get that information, you need to use schtasks.exe in your script.
By using a PowerShell script, you can also query remote computers by using the invoke-command cmdlet which is required for your script to work on a remote Windows Server or workstation. You also must have PSRemoting enabled across your Active Directory (AD). However, it is important to note that this will add to your attack surface, reducing your overall security.
## How to Use PowerShell
Please follow below steps:
- Open the PowerShell ISE and create a new file with the following PowerShell script, being sure to input your own computer name and output path: $cred = Get-Credential $comp = "PDC" $session = New-PSSession -ComputerName $comp -Credential $cred $script = { "Services:" Get-WmiObject win32_service -ErrorAction Stop| where {$_.StartMode -like 'Auto' -and $_.Startname -notlike '*local*' -and $_.Startname -notlike '*NT AU*'}| Select-Object Name, DisplayName, State, StartMode, StartName | Format-Table -Property * -AutoSize| Out-String -Width 4096 # To output to CSV, add this string to the previous command: | Export-Csv c:\Out\filename.csv - NoTypeInformation "ScheduledTasks" schtasks.exe /query /V /FO CSV | ConvertFrom-Csv | Where { $_.TaskName -ne "TaskName" -and $_.TaskName -like "*powershell*"}|Select-Object @{ label='Name'; expression={split-path $_.taskname -Leaf} }, Author ,'run as user','task to run'| Format-Table -Property * -AutoSize| Out-String -Width 4096 # To export to CSV, add this string to the previous command: | Export-Csv c:\Out\filename.csv - NoTypeInformation } Invoke-Command -Session $session -ScriptBlock $script
$cred = Get-Credential $comp = "PDC" $session = New-PSSession -ComputerName $comp -Credential $cred $script = { "Services:" Get-WmiObject win32_service -ErrorAction Stop| where {$_.StartMode -like 'Auto' -and $_.Startname -notlike '*local*' -and $_.Startname -notlike '*NT AU*'}| Select-Object Name, DisplayName, State, StartMode, StartName | Format-Table -Property * -AutoSize| Out-String -Width 4096 # To output to CSV, add this string to the previous command: | Export-Csv c:\Out\filename.csv - NoTypeInformation "ScheduledTasks" schtasks.exe /query /V /FO CSV | ConvertFrom-Csv | Where { $_.TaskName -ne "TaskName" -and $_.TaskName -like "*powershell*"}|Select-Object @{ label='Name'; expression={split-path $_.taskname -Leaf} }, Author ,'run as user','task to run'| Format-Table -Property * -AutoSize| Out-String -Width 4096 # To export to CSV, add this string to the previous command: | Export-Csv c:\Out\filename.csv - NoTypeInformation } Invoke-Command -Session $session -ScriptBlock $script
- Run the script using the credentials for an account that has administrator rights on the local computer in question.
## How Lepide Helps
An alternative, more straightforward solution, which requires no knowledge of PowerShell, is to use the All Schedule Task Modification on Domain Controller Report included as part of the Lepide Data Security Platform . This report lists all tasks which have been modified and shows what the modification was. This report can be exported to CSV, PDF or MHT format.
The steps below explain how to run this report:
- Select Lepide Auditor, Reports
- From here, expand Active Directory Reports
- Select the All Schedule Task Modification on Domain Controller Report
- Select Generate Report
The report is generated and can be filtered, sorted and exported to CSV and PDF format
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
PowerShell
### How to Check AD User Account Status using PowerShell
### How to List and Filter Users in Entra ID using PowerShell
### How to Use Remove-Item PowerShell cmdlet to Delete Files

---

PAGE: How to List User Roles in SQL Server
FILE: how-to-list-user-roles-in-sql-server.html

# How to List User Roles in SQL Server
## On this page
- Listing SQL Server Roles for a User
- Listing Database Roles in SQL Server for a User
- How Lepide Auditor Helps Audit SQL Server
Roles within Microsoft SQL Server help database administrators manage permissions to structured data. Server-level roles, as their name suggests, grant access server-wide. Each SQL database can also have its own unique permissions and roles.
To maintain security and comply with many regulations, including PCI DSS and HIPAA, you need to have visibility over all server and database roles assigned to each user, and that can prove to be a complex task using native tools.
Server-level settings, such as server roles, permissions, user credentials, and dependencies are stored in the master database. Using the server_principals system view, you can see data for all the types of server principals:
- S = SQL login
- U = Windows login
- G = Windows group
- R = Server role
- C = Login mapped to a certificate
- K = Login mapped to an asymmetric key
- The public role sets the basic default permissions for all server users; it is assigned to every user automatically.
- The sysadmin role grants administrative privileges on all server databases and assets.
- Anyone with the db_owner role can perform all configuration and maintenance activities on the database.
To see database roles, however, you need to go to the database_principals system view. You can use stored procedures to build custom reports, but you will have to use queries to do this. For example, server-level role membership info is stored in the server_role_members system view of the master database. As IDs for principals are linked, you can get a summary of SQL Server user roles with a query by joining sys.server_principals with master.sys.server_role_members linked by ID number.
Users can view their own server role membership and the principal ID of each member of the fixed server roles, but to be able to view all server role memberships, additional permissions or membership in the securityadmin fixed server role are required.
To gather database-level information, you have to query SQL Server database roles on each database individually, which can be quite time consuming. Also, keep in mind that roles can be nested: database users, application roles and other database roles can be members of a database role.
## Listing SQL Server Roles for a User
- Start Microsoft SQL Server Management Studio (MSSMS)
- From the File menu, click Connect Object Explorer
- ­In the Server type list box, select Database Engine
- ­In the Server name text box, type the name of the SQL cluster server
- ­In the Authentication list box, choose your SQL Server Authentication method and specify the credentials to use. If you do not want to re-type the password every time you connect to the server, check Remember password
- Click Connect
- Upon connection, click New Query and paste the following script into the query field: SELECT r.name as Role, m.name as Principal from master.sys.server_role_members rm inner join master.sys.server_principals r on r.principal_id = rm.role_principal_id and r.type = 'R' inner join master.sys.server_principals m on m.principal_id = rm.member_principal_id where m.name = 'ENTERPRISE\username'
SELECT r.name as Role, m.name as Principal from master.sys.server_role_members rm inner join master.sys.server_principals r on r.principal_id = rm.role_principal_id and r.type = 'R' inner join master.sys.server_principals m on m.principal_id = rm.member_principal_id where m.name = 'ENTERPRISE\username'
- Click Execute
- Review the list of server-level roles and principals (member names) in the query execution results:
## Listing Database Roles in SQL Server for a User
- On the File menu, click Connect Object Explorer
- ­In the Authentication list box, choose your SQL Server Authentication method and specify the credentials to use. If you do not want to re-type the password every time you connect to the server, tick Remember password
- Upon connection, select the Database you need to query for user roles
- Click New Query and paste the following script into the query field: SELECT roles.principal_id AS RolePrincipalID, roles.name AS RolePrincipalName, database_role_members.member_principal_id AS MemberPrincipalID, members.name AS MemberPrincipalName FROM sys.database_role_members AS database_role_members JOIN sys.database_principals AS roles ON database_role_members.role_principal_id = roles.principal_id JOIN sys.database_principals AS members ON database_role_members.member_principal_id = members.principal_id; GO
SELECT roles.principal_id AS RolePrincipalID, roles.name AS RolePrincipalName, database_role_members.member_principal_id AS MemberPrincipalID, members.name AS MemberPrincipalName FROM sys.database_role_members AS database_role_members JOIN sys.database_principals AS roles ON database_role_members.role_principal_id = roles.principal_id JOIN sys.database_principals AS members ON database_role_members.member_principal_id = members.principal_id; GO
## How Lepide Auditor Helps Audit SQL Server
In summary, getting comprehensive information on current user roles with native tools can be extremely complex.
An alternative solution is to use the Lepide Auditor for SQL Server . This solution provides you with a simple means of seeing who, what, where, and when changes are made to your SQL servers and can automatically send you real-time or threshold-based alerts and detailed reports when needed. It even helps you keep track of the overall health of your SQL Servers.
Lepide SQL Server Reports
Here are two examples of SQL Server Reports from the Lepide Data Security Platform. The first is the All Server Object Changes Report and the second is the All Database Object Changes Report.
The information these reports show includes Who made a change, When it was made, the specific Operation carried out and Where from.
The reports can be filtered, grouped and exported.
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
SQL
### How to Get User Permissions in SQL Server
### How to Track Login Password Changes in SQL Server
### How to View SQL Server Database File Locations

---

PAGE: How to Find Inactive User Accounts in Active Directory
FILE: how-to-manage-inactive-accounts-in-active-directory.html

# How to Find Inactive User Accounts in Active Directory
## On this page
- How to List Inactive User and Computer Accounts using Native Methods
- How to Find Stale Privileged Accounts in Active Directory Using PowerShell
- How to Manage Inactive User and Computer Accounts using Native Methods
- Disadvantages of Using the Native Methods
- The Lepide Inactive User Reporter Freeware Tool
- Frequently Asked Questions
An inactive user account in Active Directory is an account that has not been used to log in for a specified period, typically 30, 60, or 90 days. In organizations comprising thousands or even hundreds of thousands of user accounts and computer objects, how can you be expected to effectively find and manage inactive user accounts in Active Directory?
Quick Answer: There are three native methods to find potentially inactive accounts in Active Directory:
- dsquery – A command-line tool that queries AD for inactive accounts using a threshold expressed in weeks (e.g., dsquery user -inactive 2 for approximately 14 days).
- PowerShell – Uses the Get-ADUser and Get-ADComputer cmdlets with the Active Directory module for more flexible queries and CSV export capabilities.
- Active Directory Users and Computers (ADUC) – Uses Custom Search and an LDAP filter based on lastLogonTimestamp to find potentially inactive users through a graphical interface.
Common Inactivity Thresholds:
- 30 days – A shorter threshold for identifying potentially inactive accounts.
- 60 days – A moderate threshold that allows for longer periods of inactivity.
- 90 days – A longer threshold that may help reduce false positives for infrequently used accounts.
Inactive user accounts can be a security risk because they may still have access to resources or systems, and their credentials may be compromised without being noticed.
According to Lepide’s 2026 analysis of 10 live production environments, 9 out of 10 organizations (90%) had enabled inactive accounts in Active Directory. The median organization had 607 such accounts, while the highest recorded count was 1,421. Additionally, 80% of the environments contained accounts that had been dormant for multiple years, and 40% contained accounts that had never logged on.
Active Directory user and computer accounts can become obsolete for many reasons; including long leaves or employees quitting an organization. Disabling and removing unused or stale user and computer accounts in your organization, helps to keep Active Directory safe and secure from insider attacks.
This article explains the steps to handle inactive accounts by using native methods and by using Lepide’s AD Inactive User Reporter free tool.
## How to List Inactive User and Computer Accounts using Native Methods
The inactivity threshold for user and computer accounts varies depending on an organization’s security policies and operational requirements. Common thresholds include 30, 60, and 90 days.
There are three native methods to find inactive accounts in Active Directory:
- Using dsquery
- Using PowerShell
- Using Active Directory Users and Computers (ADUC)
### Method 1: Using dsquery
Follow these steps to find inactive accounts using dsquery:
- Open Command Prompt on a system with the AD DS command-line tools installed.
- Run the following command to get a list of inactive user accounts. The -inactive parameter specifies weeks , not days; 4 means approximately 28 days: dsquery user -inactive 4
dsquery user -inactive 4
- Run the following command to get a list of inactive computer accounts: dsquery computer -inactive 2
dsquery computer -inactive 2
### Method 2: Using PowerShell
Prerequisites
- Required Module: ActiveDirectory PowerShell module (available through RSAT or the relevant Windows Server feature).
- Permissions Needed: Read access to Active Directory user and computer objects for discovery. Disabling, moving, or deleting accounts requires the appropriate delegated permissions on the target objects; Domain Admin membership is not normally necessary.
- Supported Environment: A currently supported Windows Server or Windows client version with the Active Directory PowerShell module installed. Run the commands using an account with the required permissions.
### 2.1 – Get List of Inactive Active Directory User Accounts and Export to CSV
Follow these steps to identify potentially inactive Active Directory user accounts and export the results to CSV for further review.
- Open Windows PowerShell- Open Windows PowerShell on a system with the Active Directory PowerShell module installed.
- Find inactive Active Directory user accounts- Run the following script to identify user accounts that have not logged on within the specified inactivity period. The script also includes accounts with no recorded logon if they were created before the cutoff date. Import-Module ActiveDirectory $DaysInactive = 90 $CutoffDate = (Get-Date).AddDays(-$DaysInactive) $InactiveUsers = Get-ADUser -Filter * -Properties LastLogonDate,Enabled,whenCreated | Where-Object { ($null -ne $_.LastLogonDate -and $_.LastLogonDate -lt $CutoffDate) -or ($null -eq $_.LastLogonDate -and $_.whenCreated -lt $CutoffDate) } | Select-Object Name,SamAccountName,Enabled,LastLogonDate,whenCreated,DistinguishedName $InactiveUsers | Format-Table Name,SamAccountName,Enabled,LastLogonDate,whenCreated -AutoSize
Import-Module ActiveDirectory $DaysInactive = 90 $CutoffDate = (Get-Date).AddDays(-$DaysInactive) $InactiveUsers = Get-ADUser -Filter * -Properties LastLogonDate,Enabled,whenCreated | Where-Object { ($null -ne $_.LastLogonDate -and $_.LastLogonDate -lt $CutoffDate) -or ($null -eq $_.LastLogonDate -and $_.whenCreated -lt $CutoffDate) } | Select-Object Name,SamAccountName,Enabled,LastLogonDate,whenCreated,DistinguishedName $InactiveUsers | Format-Table Name,SamAccountName,Enabled,LastLogonDate,whenCreated -AutoSize
- Export inactive user accounts to CSV- Run the following commands in the same PowerShell session to export the results: New-Item -Path 'C:\Temp' -ItemType Directory -Force | Out-Null $InactiveUsers | Export-Csv -Path 'C:\Temp\Inactive_Users.csv' -NoTypeInformation
New-Item -Path 'C:\Temp' -ItemType Directory -Force | Out-Null $InactiveUsers | Export-Csv -Path 'C:\Temp\Inactive_Users.csv' -NoTypeInformation
- Review the exported CSV file- Open C:\Temp\Inactive_Users.csv in Microsoft Excel to review the identified accounts.
### 2.2 – Get List of Inactive Computer Accounts and Export to CSV
Follow these steps to identify potentially inactive Active Directory computer accounts and export the results to CSV for further review.
- Find inactive Active Directory computer accounts- Run the following PowerShell script to identify computer accounts that have not logged on within the specified inactivity period. The script also includes computer accounts with no recorded logon if they were created before the cutoff date. Import-Module ActiveDirectory $DaysInactive = 90 $CutoffDate = (Get-Date).AddDays(-$DaysInactive) $InactiveComputers = Get-ADComputer -Filter * -Properties LastLogonDate,Enabled,whenCreated | Where-Object { ($null -ne $_.LastLogonDate -and $_.LastLogonDate -lt $CutoffDate) -or ($null -eq $_.LastLogonDate -and $_.whenCreated -lt $CutoffDate) } | Select-Object Name,DNSHostName,Enabled,LastLogonDate,whenCreated,DistinguishedName $InactiveComputers | Format-Table Name,DNSHostName,Enabled,LastLogonDate -AutoSize
Import-Module ActiveDirectory $DaysInactive = 90 $CutoffDate = (Get-Date).AddDays(-$DaysInactive) $InactiveComputers = Get-ADComputer -Filter * -Properties LastLogonDate,Enabled,whenCreated | Where-Object { ($null -ne $_.LastLogonDate -and $_.LastLogonDate -lt $CutoffDate) -or ($null -eq $_.LastLogonDate -and $_.whenCreated -lt $CutoffDate) } | Select-Object Name,DNSHostName,Enabled,LastLogonDate,whenCreated,DistinguishedName $InactiveComputers | Format-Table Name,DNSHostName,Enabled,LastLogonDate -AutoSize
- Export inactive computer accounts to CSV- Run the following commands in the same PowerShell session to export the identified computer accounts: New-Item -Path 'C:\Temp' -ItemType Directory -Force | Out-Null $InactiveComputers | Export-Csv -Path 'C:\Temp\StaleComputers.csv' -NoTypeInformation
New-Item -Path 'C:\Temp' -ItemType Directory -Force | Out-Null $InactiveComputers | Export-Csv -Path 'C:\Temp\StaleComputers.csv' -NoTypeInformation
- Review the exported CSV file- Open C:\Temp\StaleComputers.csv in Microsoft Excel to review the identified computer accounts.
### Method 3- Using Active Directory Users and Computers (ADUC)
Active Directory Users and Computers (ADUC) lets administrators search for potentially inactive user accounts through a custom LDAP filter. Unlike PowerShell, ADUC does not calculate a rolling 30-, 60-, or 90-day inactivity cutoff automatically.
- Press Windows + R , type dsa.msc, and click OK to open Active Directory Users and Computers.
- Right-click the domain or organizational unit you want to search and select Find .
- In the Find dropdown, choose Custom Search , then open the Advanced tab .
- Enter the following LDAP filter, replacing FILETIME_CUTOFF with the calculated Windows FILETIME integer for your chosen cutoff date before clicking Find Now . The placeholder is not a valid LDAP value: (&(objectCategory=person)(objectClass=user)(lastLogonTimestamp<=FILETIME_CUTOFF))
(&(objectCategory=person)(objectClass=user)(lastLogonTimestamp<=FILETIME_CUTOFF))
- Click Find Now to view matching user accounts. Review the results and verify account activity and ownership before taking any action. To calculate the cutoff for 90 days ago, run this read-only PowerShell expression, then replace FILETIME_CUTOFF with the resulting integer in the LDAP filter: (Get-Date).AddDays(-90).ToFileTimeUtc()
(Get-Date).AddDays(-90).ToFileTimeUtc()
## How to Find Stale Privileged Accounts in Active Directory Using PowerShell
Privileged Active Directory accounts require additional attention because they may retain elevated permissions even when they are no longer actively used. Review enabled user accounts belonging to built-in privileged groups such as Domain Admins, Enterprise Admins, Schema Admins, and Administrators to identify potentially stale accounts.
- Open Windows PowerShell on a system with the Active Directory module installed and sufficient read permissions.
- Run the following script to list enabled members of these groups whose recorded logon date is more than 90 days old, or is missing: Import-Module ActiveDirectory $cutoff = (Get-Date).AddDays(-90) $groups = @('Domain Admins', 'Enterprise Admins', 'Schema Admins', 'Administrators') foreach ($group in $groups) { Get-ADGroupMember -Identity $group -Recursive | Where-Object { $_.objectClass -eq 'user' } | ForEach-Object { $user = Get-ADUser -Identity $_.DistinguishedName -Properties LastLogonDate, Enabled, whenCreated if ($user.Enabled -and ( ($null -ne $user.LastLogonDate -and $user.LastLogonDate -lt $cutoff) -or ($null -eq $user.LastLogonDate -and $user.whenCreated -lt $cutoff) )) { [PSCustomObject]@{ Group = $group Name = $user.Name SamAccountName = $user.SamAccountName LastLogonDate = $user.LastLogonDate } } } }
Import-Module ActiveDirectory $cutoff = (Get-Date).AddDays(-90) $groups = @('Domain Admins', 'Enterprise Admins', 'Schema Admins', 'Administrators') foreach ($group in $groups) { Get-ADGroupMember -Identity $group -Recursive | Where-Object { $_.objectClass -eq 'user' } | ForEach-Object { $user = Get-ADUser -Identity $_.DistinguishedName -Properties LastLogonDate, Enabled, whenCreated if ($user.Enabled -and ( ($null -ne $user.LastLogonDate -and $user.LastLogonDate -lt $cutoff) -or ($null -eq $user.LastLogonDate -and $user.whenCreated -lt $cutoff) )) { [PSCustomObject]@{ Group = $group Name = $user.Name SamAccountName = $user.SamAccountName LastLogonDate = $user.LastLogonDate } } } }
- Review the results and verify each account’s actual activity, owner, and operational dependencies before making any changes. An account may appear more than once if it belongs to multiple listed groups. The Group column identifies the privileged group queried, including indirect membership through nested groups.
## How to Manage Inactive User and Computer Accounts using Native Methods
After listing inactive accounts, you manage them by performing the below given methods (you can choose any method from these):
- Reset passwords of inactive accounts
- Disable the Inactive Accounts
- Move the account to an Organizational unit
- Delete the inactive accounts
### Method 1 – Reset Passwords of Inactive Accounts
Reset the password of an inactive account only when required by your organization’s security or incident-response procedures. A password reset does not replace disabling or removing an account that is no longer needed. If a reset is required:
- Navigate to “Start” → “Administrative Tools” → “Active Directory Users and Computers”.
- Right-click the inactive user and click “Reset Password”.
- Enter a new password.
- Click “OK”.
### Method 2 – Disable the Inactive Accounts
Define inactivity thresholds according to your organization’s security policies. Before disabling an account, verify its ownership, employment status, recent authentication activity, and dependencies such as scheduled tasks and services. After approval, you can disable a user account with PowerShell: # Preview the action first Disable-ADAccount -Identity 'username' -WhatIf # After verification and approval, run without -WhatIf Disable-ADAccount -Identity 'username'
# Preview the action first Disable-ADAccount -Identity 'username' -WhatIf # After verification and approval, run without -WhatIf Disable-ADAccount -Identity 'username'
For a computer account, use its distinguished name or another unambiguous AD identity: Disable-ADAccount -Identity 'CN=PC01,OU=Workstations,DC=example,DC=com' -WhatIf # After verification and approval: Disable-ADAccount -Identity 'CN=PC01,OU=Workstations,DC=example,DC=com'
Disable-ADAccount -Identity 'CN=PC01,OU=Workstations,DC=example,DC=com' -WhatIf # After verification and approval: Disable-ADAccount -Identity 'CN=PC01,OU=Workstations,DC=example,DC=com'
You can also disable approved accounts in Active Directory Users and Computers by right-clicking an account and selecting Disable Account .
Note: dsquery user -disabled -limit 30 and dsquery computer -disabled -limit 30 only list already-disabled objects (up to 30 results); they do not disable accounts or set a 30-day inactivity threshold.
### Method 3 – Move the account to an Organizational unit
After disabling inactive accounts and verifying that they are no longer required for active operations, move them to a designated holding Organizational Unit (OU) for further review. In Active Directory Users and Computers (ADUC), right-click the user or computer account, select Move, and choose the designated holding OU. Alternatively, you can drag and drop the account into the appropriate OU. Keep the accounts in the holding OU for a defined review period, such as 30 days, or as required by your organization’s retention policy. Before permanently deleting any account, verify that it is no longer needed and obtain the necessary approval.
### Method 4 – Delete the inactive accounts
Delete inactive accounts only after verifying that they are no longer required, confirming they have been disabled for the organization’s approved retention period, and obtaining authorization. Exclude service accounts, privileged accounts, and other business-critical identities until dependencies have been reviewed.
For an individually approved user account, preview the deletion and then run the command without -WhatIf: Remove-ADUser -Identity 'username' -WhatIf # After verification and approval: Remove-ADUser -Identity 'username'
Remove-ADUser -Identity 'username' -WhatIf # After verification and approval: Remove-ADUser -Identity 'username'
For an individually approved computer account: Remove-ADComputer -Identity 'CN=PC01,OU=Workstations,DC=example,DC=com' -WhatIf # After verification and approval: Remove-ADComputer -Identity 'CN=PC01,OU=Workstations,DC=example,DC=com'
Remove-ADComputer -Identity 'CN=PC01,OU=Workstations,DC=example,DC=com' -WhatIf # After verification and approval: Remove-ADComputer -Identity 'CN=PC01,OU=Workstations,DC=example,DC=com'
Warning: Do not pipe all results from dsquery … -inactive directly into dsrm. The inactivity filter is expressed in weeks and does not establish that accounts are disabled or approved for deletion.
## Disadvantages of Using the Native Methods
All these steps have to be performed manually, which consumes a lot of time and effort. Also in the absence of an automated system, the steps mentioned above are not performed automatically at scheduled intervals, creating more manual work for IT teams.
This task becomes even more complicated when dealing with hundreds of accounts, as users will need an in-depth understanding of PowerShell cmdlets to extract the required information. ADUC also requires administrators to construct LDAP filters manually for logon-timestamp-based inactivity searches; it does not provide a dedicated inactivity search filter.
## The Lepide Inactive User Reporter Freeware Tool
A more straightforward approach is to use the Lepide Active Directory Inactive User Reporter freeware tool . This solution will give you regular reports on stale accounts, helping you to identify and remove those that could be exploited by hackers or insiders. The steps to download and use this freeware tool are given below:
- Download the Freeware Inactive User Reporter
- Run the inactive-users.exe file and the dialog box shown below will be displayed
- Enter the Domain name , User Name and Password
- Click the button to Enumerate Domain Controllers
- Specify the Inactivity Period (Days)
- If required, check the box to Enable report to be sent via email
- If this option is checked, you will need to click Configure to configure the email settings and then click Save once done
- Click Scan Now and the report will be generated
### Native Methods vs. Lepide Tool Comparison
Feature | dsquery/PowerShell/ADUC | Lepide Inactive User Reporter
Ease of Use | Requires command-line knowledge | GUI-based, user-friendly interface
Automation Capability | Manual execution or custom scripting required | Built-in scheduling and email reports
Technical Skill Required | Intermediate to advanced | Beginner-friendly
Time Investment | Higher (manual steps, script creation) | Lower (quick setup and scan)
## Frequently Asked Questions
There is no default inactivity period set by Active Directory itself. Organizations typically define their own thresholds based on security policies, with 30, 60, or 90 days being the most common choices.
You can automate cleanup by creating PowerShell scripts that run as scheduled tasks, or by using third-party tools like Lepide Inactive User Reporter that offer built-in scheduling and automated email reporting features.
Disabling or deleting Active Directory accounts requires appropriate delegated permissions on the target user or computer objects. Domain Admin membership is not normally necessary. For read-only queries to identify inactive accounts, standard domain user permissions are generally sufficient, provided the account has read access to the relevant Active Directory objects.
According to Lepide’s State of Identity and Data Security 2026 report, the median organization among 10 assessed production environments had 607 enabled inactive Active Directory accounts , with the highest count reaching 1,421. These findings reflect the assessed environments and should not be treated as representative of all organizations.
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
Active Directory
### How to Get a List of All Users from a Specific OU using PowerShell
File Server
### How Can I See Who Accessed or Modified a File or Folder in Windows?
### Find Who has Access to What Data on Windows File Server

---

PAGE: How to Use Group Policy to Map Network Drives on Windows
FILE: how-to-map-network-drives-or-shared-folders-using-group-policy.html

# How to Use Group Policy to Map Network Drives on Windows
## On this page
- Steps to Map Network Drives
- How Lepide Helps
System administrators frequently need to map network drives and one way to achieve this is to create a batch script which runs every time the workstation starts. However, a simpler and more convenient method is to use Group Policy. Mapping network drives through Group Policy is faster and easier, so it is a much more scalable method. In this guide we will look at the native way to use Group Policy to map network drives.
## Steps to Map Network Drives
Please follow below steps for drive mapping using Group Policy:
### Step 1: Create and Link a new GPO
- Open the Group Policy Management Console
- In the Group Policy Management Console, right click and select “ Create a GPO in this domain, and Link it here ”. Name the GPO and then link it to an OU that contains user accounts because Group Policy drive mapping is a user configuration preference. You can also select an option – create a GPO in this domain and link it here, after that use item-level targeting option which will be described below.
### Step 2: Configure GPO Settings
- On the GPO right click and select Edit
### Step 3: Drive Mappings
- Navigate to User Configuration, Preferences, Windows Settings, Drive Mappings
### Step 4: Create a New Mapped Drive
- Right click Drive Mappings, select New, Mapped Drive
### Step 5: Configure the Mapped Drive Settings
The next step is to configure the Drive Mapping Properties. Here are the options available on the General tab:
- Action — Select an action that will be performed on the shared drives: Action Description ­Create creates a new mapped drive for users ­Delete deletes a mapped drive for users ­Replace deletes and then creates mapped drives for users ­Update modifies settings of an existing mapped drive for users. This action differs from Replace in that it only updates settings and don’t delete
Action | Description
­Create | creates a new mapped drive for users
­Delete | deletes a mapped drive for users
­Replace | deletes and then creates mapped drives for users
­Update | modifies settings of an existing mapped drive for users. This action differs from Replace in that it only updates settings and don’t delete
- Location — Specify the path to the shared folder or drive that you want to map.
- Reconnect — Check this option if you want to save the mapped drive in the user’s settings and reconnect it each time they log on.
- Label as — Specify a custom name for the shared drive. (You can leave this field blank.)
- Drive Letter — Specify the letter you want the drive to be mapped to. Be careful, because if the workstation is already using the letter you choose here, the Group Policy drive mapping will fail.
- Connect as — If this setting is blank, the drive will be mapped using the current user account credentials. You can choose to specify a different account here that will be used instead.
- Hide/Show options — You can also choose to connect the new drive (or all drives) in a hidden state.
### Step 6: Configure additional settings
Click the Common tab to configure these additional settings for all items
- ­Stop processing items in this extension if an error occurs
- ­Run in the security context of the user who is currently logged on
- ­Remove this item when it is no longer applied
- ­Apply once and do not reapply
- Item-level targeting (see step 7)
### Step 7: Item-level Targeting
Item-level targeting allows you to apply drive mappings in a very flexible way. For example, you could apply a drive mapping only to a certain OU and the users and computers in it, or just to a certain IP address range.
To enable item-level targeting:
- Click the Targeting button to open the Targeting Editor
- Click New Item and select the type of item that you want to apply the new shared drive mapping policy to
- The screenshot below shows how to select an Organizational Unit and then choose the specific users or computers in that OU
- Click OK to close the Targeting Editor
### Step 8: Apply the Policy
To apply the policy, either reboot the target computers or run gpupdate /force on them.
Alternatively, you can go to Group Policy Management, right-click the target OU, and then click Group Policy Update
Now, whenever a user logs on to any of the targeted computers, the new network drive will be shown in their file explorer.
As you can see, mapping a network drive via Group Policy is a very straightforward process and doesn’t require any PowerShell scripting experience. It is the best way to assign network drives to your users in a centralized manner, and makes troubleshooting easier.
## How Lepide Helps
Lepide Group Policy Auditing tool can help you to get more visibility over the changes being made to your Group Policy Objects. Every change will be monitored and when a critical change is made, the administrator will receive a real-time alert and have the option to roll back unwanted changes to their previous state, allowing administrators to maintain a policy of least privilege and ensure the security policies of the organization remain intact.
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
Group Policy
### How to Disable Control Panel using Group Policy
### How to Audit Group Policy Changes Using Event Logs
### How to Track Who Deleted a GPO in Active Directory

---

PAGE: How to Monitor New File Creation in Folders with PowerShell
FILE: how-to-monitor-folders-for-new-files-using-powershell.html

# How to Monitor New File Creation in Folders with PowerShell
## On this page
- How to Use PowerShell to Check for New Files
- How Lepide Helps
New files should not be added to folders which contain sensitive data without the knowledge of system administrators and so to avoid this, it is essential to regularly monitor folder activity. One way to do this is to regularly run a straightforward PowerShell script to see all files which have been created or modified since you last ran the script.
The PowerShell script example below searches through a folder on a Windows share for new objects and outputs the results to your screen.
However, this process can be streamlined using the Lepide Data Security Platform. The Lepide Solution includes predefined reports which can easily generate a list of new files together with additional information such as who created the files. This is a more straightforward approach as it means you do not have to check and decipher the system event logs and along with the Lepide reports, you can create alerts to notify you every time a new file is created giving you immediate information on file creation activity.
In this article we will look at these two ways to monitor folders for new files. The first is the native method using PowerShell and the other is using the Lepide solution.
## How to Use PowerShell to Check for New Files
Please follow below steps:
- Open the PowerShell ISE
- Run the following script, amending the path to the directory and the timeframe required: Get-ChildItem -Path \\pdc\Shared\Accounting\*.* -Filter * | ? { $_.LastWriteTime -gt (Get-Date).AddDays(-1) }
Get-ChildItem -Path \\pdc\Shared\Accounting\*.* -Filter * | ? { $_.LastWriteTime -gt (Get-Date).AddDays(-1) }
- Review the results:
## How Lepide Helps
A more straightforward method which requires no knowledge of PowerShell scripting is to use the Lepide’s File Auditing software . The following is an example of the Files and Folders Created Report:
To run this report:
- Select Lepide Auditor, Reports
- From here, expand File Server
- Select Files and Folders Created
- Specify a time frame if required
- Select Generate Report
The report is generated and can be filtered, sorted and exported to CSV and PDF formats.
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
PowerShell
### How to Check AD User Account Status using PowerShell
### How to List and Filter Users in Entra ID using PowerShell
### How to Use Remove-Item PowerShell cmdlet to Delete Files

---

PAGE: How to Monitor Mailbox, Teams, and OneDrive Activity
FILE: how-to-monitor-mailbox-teams-and-onedrive-activity.html

# How to Monitor Mailbox, Teams, and OneDrive Activity
## On this page
- How to Monitor Mailbox, Teams, and OneDrive Activity with Purview Audit
- Limitations of Purview Audit for Monitoring Microsoft 365 Activity
- Effective Monitoring Needs Identity and Access Control
- How Lepide Simplifies Microsoft 365 Auditing and Monitoring
- Frequently Asked Questions
Monitoring user activity across Exchange Online, Microsoft Teams, and OneDrive has become a core part of protecting Microsoft 365 environments. As organizations rely more heavily on these platforms for daily communication and collaboration, security and IT teams need visibility into what users are doing.
Microsoft Purview Audit provides a centralized way to search audited activities across Microsoft 365 workloads, including Exchange Online, Microsoft Teams, and OneDrive. The specific events available depend on the workload, licensing, and audit configuration.
## How to Monitor Mailbox, Teams, and OneDrive Activity with Purview Audit
Microsoft Purview Audit provides a centralized interface for searching audited activities across Microsoft 365 services. Administrators can use Audit Search to look for user and administrator activity across Exchange Online, Microsoft Teams, and OneDrive from a single interface rather than checking each service independently. This makes it simpler to determine precisely what happened, when, and by whom.
### Step 1: Open Microsoft Purview Audit
To begin an investigation, you first need to access the audit search tool.
- Sign in to the Microsoft Purview portal using an account with sufficient permissions.
- In the left-hand navigation menu, go to Solutions > Audit .
- Once inside the Audit solution, open Audit Search .
- Confirm that your account has the required audit permissions.
In Microsoft Purview, the Audit Reader role group can search and export audit logs, while the Audit Manager role group can also manage audit settings. These role groups include the underlying View-Only Audit Logs and Audit Logs roles.
### Step 2: Verify Auditing is Enabled
Audit (Standard) and Audit (Premium) provide different retention and advanced auditing capabilities, and retention can also depend on the license assigned to the user whose activity generated the audit record. Before you begin an investigation, verify the following:
- Verify that auditing is enabled and that the required Microsoft 365 subscription, licensing, and permissions are in place.
- If auditing or a specific audit capability has only recently been enabled or configured, allow time for events to become available in search results.
### Step 3: Configure the Audit Search
Once you are in Audit Search, you can narrow down results using several filters:
- Users: Search for activity performed by one or more specific accounts.
- Date range: Define the time window you want to investigate. Audit timestamps are displayed and searched in UTC.
- Activities: Select the specific actions that need to be tracked.
- Workloads: Filter by service, such as Exchange, Teams, or OneDrive.
Here are some of the most monitored activities for each workload:
Workload | Why Monitor It? | Commonly Monitored Activities
Exchange Online Mailboxes | Useful when investigating compromised accounts, unexpected email deletion, suspicious forwarding rules, or mailbox access by someone other than the owner. | Mailbox access by owners, delegates, or administrators Messages sent or deleted Inbox or mailbox rules created or modified Mailbox-related access and administrative operations
Microsoft Teams | Helps determine who created or deleted a team, changed membership, modified channels, or performed other supported Teams activities. | Teams created or deleted Team membership changes Channels created or modified Other supported administrative and user activities
OneDrive | OneDrive and related SharePoint audit events provide visibility into file access, changes, sharing, and permissions. | Files accessed Files downloaded or uploaded Files modified or deleted Sharing-related activities Permission and access changes
### Step 4: Run the Search
After selecting the appropriate filters, select Search to retrieve matching audit events. The resulting records can help administrators determine:
- Date and time of the activity
- The user who performed it
- The specific activity performed
- The Microsoft 365 workload involved
- The source IP address, where available
- The affected object or resource, such as a mailbox, Team, channel, or OneDrive file, depending on the event
### Step 5: Review Event Details
Search results provide an initial view of the activity, but investigations often require examining individual audit records in greater detail. Depending on the event, details can include:
- User account
- Operations performed
- Date and time
- Source IP address
- Client or device information, where available
- Object or resource affected
- Operation status
This level of detail helps administrators investigate whether activity was expected, identify anomalies such as activity from unexpected locations, and build a timeline of events during a security investigation.
### Step 6: Export Audit Results
Microsoft Purview allows administrators to export audit search results to CSV. Exporting the results can be useful for:
- Compliance Reporting
- Incident Investigations
- Offline Analysis
- Record-keeping
- Sharing investigation data with authorized teams
A single Audit (Standard) search can export up to 50,000 records , while Audit (Premium) supports exports of up to 1,000,000 records . Searches that exceed these limits should be narrowed or divided into smaller date ranges.
## Limitations of Purview Audit for Monitoring Microsoft 365 Activity
Even though Microsoft Purview Audit provides extensive audit data, organizations frequently encounter challenges when attempting to analyze behavior across numerous Microsoft 365 workloads.
- Investigating activity across multiple workloads can still require carefully scoped searches and manual analysis, particularly when an incident involves related events across Exchange Online, Teams, and OneDrive.
- Large volumes of audit data can make it difficult to isolate the events that matter during an investigation.
- Correlating related events across workloads may require additional analysis , particularly when reconstructing a multi-stage incident involving several Microsoft 365 services.
- Native audit search is primarily designed for searching and investigating audit events rather than providing a unified security operations view across all user activity.
- Organizations may need to export audit logs for deeper analysis , adding manual steps when investigations require correlation, filtering, or analysis outside the Purview portal.
- Organizations requiring continuous monitoring, broader behavioral analytics, or centralized alerting across multiple data sources may need additional security or auditing tools alongside Purview Audit.
These limitations mean that while Purview Audit is a strong starting point, many organizations look for additional tools to simplify ongoing monitoring and speed up investigations.
## Effective Monitoring Needs Identity and Access Control
Seeing that a user downloaded a file from OneDrive or accessed a mailbox is useful, but the activity alone may not explain the underlying risk.
Microsoft 365 monitoring is more useful when user activity is considered alongside identity and access conditions. Security teams need to be aware not only of what the user has done but also of what the user could have done, how the user obtained this access, and whether their actions pose any risk.
This unified view can help teams move from searching individual audit events to understanding the broader access and activity patterns behind them.
## How Lepide Simplifies Microsoft 365 Auditing and Monitoring
Lepide Auditor for Microsoft 365 provides centralized auditing and reporting for Microsoft 365 mailboxes, Microsoft Teams, and OneDrive for Business, helping security teams monitor user activity without relying solely on manual audit log searches.
- For Microsoft 365 Mailboxes , Lepide provides visibility into mailbox access by both owners and non-owners, mailbox login activity, mailbox permissions, and actions like creation, modification, movement, and deletion of items from mailboxes. Pre-configured reports and customizable real-time alerts allow administrators to detect and analyze any suspicious activity.
- For Microsoft Teams , Lepide helps administrators monitor user activity, including logins and access to sensitive information. Pre-configured reports and real-time alerts help highlight significant changes in the environment.
- For OneDrive for Business , Lepide can monitor actions at the file and folder level, including the creation, deletion, viewing, moving, and renaming of files. Lepide provides visibility into changes made to permissions, external sharing, and access to confidential information.
Lepide accomplishes this by incorporating this activity into well-structured, easy-to-understand reports and providing real-time alerts on key events to reduce the manual work involved in monitoring Microsoft 365 activity.
Want better visibility into mailbox, Teams, and OneDrive activity? Schedule a demo of Lepide to see how you can simplify Microsoft 365 auditing and monitoring.
## Frequently Asked Questions
Mailbox activity can be monitored using Microsoft Purview Audit Search . Filter by the Exchange Online workload and select activities such as mailbox sign-in, message access, messages sent or deleted, and inbox-rule changes, depending on the available audit events and mailbox configuration.
In Audit Search, filter results by the Teams workload to track supported Teams audit activities such as team creation or deletion, membership changes, channel changes, and other Teams configuration and user activities.
Yes, Purview Audit lets you track OneDrive activities such as file access, downloads, uploads, modifications, deletions, sharing, and permission-related activities, helping to spot unauthorized access or oversharing of sensitive files
Microsoft 365 audited activities are recorded in the organization’s audit log and can be searched through Microsoft Purview Audit.
In Audit (Standard) , audit records are generally retained for 180 days . With Audit (Premium) , Exchange, SharePoint, OneDrive, and Microsoft Entra audit records generated by appropriately licensed users are retained for one year by default . Audit retention policies and eligible add-on licenses can provide longer retention, including up to 10 years in supported configurations
Microsoft 365 offers built-in alert policies for certain activities, but these can be limited for continuous, granular monitoring. Third-party solutions like Lepide can provide more comprehensive and granular alerting across mailbox, Teams, and OneDrive activity.
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
Microsoft 365
### How to Track Permission and Configuration Changes in Microsoft 365
### How to Audit User Activities Across Microsoft 365
### How to Investigate Risky Sign-ins in Microsoft Entra ID

---

PAGE: How to Monitor Privileged Active Directory Group Changes
FILE: how-to-monitor-privileged-active-directory-group-changes.html

# How to Monitor Privileged Active Directory Group Changes
## On this page
- What Should You Monitor?
- Method 1 – Monitor Privileged AD Group Changes Using Security Group Management
- Method 2 – Track Privileged Group Changes with PowerShell
- Limitations of Native Privileged AD Group Monitoring
- How to Monitor Privileged AD Group Changes Using Lepide Auditor
- Best Practices and Conclusion
## What Should You Monitor?
Prioritize high-privilege groups such as Domain Admins , Enterprise Admins , Schema Admins , and Administrators . Compare member additions/removals to an approved baseline for rapid detection of malicious activity, unauthorized access, and to limit the risk of privilege escalation.
This guide shows how to track elevated AD group modifications using native Windows tools and how you can simplify the process with Lepide Auditor.
### Why Do Privileged Group Changes Matter?
Privileged Active Directory groups give access to some of the most privileged resources in an IT environment. Privileged groups include Domain Admins, Enterprise Admins, Schema Admins, and Administrators. These groups can influence domain security, directory configuration, and the running of administrative functions.
Attackers may add an account to a privileged group if they’ve compromised an account to retain access or further elevate privileges. Unauthorized removals can also indicate malicious activity, while accidental changes can lock administrators out of critical systems or disrupt operations.
Monitoring these changes allows security teams to recognize the telltale signs of suspicious privilege escalation, to investigate the actions of the admin, and to intervene before an incident spreads. It’s all about being able to detect malicious changes within minutes, not the next quarterly access review.
## Method 1 – Monitor Privileged AD Group Changes Using Security Group Management
Windows Server provides built-in auditing capabilities to track changes to security group membership. The audit policy must be activated to log events in the Security logs of domain controllers.
Here’s what to do to set up auditing, locate the events, and track down the account.
Prerequisite: Ensure that the GPO applies to all relevant domain controllers. Verify that no higher-precedence GPO overrides the required audit settings. Security Group Management auditing records group membership changes in the Security log of the domain controller that processes them.
### Step 1: Enable Audit Security Group Management
- Sign in with an account authorized to manage Group Policy.
- Press Windows + R, type gpmc.msc , and press Enter.
- Expand Forest → Domains → your domain .
- Create a new GPO linked to the Domain Controllers OU, or edit an existing GPO that applies there.
- Right-click the GPO and select Edit .
- Go to Computer Configuration → Policies → Windows Settings → Security Settings → Advanced Audit Policy Configuration → Audit Policies → Account Management
- Double-click Audit Security Group Management .
- Select Configure the following audit events .
- Check Success , then click Apply → OK .
### Step 2: Apply and Verify the Audit Policy
- Open Command Prompt as administrator on a domain controller.
- Refresh policy: gpupdate /force
gpupdate /force
- Verify the effective audit policy: auditpol /get /subcategory:"Security Group Management"
auditpol /get /subcategory:"Security Group Management"
- Confirm that Security Group Management shows Success .
- Repeat on every relevant domain controller.
### Step 3: Identify the Event IDs for Privileged Group Changes
Windows uses a different event ID depending on the group’s scope and whether a member was added or removed.
Event ID | Description
4728 | Member added to a security-enabled global group
4729 | Member removed from a security-enabled global group
4732 | Member added to a security-enabled local group
4733 | Member removed from a security-enabled local group
4756 | Member added to a security-enabled universal group
4757 | Member removed from a security-enabled universal group
Changes to Domain Admins typically appear as Events 4728 and 4729. Changes to Enterprise Admins and Schema Admins typically appear as Events 4756 and 4757. The built-in Administrators group in Active Directory is a domain local security group, so membership additions and removals are recorded under Event IDs 4732 and 4733.
### Step 4: Search Privileged Group Changes Using Event Viewer
- Sign in to the relevant domain controller.
- Press Windows + R, type eventvwr.msc , and press Enter.
- Go to Windows Logs → Security.
- Click Filter Current Log .
- Enter these event IDs: 4728, 4729, 4732, 4733, 4756, 4757 .
- Click OK .
- Open the matching events and check the affected group.
- Confirm that the Group Name or Group SID belongs to a privileged group.
Technical Note: The event ID filter retrieves changes to security groups generally. Administrators must examine the affected group to isolate privileged group changes.
### Step 5: Identify Who Modified Privileged Group Membership
- Double-click a relevant event.
- Open the General tab.
- Locate the Subject section to identify the account that performed the change.
- Review the Member section to identify the account added or removed.
- Review the Group section to identify the affected privileged group.
- Record the timestamp and domain controller.
These are the fields to focus on:
Field | What It Tells You
Subject | The account that performed the change.
Member | The account added to or removed from the group.
Group | The group that changed, by name and SID.
Time and Computer | When the change was logged and which domain controller recorded it.
## Method 2 – Track Privileged Group Changes with PowerShell
Another way to get group membership change events in PowerShell without browsing all of the events in Event Viewer is shown in these examples that query the Security log. Run these queries against the Security logs of all relevant domain controllers, because group membership changes are logged on the domain controller that processes the change. Alternatively, query a central event collection system where these events are forwarded.
$StartTime = (Get-Date).AddDays(-7) Get-WinEvent -FilterHashtable @{ LogName = 'Security' Id = 4728, 4729, 4732, 4733, 4756, 4757 StartTime = $StartTime } | Select-Object TimeCreated, Id, MachineName, Message
This command gathers matching events logged locally in the Security log during the last seven days. The output displays the date/time, event ID, computer name, and event message. You can review the message to find the group name and member name.
If you need to search a specific time window, replace $StartTime with the required date and add an EndTime value to the filter.
- Filter Changes to the Domain Admins Group To narrow the results to Domain Admins, compare the event’s target group SID with the SID of the Domain Admins group. The following example assumes that the Active Directory PowerShell module is installed and that the account running the command can query Active Directory. Import-Module ActiveDirectory $GroupSID = (Get-ADGroup -Identity "Domain Admins").SID.Value $StartTime = (Get-Date).AddDays(-7) Get-WinEvent -FilterHashtable @{ LogName = 'Security' Id = 4728, 4729 StartTime = $StartTime } | Where-Object { $xml = [xml]$_.ToXml() $target = $xml.Event.EventData.Data | Where-Object { $_.Name -eq 'TargetSid' } $target.'#text' -eq $GroupSID } | Select-Object TimeCreated, Id, MachineName, Message
Import-Module ActiveDirectory $GroupSID = (Get-ADGroup -Identity "Domain Admins").SID.Value $StartTime = (Get-Date).AddDays(-7) Get-WinEvent -FilterHashtable @{ LogName = 'Security' Id = 4728, 4729 StartTime = $StartTime } | Where-Object { $xml = [xml]$_.ToXml() $target = $xml.Event.EventData.Data | Where-Object { $_.Name -eq 'TargetSid' } $target.'#text' -eq $GroupSID } | Select-Object TimeCreated, Id, MachineName, Message
### Verify Privileged Group Change Auditing
Before relying on your monitoring configuration, verify that it records the expected events. Use a dedicated test security group in a nonproduction environment.
- Open Active Directory Users and Computers by running dsa.msc .
- Select a dedicated test security group.
- Add a test user to the group.
- Remove the test user.
- Open Event Viewer on the domain controller that processed the changes.
- Navigate to Windows Logs → Security.
- Filter for the relevant addition and removal event IDs.
- Confirm that the events include the expected Subject, Member, Group, and timestamp information.
The event IDs depend on the test group’s scope. For example, a global security group uses Event IDs 4728 and 4729, while a universal security group uses Event IDs 4756 and 4757.
## Limitations of Native Privileged AD Group Monitoring
Native auditing works, but it leaves gaps that grow with the size of your environment.
- Events are Scattered: Each domain controller logs the changes it processes, so you must gather logs from all of them.
- No Privileged-Group View: Event Viewer treats every security group alike, so you must read each event to find the ones that matter.
- Logs Get Overwritten: With short retention periods, evidence can disappear before anyone looks.
- Real-Time Alerting Requires Additional Configuration: Windows Event Viewer supports attaching a task to an event, and Windows Event Forwarding can centralize event collection. However, automated notifications and centralized privileged-group alerting require additional configuration or tools.
- Indirect Privileged Access Requires Additional Analysis: Group membership events record direct membership changes. They do not automatically calculate effective privileged access resulting from nested group memberships.
## How to Monitor Privileged AD Group Changes Using Lepide Auditor
Lepide Auditor collects Active Directory changes from across your domain controllers into one place, so the same job takes minutes instead of requiring a seven-step setup.
- Open the Active Directory Auditing Reports: Sign in to your Lepide Auditor console and access your Active Directory reports. Since group membership alterations are listed with other directory changes, you can operate from one console rather than multiple domain controllers.
- Locate Privileged Group Membership Changes: Search the group membership report and filter on the groups you’re interested in (Domain Admins, Enterprise Admins, Schema Admins, Administrators, etc.). Additions and removals appear together, so you can see both at a glance.
- Identify Who Made the Change: Open any entry to see the administrator responsible, the affected account, the group, the action (added or removed), and the timestamp. All of the information appears on one line, rather than splitting out the Subject, Member, and Group fields across multiple events.
- Configure Alerts for Privileged Group Changes: Generate an alert that triggers when a member is added to or removed from the privileged groups you identified, and decide on your notification preferences. This alleviates the delay associated with native auditing.
- Review Historical Privileged Group Changes: To query historical activity, run the same report over a previous date range and filter by group, administrator, or impacted account. Historical change reports help investigate membership modifications and compare them with an independently maintained baseline of approved privileged-group members. Historical activity alone cannot establish whether a change was authorized or malicious.
## Best Practices and Conclusion
- Audit all Domain Controllers: Ensure the appropriate Advanced Audit Policy settings are enabled across all domain controllers, and verify the configuration after policy changes.
- Maintain Approved Membership Baseline: Keep an up-to-date list of authorized members who should be in each privileged group, and review it regularly to identify unexpected additions or removals.
- Configure Alerts for Privileged Group Changes: Set up notifications for any additions and deletions involving Domain Admins, Enterprise Admins, Schema Admins, and Administrators, so that security teams can investigate changes promptly.
- Retain Audit Logs and Historical Reports: Preserve security logs for an appropriate period and use historical change reports to investigate suspicious activity and establish when membership changes occurred.
- Review Nested Group Membership: Verify nested groups and their membership relationships to identify indirect paths to privileged access.
Privileged group changes are among the clearest early indicators of AD takeover. Native auditing can catch them, but it requires you to gather logs from all controllers and read each event yourself. Whatever method you decide upon, ensure someone is notified within minutes of a change.
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
Active Directory
### How to Change Account Lockout Policy in Active Directory
### How to Disable Inactive User Accounts Using PowerShell
### How to Find Out Who Unlocked a User Account in AD

---

PAGE: How to Monitor the Health of Exchange Server
FILE: how-to-monitor-the-health-of-exchange-server.html

# How to Monitor the Health of Exchange Server
## On this page
- Steps to Monitor Exchange Server Health with Native Method Step 1. Monitor Server Availability and the Status of Exchange Services Run the following command in the Exchange Management shell to see if all the services are running: Test-Servicehealth Copy The result will look as the screenshot given below: Figure: Checking Status of Exchange Services at Management Shell You will have to extract the required details from this window to conclude the status of various services. Not exactly a user friendly way to do it, but it gets the job done. Step 2. Monitor SMTP performance, CPU and Memory usage on an Exchange Server Regularly reviewing and monitoring the SMTP logs and queues helps prevent issues related to messaging failures, as all the emails in the Exchange server are transported through these queues. When utilization of CPU and memory exceeds an absolute limit, it could result in slow logons and email flow issues on the server. All these events can be monitored natively using the “Performance Monitor”, which provides a graphical representation of all the data. Let us have a look at the steps to access this inbuilt tool: Type the following command at the “Command” prompt or in “Run” box to access the “Performance Monitor”. perfmon Right-click details pane and click “Add Counters”. Click “Select counters from computer” to monitor a specific computer. You can click “Use local computer counters” to monitor the computer on which the console is running. Now click “SMTP server” or any other object from the list that you would like to monitor and click “Add”. Click “Ok”. With hundreds of counters to choose from, admins must have an understanding of what each counter analyzes and measures. Moreover, deriving valid information from this graph is quite complicated as so much data is displayed at the same time with extraneous visual information. Following is a screenshot of the data generated using this tool: Figure: Performance Monitor Step 3. Track the Message Queue Run the following PowerShell cmdlet in the Exchange Management Shell on your Exchange 2016/2013/2010 to get: Get-Queue -Identity Submission | Select Identity,Status,MessageCount Copy In the screenshot that follows, the submission queue shows 14 messages waiting to be processed Figure: Message queue status displayed in Exchange Management Shell You can also use the Queue Viewer which is a part of the Exchange Toolbox to derive details on queues and messages in queues. Take a look at the steps to be followed to use Queue Viewer: Go to “Start” ➔ “All Programs” ➔ “Exchange Server 2013” ➔ “Exchange Toolbox”. To open the tool, double-click “Queue Viewer” In the “Mail flow tools” section. Select “Messages” tab to view those messages that are queued for delivery. You get details like from address, status values of the messages, size, Queue ID and much more. Figure: Queue Viewer to view status of message queues Issues with Native Auditing Native auditing methods do not provide granular information like date and time of submission details. Relying on the native mechanisms to gain visibility into events and actions taking place in the Exchange server is not practical, owing to the complexities involved.
- Monitor Exchange Server Health with Lepide Server Health Check
Monitoring the health of your Exchange server helps you detect any failures or irregularities that might disrupt the normal functioning of your organization. It is crucial that you analyze the performance, security and operations related to the server components to mitigate any impending threats. With Lepide Data Security Platform, you can seamlessly monitor the health of all critical elements of your server. In this article, we will have a look at two ways in which you can monitoring the health of Exchange Server; through native auditing and through Lepide Data Security Platform.
## Steps to Monitor Exchange Server Health with Native Method Step 1. Monitor Server Availability and the Status of Exchange Services Run the following command in the Exchange Management shell to see if all the services are running: Test-Servicehealth The result will look as the screenshot given below: Figure : Checking Status of Exchange Services at Management Shell You will have to extract the required details from this window to conclude the status of various services. Not exactly a user friendly way to do it, but it gets the job done. Step 2. Monitor SMTP performance, CPU and Memory usage on an Exchange Server Regularly reviewing and monitoring the SMTP logs and queues helps prevent issues related to messaging failures, as all the emails in the Exchange server are transported through these queues. When utilization of CPU and memory exceeds an absolute limit, it could result in slow logons and email flow issues on the server. All these events can be monitored natively using the “Performance Monitor”, which provides a graphical representation of all the data. Let us have a look at the steps to access this inbuilt tool: Type the following command at the “Command” prompt or in “Run” box to access the “Performance Monitor”. perfmon Right-click details pane and click “Add Counters”. Click “Select counters from computer” to monitor a specific computer. You can click “Use local computer counters” to monitor the computer on which the console is running. Now click “SMTP server” or any other object from the list that you would like to monitor and click “Add”. Click “Ok”. With hundreds of counters to choose from, admins must have an understanding of what each counter analyzes and measures. Moreover, deriving valid information from this graph is quite complicated as so much data is displayed at the same time with extraneous visual information. Following is a screenshot of the data generated using this tool: Figure : Performance Monitor Step 3. Track the Message Queue Run the following PowerShell cmdlet in the Exchange Management Shell on your Exchange 2016/2013/2010 to get: Get-Queue -Identity Submission | Select Identity,Status,MessageCount In the screenshot that follows, the submission queue shows 14 messages waiting to be processed Figure : Message queue status displayed in Exchange Management Shell You can also use the Queue Viewer which is a part of the Exchange Toolbox to derive details on queues and messages in queues. Take a look at the steps to be followed to use Queue Viewer: Go to “Start” ➔ “All Programs” ➔ “Exchange Server 2013” ➔ “Exchange Toolbox”. To open the tool, double-click “Queue Viewer” In the “Mail flow tools” section. Select “Messages” tab to view those messages that are queued for delivery. You get details like from address, status values of the messages, size, Queue ID and much more. Figure : Queue Viewer to view status of message queues Issues with Native Auditing Native auditing methods do not provide granular information like date and time of submission details. Relying on the native mechanisms to gain visibility into events and actions taking place in the Exchange server is not practical, owing to the complexities involved.
### Step 1. Monitor Server Availability and the Status of Exchange Services
Run the following command in the Exchange Management shell to see if all the services are running:
Test-Servicehealth
The result will look as the screenshot given below:
Figure : Checking Status of Exchange Services at Management Shell
You will have to extract the required details from this window to conclude the status of various services. Not exactly a user friendly way to do it, but it gets the job done.
### Step 2. Monitor SMTP performance, CPU and Memory usage on an Exchange Server
Regularly reviewing and monitoring the SMTP logs and queues helps prevent issues related to messaging failures, as all the emails in the Exchange server are transported through these queues.
When utilization of CPU and memory exceeds an absolute limit, it could result in slow logons and email flow issues on the server. All these events can be monitored natively using the “Performance Monitor”, which provides a graphical representation of all the data. Let us have a look at the steps to access this inbuilt tool:
- Type the following command at the “Command” prompt or in “Run” box to access the “Performance Monitor”. perfmon
- Right-click details pane and click “Add Counters”.
- Click “Select counters from computer” to monitor a specific computer. You can click “Use local computer counters” to monitor the computer on which the console is running.
- Now click “SMTP server” or any other object from the list that you would like to monitor and click “Add”.
- Click “Ok”.
With hundreds of counters to choose from, admins must have an understanding of what each counter analyzes and measures. Moreover, deriving valid information from this graph is quite complicated as so much data is displayed at the same time with extraneous visual information.
Following is a screenshot of the data generated using this tool:
Figure : Performance Monitor
### Step 3. Track the Message Queue
Run the following PowerShell cmdlet in the Exchange Management Shell on your Exchange 2016/2013/2010 to get:
Get-Queue -Identity Submission | Select Identity,Status,MessageCount
In the screenshot that follows, the submission queue shows 14 messages waiting to be processed
Figure : Message queue status displayed in Exchange Management Shell
You can also use the Queue Viewer which is a part of the Exchange Toolbox to derive details on queues and messages in queues. Take a look at the steps to be followed to use Queue Viewer:
- Go to “Start” ➔ “All Programs” ➔ “Exchange Server 2013” ➔ “Exchange Toolbox”.
- To open the tool, double-click “Queue Viewer” In the “Mail flow tools” section.
- Select “Messages” tab to view those messages that are queued for delivery. You get details like from address, status values of the messages, size, Queue ID and much more. Figure : Queue Viewer to view status of message queues
Figure : Queue Viewer to view status of message queues
### Issues with Native Auditing
Native auditing methods do not provide granular information like date and time of submission details. Relying on the native mechanisms to gain visibility into events and actions taking place in the Exchange server is not practical, owing to the complexities involved.
## Monitor Exchange Server Health with Lepide Server Health Check
Exchange Server Health Check is an integrated feature of Lepide Data Security Platform designed to help you spot the incongruities in the performance of the server components at a glance. The visually appealing graphical reports offered by our cutting-edge auditing solution simplifies the entire process of performance monitoring.
The solution sends alerts based on these health monitoring reports to keep you informed about the server availability, status of critical services and resource usage, as seen below:
Figure : Health monitoring of Exchange Server
Lepide Exchange Server Auditor help you gain unmatched levels of granular auditing details of configuration changes made to mailbox databases, Exchange policies, storage groups, permissions and much more.
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
Exchange Server
### How to Compare Permissions in Exchange Server
### How to Track Who Accessed Mailboxes in Exchange Server 2016
### How to Track Permission Changes on Exchange Server Mailboxes

---

PAGE: How to Get a List of All Users from a Specific OU
FILE: how-to-powershell-to-get-a-list-of-all-users-from-a-specific-ou.html

# How to Get a List of All Users from a Specific OU using PowerShell
## On this page
- How to Use PowerShell to List Users from a Specific OU?
- How Lepide Helps
The management of users along with computers and resources in extensive Active Directory (AD) environments becomes more efficient through organizational units (OUs). Having the complete list of users in a specific OU is necessary for performing audits and data migrations, complying with security reviews, as well as meeting compliance requirements. This blog examines the most efficient methods of achieving OU reporting through PowerShell commands while demonstrating how Lepide simplifies the process.
## How to Use PowerShell to List Users from a Specific OU?
### 1. List All Users in an OU
The first step to listing users in an OU is to find the DistinguishedName of the OU. To do this, from Active Directory Users and Computers (ADUC), right-click on the OU and select Properties. If the Attribute Editor is not visible, enable “Advanced Features“ from the ADUC view menu.
Once you know the DistinguishedName, you can enter the PowerShell command below:
Get-ADUser -Filter * -SearchBase "OU=YourOU,DC=domain,DC=com" | Select Name, DistinguishedName
This command lists all users directly within the specified OU, displaying their names and distinguished names. You can include additional properties, such as SamAccountName , GivenName , or Surname , by modifying the Select statement:
Get-ADUser -Filter * -SearchBase "OU=YourOU,DC=domain,DC=com" -Property * | Select Name, SamAccountName, GivenName, Surname
Exporting the results to a CSV file for further analysis is also straightforward:
Get-ADUser -Filter * -SearchBase "OU=YourOU,DC=domain,DC=com" | Select Name, SamAccountName | Export-Csv -Path "OU-Users.csv" -NoTypeInformation
### 2. Get Users in an OU and All Sub-OUs
If your OU contains nested OUs and you want to include all users from these sub-containers, use the -SearchScope Subtree parameter:
Get-ADUser -Filter * -SearchBase "OU=YourOU,DC=domain,DC=com" -SearchScope Subtree | Select Name, DistinguishedName
The command executes a search across the target OU along with all subordinate OUs, providing complete user account data.
## How Lepide Helps
Lepide Auditor for Active Directory quickly fetches and displays a comprehensive list of all users within a selected Organizational Unit (OU), making it easy to review account status, lock status, and other key details at a glance. Screenshot of user report is given below:
Moreover, Lepide AD Auditor includes multiple pre-defined reports and alerts to audit Active Directory changes. An example of these reports is the Organizational Unit Changes Report, which is shown below:
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
Active Directory
### How to Monitor Privileged Active Directory Group Changes
### How to Change Account Lockout Policy in Active Directory
### How to Disable Inactive User Accounts Using PowerShell

---

PAGE: How to See Who Accessed or Downloaded SharePoint Files
FILE: how-to-see-who-accessed-or-downloaded-sharepoint-files.html

# How to See Who Accessed or Downloaded SharePoint Files
## On this page
- Can SharePoint Show Who Accessed or Downloaded a File?
- How to See Who Accessed or Downloaded Files in ‘SharePoint Online’
- How to See Who Accessed or Downloaded Files in ‘SharePoint Server’
- Common Challenges with Native Auditing
- How Lepide Helps with SharePoint Auditing
- Frequently Asked Questions
SharePoint file access auditing helps organizations track user activities such as file viewing, editing, and downloading through built-in logs and reports. SharePoint Online integrates with Microsoft Purview Audit (formerly the Microsoft 365 Unified Audit Log) for centralized auditing, whereas SharePoint Server relies on manually configured auditing or third-party auditing platforms.
## Can SharePoint Show Who Accessed or Downloaded a File?
Yes, SharePoint is capable of revealing users who accessed, viewed, modified, or downloaded the documents. Yet, the auditing features you get in SharePoint Online and SharePoint Server differ. In fact, both platforms can, with various levels of effectiveness, monitor actions like:
- File Accessed
- File Downloaded
- File Modified
- File Deleted
- File Shared
The catch is that native auditing in both environments is primarily designed to support compliance requirements rather than provide fast, investigation-ready security insights. Audit log retention depends on Microsoft 365 licensing, audit configuration, and retention policies, and to analyze activity across different sites, users, or file types, one often must combine several tools.
## How to See Who Accessed or Downloaded Files in ‘SharePoint Online’
SharePoint Online auditing features are part of the Microsoft 365 auditing facilities that are accessible via Microsoft Purview. If organizations want to track SharePoint user activity, administrators must have the required permissions, and the availability of auditing also depends on the licensing and retention configurations of Microsoft 365.
### Method 1: Using Microsoft 365 Audit Logs
Microsoft Purview Audit (formerly the Microsoft 365 Unified Audit Log) captures user activity events on all Microsoft 365 services, including SharePoint Online. Security teams can use audit logs to investigate:
- User Activity
- File Access
- File Downloads
- Sharing Events
- Documents investigations
#### Steps to View File Access and Download Activities
Please follow below steps:
- Open Microsoft Purview Compliance Portal
- Navigate to the Audit section
- Create a search based on the investigation requirements. Select SharePoint-relevant activities like File accessed, File downloaded, File modified, File deleted, and File shared.
- User Account
- SharePoint site
- Filename
- Date range
- Activity type
- Who performed the action?
- What was the exact action?
- When did the action take place?
- Which document was accessed?
- Export the results to CSV if the data needs to be shared with incident response, legal or compliance teams.
### Method 2: Using PowerShell
For larger organizations or recurring reporting needs, admins can use the Search-UnifiedAuditLog cmdlet to request audit data in a programmatic way rather than through the UI. This is particularly useful when you need to pull activity from a very long data range or multiple sites, or a large number of users, or when you want to schedule the search as part of a regular reporting routine.
For instance, searching for file download activity over a date range:
Search-UnifiedAuditLog -StartDate "06/01/2026" -EndDate "06/30/2026" -RecordType SharePointFileOperation -Operations FileAccessed, FileDownloaded
This returns raw audit records which you can filter, export, or provide to the SIEM for matching with other security-related information.
## How to See Who Accessed or Downloaded Files in ‘SharePoint Server’
SharePoint Server provides auditing capabilities, but auditing must first be enabled manually. Unlike SharePoint Online, where auditing is part of the overall Microsoft 365 services, SharePoint Server auditing is configured at the site collection level and requires administrators to enable specific audit events.
### Enable Auditing
Unlike SharePoint Online, SharePoint Server does not enable auditing by default. It must be explicitly configured at the site collection level. This is done through Site Collection Administration, under Site Collection Audit Settings. To track file activity:
- Open Site Settings
- Navigate to Site Collection Administration
- Select Site Collection Audit Settings
- Enable the required audit events
Common audit events administrators can enable include:
- Viewing documents
- Opening files
- Editing content
- Deleting files
- Changing permissions
Once enabled, SharePoint Server records these activities for review.
### View Audit Reports
Once auditing is enabled and events have been logged, reports can be generated as follows
- Select Audit Log Reports
- Under Audit Log Reports , select the appropriate predefined report (report names vary by SharePoint Server version).
- Enter the URL of a document library where you want to save the report, and click OK .
### Limitations of SharePoint Server Audit Logs
While useful, SharePoint Server audit logs create challenges for security teams:
- Manual Reporting: The process of generating reports is manual, which means the administrators have to generate and review reports instead of the users searching them dynamically.
- Limited Search Capabilities: The capabilities of searching within the audit logs are very limited, which is why it may be quite difficult to locate a specific event.
- Limited Central Visibility: If you want to analyze activities across multiple site collections, you will have to repeat the same operations for each one separately, as there is no single unified view.
- Long-Term Visibility: Audit log retention depends on storage management and administrator configuration; logs are not retained indefinitely; besides, due to storage/performance issues, administrators are often forced to purge it even earlier than security teams would like.
## Common Challenges with Native Auditing
Challenges emerging from native auditing running on SharePoint Online or SharePoint Server are largely one and the same. Once you move from checking a single file to conducting a real investigation, these challenges become apparent:
- Large Volume of Data: This makes it difficult to narrow down and identify only relevant incidents without extensive filtering.
- Time-Consuming Investigation: Since native tools were not built to facilitate rapid root-cause analysis or timeline reconstruction, investigations can become time-consuming.
- Difficulty Identifying Sensitive File Access: Determining sensitive file access can be difficult because native logs generally do not signal or alert on files containing sensitive or regulated data.
- Limited Alerting Capabilities: There is a limited alerting capability, as suspicious access or bulk downloads often aren’t flagged until someone goes looking after the fact.
- Multiple Tools Required: Since SharePoint Online, SharePoint Server, OneDrive, and Microsoft Teams generate audit events through different mechanisms, fully covering them may require multiple tools.
- Retention Limitations: Retention limitations are often related to licensing tiers, with longer retention periods frequently available only through premium Microsoft 365 plans or add-ons.
## How Lepide Helps with SharePoint Auditing
Lepide Auditor for SharePoint closes the gaps left by native SharePoint auditing by providing centralized visibility into user activity, document changes, permission changes, and administrative events in both SharePoint Online and SharePoint Server. Security and IT teams can quickly investigate who accessed sensitive content, what changed, when it happened, and who was responsible, from a single console.
Lepide continuously monitors document activity, permission changes, and admin actions on an ongoing basis and provides powerful search and filtering capabilities to quickly locate audit events by user, file, folder, site, or time period. It supports both user-centric and file-centric investigations and these investigations are supported by pre-built reports and real-time alerts for suspicious user behavior like bulk downloads, unauthorized permission changes, or other suspicious activity. Together, these capabilities simplify compliance reporting and accelerate incident response by providing complete, searchable audit trails.
## Frequently Asked Questions
If you are using SharePoint Online, use the Microsoft Purview Audit logs and search for SharePoint file downloaded events. For SharePoint Server, enable auditing first at the site collection level and then create an Audit Log Report covering document activity.
Yes, if the auditing is turned on. SharePoint Online records file access and file viewing activities through Purview Audit. In contrast, SharePoint Server can record the viewing activity if the relevant audit event is enabled in Site Collection Audit Settings.
SharePoint Online audit records are stored in Microsoft Purview Audit and accessed through the Microsoft Purview portal or PowerShell.
The duration for which SharePoint audit logs are retained depends on several factors such as Microsoft 365 licensing, audit configuration, and organizational retention policies.
You can use Microsoft Purview Audit or the Search-UnifiedAuditLog PowerShell cmdlet for this purpose. A dedicated auditing platform like Lepide can provide ongoing real-time monitoring, alerting, and centralized reporting across SharePoint Online and SharePoint Server.
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
SharePoint
### How to Get a SharePoint Site Permissions Report
### How to Identify Overshared SharePoint Folders
### How to Identify Overshared SharePoint Sites

---

PAGE: How to Audit Active Directory Group Membership Changes
FILE: how-to-track-and-audit-active-directory-group-membership-changes.html

# How to Audit Active Directory Group Membership Changes
## On this page
- Track Active Directory Group Membership Changes using Event Logs
- How Lepide Change Reporter for AD (Free Tool) Helps
- Native Auditing vs. Lepide
Active Directory group membership auditing is the process of tracking and recording changes to user membership within AD security and distribution groups. This is essential for security because group membership determines access privileges to sensitive resources and systems within an organization.
Monitoring Active Directory group membership changes is crucial for maintaining a secure and well-managed IT environment. Group membership determines access privileges and permissions to sensitive resources and systems within an organization.
Here are the key reasons why monitoring these changes is important: Security Breach Detection : By monitoring group membership changes, organizations can detect and respond to unauthorized access attempts. Any unauthorized addition or removal of users from critical groups could signify a security breach or insider threat. Prompt detection allows for immediate investigation and mitigation, preventing potential data breaches or unauthorized system access. Regulatory Compliance : Many regulatory frameworks, such as the Payment Card Industry Data Security Standard (PCI DSS), the General Data Protection Regulation (GDPR), the Health Insurance Portability and Accountability Act (HIPAA), and the Sarbanes-Oxley Act (SOX), require organizations to maintain strict access controls and regularly audit user permissions. Monitoring group membership changes helps ensure compliance with these regulations, reducing the risk of penalties or legal consequences. Accountability and Auditing : Monitoring group membership changes establishes accountability for any changes made. It allows administrators to identify who made the modifications, when they occurred, and the reasons behind them. This information is valuable for auditing purposes and assists in troubleshooting and tracking any inappropriate actions. Change Management : Active Directory group membership changes often result from employee onboarding, offboarding, or role changes. Monitoring these changes helps organizations maintain proper change management practices, ensuring that users have appropriate access privileges and that the principle of least privilege is enforced consistently.
- Security Breach Detection : By monitoring group membership changes, organizations can detect and respond to unauthorized access attempts. Any unauthorized addition or removal of users from critical groups could signify a security breach or insider threat. Prompt detection allows for immediate investigation and mitigation, preventing potential data breaches or unauthorized system access.
- Regulatory Compliance : Many regulatory frameworks, such as the Payment Card Industry Data Security Standard (PCI DSS), the General Data Protection Regulation (GDPR), the Health Insurance Portability and Accountability Act (HIPAA), and the Sarbanes-Oxley Act (SOX), require organizations to maintain strict access controls and regularly audit user permissions. Monitoring group membership changes helps ensure compliance with these regulations, reducing the risk of penalties or legal consequences.
- Accountability and Auditing : Monitoring group membership changes establishes accountability for any changes made. It allows administrators to identify who made the modifications, when they occurred, and the reasons behind them. This information is valuable for auditing purposes and assists in troubleshooting and tracking any inappropriate actions.
- Change Management : Active Directory group membership changes often result from employee onboarding, offboarding, or role changes. Monitoring these changes helps organizations maintain proper change management practices, ensuring that users have appropriate access privileges and that the principle of least privilege is enforced consistently.
In this article, we go through how to audit and track Active Directory group membership changes. We will go through the native method first, and then we will show how much simpler the process is when using Lepide Active Directory Change Reporter.
## Track Active Directory Group Membership Changes using Event Logs
### Prerequisites
Before beginning the native auditing configuration, ensure you have: Windows Server Version : Windows Server 2008 R2 or later (Windows Server 2016 or later recommended for enhanced auditing features) Administrative Permissions : Domain Admin or equivalent privileges to modify Group Policy Objects and ADSI settings Group Policy Configuration : Access to Group Policy Management Console (GPMC) and the ability to create or modify GPOs linked to the domain
- Windows Server Version : Windows Server 2008 R2 or later (Windows Server 2016 or later recommended for enhanced auditing features)
- Administrative Permissions : Domain Admin or equivalent privileges to modify Group Policy Objects and ADSI settings
- Group Policy Configuration : Access to Group Policy Management Console (GPMC) and the ability to create or modify GPOs linked to the domain
Below are the steps for native auditing
### Step 1: Enable Active Directory Auditing through Group Policy
- Type GPMC.MSC in “Run” box and press “Enter.” The “Group Policy Management” console opens up.
- Go to “Forest” → “Domains” → “www.domain.com” in the left panel.
- Right-click the “Default Domain Policy” or any customized domain-wide policy. (However, we recommend you to create a new GPO, link it to the domain, and edit it).
- Select “Edit” to access “Group Policy Management Editor.”
- Next, navigate to “Computer Configuration” → “Policies” → “Windows Settings” → “Security Settings” → “Local Policies” → “Audit Policies”. Figure 1: Group Policy Management Editor
Figure 1: Group Policy Management Editor
- Management and access properties.
- Click to select the “Define these policy settings” option.
- Select both the “Success” and “Failure” checkboxes to enable audit policy for monitoring successful events.
- Now, close “Group Policy Management Editor”.
- After closing it, you will be back at “Group Policy Management Console”. Select the GPO that you have modified.
- In the “Security” filtering section in the right pane, click “Add” to apply this GPO to all objects of Active Directory. Type “Everyone” in the dialog box that opens up. Click “Check Names” and “OK” to add the value.
- Close “Group Policy Management Console”.
gpupdate /force
### Step 2: Enable Auditing of Active Directory through ADSI edit
- In “Start Menu” or in “Control Panel”, “Administrative Tools” and open “ADSI Edit.”
- Right-click the ADSI Edit node in the left panel and select “Connect To”.
- In the “Connection Settings” window, select “Default Naming Context” in the drop-down menu of selecting a well-known Naming Context. Figure 2: Connection Settings for ADSI Edit
Figure 2: Connection Settings for ADSI Edit
- Click “OK” to establish the connection to the Default Naming Context of the domain. It is a node displayed in the left tree pane, just below the top ADSI Edit node.
- Expand “Default Naming Context [dc.www.doamin.com]” and access the top node under it.
- Right-click this top node having the fully qualified domain name and click “Properties” in the context menu.
- In the properties, switch to the “Security” tab and click the “Advanced” button to access “Advanced Security Settings for www”.
- Switch to the “Auditing” tab and click the “Add” button to add a new auditing entry. It shows the “Auditing Entry for www” window on the screen. Figure 3: Auditing Entry window
Figure 3: Auditing Entry window
- Click “Select a principal” to add“Everyone”.
- Select type as “Success” and applies to as “This object and descendant objects.”
- Full Control
- List contents
- Read all properties
- Read permissions
- Click “OK”.
### Step 3: Track Group Membership changes through Event Viewer
To track the changes in Active Directory, open “Windows Event Viewer,” go to “Windows logs” → “Security.” Use the “Filter Current Log” in the right pane to find relevant events.
The following are some of the events related to group membership changes.
Event ID | Description
4727 | A security-enabled global group was created
4728 | A member was added to a security-enabled global group
4729 | A member was removed from a security-enabled global group
4730 | A security-enabled global group was deleted
4731 | A security-enabled local group was created
4732 | A member was added to a security-enabled local group
4733 | A member was removed from a security-enabled local group
4734 | A security-enabled local group was deleted
4756 | A member was added to a security-enabled universal group
4757 | A member was removed from a security-enabled universal group
Below screenshot indicates a Security Group is created.
Figure 4: A security-enabled group is created
The following screenshot shows more detail of this event.
Figure 5: Showing details. Test Group 1 is created.
The following screenshot filters all events related to changes in Active Directory Group Memberships.
Figure 6: Different events visible in the Event Viewer
### PowerShell Query Example
To programmatically query group membership change events, use the following PowerShell command:
Get-WinEvent -FilterHashtable @{LogName='Security'; ID=4728,4729,4732,4733,4756,4757} | Select-Object TimeCreated, Id, Message
### The Issues with Auditing AD Group Membership Changes Natively
Native auditing has significant limitations, especially when it comes to Active Directory and Group Policy. Multiple events are generated for a single change—for example, adding one member to a group can produce 2-3 separate log entries that must be correlated manually.
Looking for a critical change in real time is very difficult. The Security log generates thousands of events daily, making it challenging to identify relevant group membership changes without extensive filtering. It is also very difficult to draw conclusions, as events lack context on their own. You cannot see before and after values or understand the business impact of a change. In many cases, relying on native auditing when auditing AD group membership changes will not be enough to ensure the security and operability of Active Directory.
## How Lepide Change Reporter for AD (Free Tool) Helps
Lepide Change Reporter for Active Directory (Free Tool) overcomes the limitations of Native Auditing with detailed, contextual, and intelligent Active Directory auditing.
Lepide displays a single event for every change made so that you get all the critical audit information you need in a single pane of glass.
In the following image, you can see a “Group Modifications” report generated in solution. It shows all group membership changes made in a given period. It also shows you the answers to who, what, when, and where questions in a way that is simple to read and understand.
Figure 7: Group Modifications Report
Using Lepide, you’ll be able to get far more visibility into the states and changes of your Active Directory. You’ll be able to determine the effective permissions of your users, see when those permissions change and see what data the users have access to.
## Native Auditing vs. Lepide
Method | Complexity Level | Time Investment | Key Limitations
Native Event Viewer | High | Significant setup and ongoing monitoring | Multiple events per change, no context, difficult real-time detection
Lepide Change Reporter | Low | Minimal setup | Requires third-party tool installation
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
PowerShell
### How to Check AD User Account Status using PowerShell
### How to List and Filter Users in Entra ID using PowerShell
### How to Use Remove-Item PowerShell cmdlet to Delete Files

---

PAGE: How to Audit Active Directory Changes using Event Logs
FILE: how-to-track-changes-in-active-directory.html

# How to Audit Active Directory Changes using Event Logs
## On this page
- Prerequisites
- Enable Auditing Before Tracking Active Directory Changes
- How to Review Active Directory Audit Logs in Event Viewer
- How Lepide Active Directory Auditor Tracks Changes Made in AD
Active Directory changes such as user account modifications, group membership changes, computer account changes, and changes to directory objects can be recorded in the Security logs on domain controllers when the appropriate auditing is configured.
You can use Windows Event Viewer to find these events and determine who made a change, what object was affected, when the change occurred, and, for certain directory service changes, which attribute was modified.
This guide explains how to track Active Directory changes using Event Viewer and relevant Windows Security event IDs, including Directory Service Changes events (5136–5141) and Account Management events (47xx).
## Prerequisites
Before tracking Active Directory changes, make sure:
- The appropriate Advanced Audit Policy settings are enabled on your domain controllers.
- You have permission to access the Security logs on your domain controllers.
- Appropriate object-level auditing (SACLs) is configured where required for Directory Service Changes events.
## Enable Auditing Before Tracking Active Directory Changes
Before Windows can record the required Active Directory changes, the appropriate Advanced Audit Policy settings must be enabled on your domain controllers.
In Group Policy Management, these settings are available under: Computer Configuration → Policies → Windows Settings → Security Settings → Advanced Audit Policy Configuration → Audit Policies
For tracking common Active Directory changes, relevant audit subcategories include:
- Audit Directory Service Changes – records changes to Active Directory objects.
- Audit User Account Management – records user account management activities.
- Audit Security Group Management – records changes to security groups and their membership.
- Audit Computer Account Management – records computer account management activities.
Detailed Directory Service Changes events may also depend on appropriate object-level auditing entries (SACLs) being configured for the objects or containers you want to monitor.
For complete step-by-step instructions on configuring these audit policies and object-level auditing, see How to Enable Active Directory Auditing .
## How to Review Active Directory Audit Logs in Event Viewer
After configuring the required audit policies and object auditing, you can review Active Directory changes in the Security log on a domain controller.
- Open Server Manager → Tools → Event Viewer .
- Navigate to Windows Logs → Security .
- Click Filter Current Log in the Actions pane.
### Directory Service Changes
Event ID | Description
5136 | A directory service object was modified
5137 | A directory service object was created
5138 | A directory service object was undeleted
5139 | A directory service object was moved
5141 | A directory service object was deleted
### User Account Changes
4720 | A user account was created
4722 | A user account was enabled
4723 | An attempt was made to change an account’s password
4724 | An attempt was made to reset an account’s password
4725 | A user account was disabled
4726 | A user account was deleted
4738 | A user account was changed
4740 | A user account was locked out
### Security Group Membership Changes
4728 | A member was added to a security-enabled global group
4729 | A member was removed from a security-enabled global group
4732 | A member was added to a security-enabled local group
4733 | A member was removed from a security-enabled local group
4756 | A member was added to a security-enabled universal group
4757 | A member was removed from a security-enabled universal group
- Click OK to display the matching events.
- Open an event and review its details to determine who performed the action, which account or Active Directory object was affected, when the change occurred, and other information associated with the event.
For Event ID 5136, review fields such as Subject, Object, Attribute LDAP Display Name, Attribute Value, and Operation Type. An attribute modification can generate separate events showing Value Deleted for the previous value and Value Added for the new value.
## How Lepide Active Directory Auditor Tracks Changes Made in AD
For many users, manual auditing can be both time-consuming and unreliable, as you have to search lots of audit logs in the Event Viewer; it does not generate instant alerts and reports for Active Directory changes.
It is therefore recommended that you opt for an automated Active Directory auditing solution. One such solution is Lepide Active Directory Auditor , which enables users to pro-actively track, alert and report on changes being made to Active Directory.
Lepide’s Active Directory audit solution for records the details of every change made in the configuration of Active Directory and generates 90 reports in three different categories – Active Directory Modification Reports, Active Directory Security Reports, and Active Directory State Reports.
Below are some screenshots that show how our Active Directory auditing solution helps IT administrators track changes in Active Directory objects. Three reports are shown below; a report for objects created, objects deleted and objects modified.
- Object Created Report
- Object Deleted Report
- Object Modifications Report
You can also track other activities like successful and failed logon attempts, account lockouts, permissions changes, privilege user activities etc. easily with our solution.
### The Final Note
Lepide Active Directory Auditor for can actually make the whole Active Directory auditing process simpler through its intuitive user interface and sending real-time alerts as emails to desired recipients, as updates to LiveFeed widget, and as push-notifications to Lepide Mobile App to ensure the security of your Active Directory environment.
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
PowerShell
### List Scheduled Tasks on Windows Machines with PowerShell
SQL
### How to Get User Permissions in SQL Server
### How to Track Login Password Changes in SQL Server

---

PAGE: How to Track Changes Made by Exchange Administrators
FILE: how-to-track-changes-in-exchange-2016-made-by-admins.html

# How to Track Changes Made by Exchange Administrators
Time and again, IT administrators working on Exchange Servers struggle to find simple answers to important questions; such as who accessed and made changes to their database or who modified a specific email address policy etc. In an organization with a large number of employees working in collaboration within a network, it is not uncommon to see one or more users with authorized access to the server dismount the database, accidentally delete something or make unauthorized changes.
Thankfully, Microsoft introduced the administrator audit logging feature in Exchange to capture all modifications done by IT administrators in Exchange Servers natively.
## Steps to Track Exchange Server Changes with Native Auditing
Follow the below steps to monitor modifications done by administrators in Exchange Server
### Step 1 – Enable the Administrator Audit Logging.
Find the shortcut to Exchange Management Shell and open it. In the shell, type the below command in order to enable the admin audit logging feature:
Set-AdminAuditLogConfig -AdminAuditLogEnabled:$true
### Step 2 – Viewing the default setting of admin audit log.
In the Exchange Management Shell, type the following command to access the default settings of Admin audit log on the screen:
Get-AdminAuditLogConfig
Make sure that before running this command, you have enabled the Admin Audit Log using the above procedure. If the cmdlet: “TestCmdletLoggingEnabled” is set to false, it means Test-* will not be stored in the logs.
In case you desire to log Test-* cmdlets, then you should set the “TestCmdletLoggingEnabled” field to true as shown in the above screenshot. Note that the field: “AdminAuditLogCmdlets” is set to *, which means except Get-* and Search-* all cmdlets will be stored in the Admin Audit Log.
Also, the field: AdminAuditLogParameters is also set to * and the field AdminAuditLogExcludedCmdlets is set to none. While the former states that all parameters of cmdlets will also be logged, the latter corresponds to the fact that one can add those cmdlets here which they don’t want to see in the logs.
The field AdminAuditLogAgeLimit defines the time duration up to which the logs will be stored. By default, this value is set to 90 days.
### Step 3 – Carrying out Search operation in the administrator logs.
To search something in Administrator Audit Log, type the following command:
Search-AdminAuditLog
### Step 4 – Displaying Administrator logs
Once the above commands are run, the screen will automatically display the administrator logs that will track every single change made by administrator in Exchange 2016.
With the help of Administrator audit logging feature, users easily get notified about who is doing what modifications in their Exchange servers. However, for many users, it may be difficult to understand these PowerShell commands. If this is the case for you, it is recommended to deploy a third-party Exchange auditing solutions that can help track every change in the Exchange Server.
One such solution, Lepide Exchange Server Auditor, tracks and audits changes made to the Exchange Server whilst also generating alert notifications and reports.
### How Lepide Exchange Auditor Helps in Auditing Changes
Lepide Auditor for Exchange can easily detect changes made by administrators. Below is a screenshot that illustrates the changes made by administrators.
There are numerous other pre-defined Exchange audit reports available in the software, which can be shared with other users through email or by saving on a shared location at scheduled intervals. You can also delegate which users can view these reports through a Web Console.
Our Exchange auditing solution also lets you configure alerts to be delivered via email, updates to the Radar and as push notifications to the Mobile App whenever any critical change is detected.
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
Exchange Server
### How to Compare Permissions in Exchange Server
### How to Track Who Accessed Mailboxes in Exchange Server 2016
### How to Monitor the Health of Exchange Server

---

PAGE: How to Track Permission Changes on Exchange Server Mailboxes
FILE: how-to-track-exchange-server-mailbox-permission-changes.html

# How to Track Permission Changes on Exchange Server Mailboxes
## On this page
- Steps to Track Exchange Server Mailbox Permission Changes Natively
- Using Lepide Exchange Server Auditor to Track Permission Changes
IT compliance and security necessities require you to track Exchange Server mailbox permission changes. Anyone with full access permissions to another user’s mailbox has unrestricted access mailbox data which they can potentially compromise. If a “C” level executive’s account has been compromised, a data leakage incident can be devastating to the reputation and bottom line of the business. In this article, you will learn how to track Exchange Server mailbox permission changes (first with native auditing methods, and then with Lepide Exchange Server Auditor).
## Steps to Track Exchange Server Mailbox Permission Changes Natively
Please follow below steps:
### Step 1: Enable Administrator Audit Logging
Open the Exchange Management Shell. Check if “Administrator Audit Logging” is enabled by running the following command:
Get-AdminAuditLogConfig | FL AdminAuditLogEnabled
Figure 1 Check whether Administrator audit logging is enabled
As shown in the above image, in our lab, it is already enabled.
If Administrator Audit Logging is not enabled, the AdminAuditLogEnabled attribute’s value will be “False”, in that case, you can use the following command to enable it:
Set-AdminAuditLogConfig – AdminAuditLogEnabled $true
### Step 2: View Mailbox Permission Change Events
After Administrator audit logging has been enabled, all Exchange mailbox permissions change events will be logged. To view them, follow the below steps:
- Go to “Control Panel” ➔ “Administrative Tools” ➔ “Event Viewer”. You can also type “eventvwr” in “Run” box or at “Command Prompt” and press “Enter” key to access this window.
- Navigate to the “Applications and Services Logs” ➔ “MSExchange Management”.
- Search for the logs with cmdlet “Add-MailboxPermission”/”Remove-MailboxPermission”.
In the result, you can find all the logs with this cmdlet. To get more information about the event, double-click on it.
For example, the following “Event Properties” image taken in our lab shows a permission addition event. The cmdlet shows that “Administrator” has been given full access right over the “TestUser1’s” mailbox. To find out when the permission was granted, check the “Logged” field. To get other details, click on the “Details” tab.
Figure 2: Viewing “mailbox permission change log” in Event Viewer
## Using Lepide Exchange Server Auditor to Track Permission Changes
Now, we will show you how to track the same changes using Lepide Exchange Server Auditor – hopefully demonstrating how much easier and more powerful this method is than native auditing.
As shown in the following image, the same change has been captured by Lepide’s Exchange Server auditing solution. All the relevant information (including who granted the permission, to whom it was granted, when and over which mailbox) is available in a single line record:
Figure 3: Mailbox permission change report
### Conclusion
Lepide Exchange Server Auditor gives complete visibility into your Exchange Server mailbox permission changes. The predefined audit reports provide complete audit information that enables you to take quicker, more intelligence driven action to keep your critical servers secure from privilege abuse.
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
Exchange Server
### How to Compare Permissions in Exchange Server
### How to Track Who Accessed Mailboxes in Exchange Server 2016
### How to Monitor the Health of Exchange Server

---

PAGE: How to Track Login Password Changes in SQL Server
FILE: how-to-track-login-password-changes-in-sql-server.html

# How to Track Login Password Changes in SQL Server
## On this page
- Track Password Changes using SQL Server Management Studio
- How Lepide Helps
Login passwords for Microsoft SQL Server should never be changed by an end user without appropriate approval. However, by default, login password changes for SQL Server are not tracked, so if a login password is changed in your SQL server environment, you will have no way of knowing that it happened. You will also be unable to identify who changed the password. This absence of a password change log makes it a difficult task to manage the database. In addition, not having visibility over login changes means that your SQL Server security and critical data are both vulnerable and at risk from attack.
Password change events can be captured using SQL Server audit. However, this method requires knowledge of Transact-SQL scripting in SQL Server Management Studio. An alternative, more straightforward method is to use the Lepide Data Security Platform. The Lepide Solution provides an easy way to audit login password changes along with other auditing functionality including changes to database objects and permissions. It provides detailed information about the actions which were performed, when and by whom, so you can detect any potential threats more quickly and strengthen your SQL Server security.
In this guide we will first look at the native method of tracking password changes using SQL Server Management Studio and then the more straightforward solution using the Lepide Auditor for SQL Server.
## Track Password Changes using SQL Server Management Studio
Run SQL Management Studio and execute the following T-SQL code to create and enable a SQL Server audit and a SQL Server audit specification. Adjust the path to the logs as needed:
- Create a server audit CREATE SERVER AUDIT AuditSQL TO FILE ( FILEPATH ='\\SQL\Audit\' ) WITH ( QUEUE_DELAY = 1000, ON_FAILURE = CONTINUE ); GO
CREATE SERVER AUDIT AuditSQL TO FILE ( FILEPATH ='\\SQL\Audit\' ) WITH ( QUEUE_DELAY = 1000, ON_FAILURE = CONTINUE ); GO
- Create a server audit specification for login password changes CREATE SERVER AUDIT SPECIFICATION User_pw_change FOR SERVER AUDIT AuditSQL ADD (LOGIN_CHANGE_PASSWORD_GROUP); GO
CREATE SERVER AUDIT SPECIFICATION User_pw_change FOR SERVER AUDIT AuditSQL ADD (LOGIN_CHANGE_PASSWORD_GROUP); GO
- Enable the audit ALTER SERVER AUDIT AuditSQL WITH (STATE = ON); GO
To view login password changes, execute the following code in SQL Management Studio: SELECT * FROM sys.fn_get_audit_file ('\\SQL\Audit\*',default,default) WHERE action_id = 'PWR' GO
SELECT * FROM sys.fn_get_audit_file ('\\SQL\Audit\*',default,default) WHERE action_id = 'PWR' GO
Open the file produced by the script in MS Excel.
## How Lepide Helps
Lepide Auditor for SQL Server provides reporting for SQL Server changes using a range of pre-defined reports. One of these reports is the Login Changes Report for SQL Server and an example of this is given below:
To run this report:
- Select Lepide Auditor, Reports
- From here, Expand SQL Server and select the Login Changes Report
- Specify a date range if required
- Select Generate Report
The report is generated and can be filtered, sorted and exported to CSV and PDF formats.
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
SQL
### How to Get User Permissions in SQL Server
### How to View SQL Server Database File Locations
### How to List User Roles in SQL Server

---

PAGE: How to Check Password Change History in Active Directory
FILE: how-to-track-password-changes-and-resets-in-active-directory.html

# How to Check Password Change History in Active Directory
## On this page
- Audit Password Changes and Resets with Native Auditing
- How Lepide Active Directory Auditor Tracks Password Changes and Resets
- Native Auditing vs. Lepide Active Directory Auditor
- Frequently Asked Questions
To check password change history in Active Directory, enable Audit User Account Management through Group Policy and review the Security logs in Event Viewer on your domain controllers. Look for Event ID 4723 , which records an attempt to change an account’s password, and Event ID 4724 , which records an attempt to reset an account’s password.
These events can help you determine which account was affected, who initiated the password change or reset, and when the activity occurred. Active Directory does not provide a single built-in password change history report, so administrators typically use Event Viewer or PowerShell to find and review these events.
In this article, we’ll explain how to track password changes and resets using native Windows auditing and how to monitor these events using Lepide Active Directory Auditor.
## Audit Password Changes and Resets with Native Auditing
Auditing password changes and resets in Active Directory natively requires two main steps: configuring group policy settings to enable auditing, and then finding the corresponding Event ID in Windows Event Viewer.
### Prerequisites
Before you begin, ensure you have the following:
- Permissions : Domain Admin or delegated Group Policy management rights
- Supported Versions : Windows Server 2008 R2 or later
- Required Tools : Group Policy Management Console (GPMC), Event Viewer
### Step 1: Configuring Group Policy Settings to Enable Auditing
Follow below steps:
- Open the Run dialog box, type gpmc.msc , and click OK to open the Group Policy Management Console .
- In the left pane, navigate to Forest → Domains → your domain → Domain Controllers .
- Create a new GPO or select an existing custom GPO linked to the Domain Controllers OU . It is generally preferable to use a dedicated GPO rather than modify the Default Domain Controllers Policy .
- Right-click the GPO and select Edit to open the Group Policy Management Editor .
- Navigate to Computer Configuration → Policies → Windows Settings → Security Settings → Advanced Audit Policy Configuration → Audit Policies → Account Management .
- In the right pane, double-click Audit User Account Management .
- Select Configure the following audit events .
- Select Success to audit successful password change and reset events. Select Failure as well if you want to audit failed password change and reset attempts.
- Click Apply , and then click OK .
- Allow Group Policy to refresh, or run gpupdate /force on the domain controllers if you want the updated policy to be applied immediately.
### Step 2: Search for Password Change and Reset Event IDs 4723 and 4724
Once Auditing is enabled, perform the following steps in Event Viewer to view the events:
Event ID | Description
4723 | An attempt was made to change an account’s password.
4724 | An attempt was made to reset an account’s password.
- Open Event Viewer and navigate to Windows Logs → Security .
Under Subject , you can see the account that initiated the password change attempt.
Under Target Account , you can see the account whose password change was requested.
Event Details for a User-Initiated Password Change Attempt (Event ID 4723)
Under Subject , you can identify the account that initiated the password reset attempt.
Event Details for a Password Reset Attempt (Event ID 4724)
Under Target Account , you can identify the account whose password reset was requested.
Target Account Details for a Password Reset Attempt (Event ID 4724)
### Alternative Method: Query Password Events with PowerShell
You can also use PowerShell to retrieve password change and reset events from the Security log.
Retrieve password change events (Event ID 4723):
Get-WinEvent -FilterHashtable @{LogName='Security'; ID=4723} | Format-List
Retrieve password reset events (Event ID 4724):
Get-WinEvent -FilterHashtable @{LogName='Security'; ID=4724} | Format-List
Retrieve password change and reset events from the last 7 days:
Get-WinEvent -FilterHashtable @{LogName='Security'; ID=4723,4724; StartTime=(Get-Date).AddDays(-7)}
Export password change and reset events from the last 7 days to a CSV file:
Get-WinEvent -FilterHashtable @{LogName='Security'; ID=4723,4724; StartTime=(Get-Date).AddDays(-7)} | Export-Csv -Path "PasswordChanges.csv" -NoTypeInformation
## How Lepide Active Directory Auditor Tracks Password Changes and Resets
As you can see from the above, tracking password changes and resets using the Event Viewer is a bit of a pain. In general, event logs are noisy – and administrators can spend hours trawling through false positives or irrelevant information to find what they are looking for. Event logs also lack critical context.
Want a quicker, more comfortable, and straightforward means of determining when passwords are changed for user accounts? Lepide Active Directory Auditor can provide you with this level of in-depth visibility through real-time alerts and reports that help you overcome the limitations of native auditing. The screenshot given below shows the “Password Change Report.”
Password Change Report from Lepide
You can select an event and extract detailed information in a matter of clicks; including answers to critical information – object name, object path, email address, password last set, days since password set, etc.
Lepide also provides a simple report for tracking password resets in Active Directory. The screenshot given below shows the “User password reset” report. Simply select an event to extract in-depth information, including answers to the critical who, what, where and when questions, which enables you to spot suspicious activities.
User Password reset report from Lepide
## Native Auditing vs. Lepide Active Directory Auditor
Feature | Native Auditing | Lepide AD Auditor
Setup Complexity | Multiple GPO configurations required | Simple installation wizard
Real-Time Alerting | Not available natively | Built-in real-time alerts
Contextual Information | Limited (requires manual correlation) | Full context (who, what, where, when)
Time to Generate Reports | Hours (manual log searching) | Minutes (pre-built reports)
### Conclusion
After configuring auditing, you can carefully monitor password changes and password resets in real-time, including users with soon-to-expire passwords, users with already expired passwords, users whose passwords never expire, accounts with passwords due to be changed at next logon and recent logon failures.
## Frequently Asked Questions
Event ID 4723 is logged when a user changes their own password, while Event ID 4724 is logged when an administrator or another user resets someone else’s password.
By default, the Security event log retains events until it reaches its maximum size (typically 20 MB), then overwrites the oldest events. You can configure retention settings in Event Viewer properties or through Group Policy.
Yes. When you locate Event ID 4724 in the Security log, the “Subject” section shows the administrator who performed the reset, and the “Target Account” section shows whose password was reset.
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
Active Directory
### How to Find Out Who Unlocked a User Account in AD
### How To Check FSMO Role Changes
### How to Get a List of All Users from a Specific OU using PowerShell

---

PAGE: How to Track Permission and Configuration Changes in M365
FILE: how-to-track-permission-and-configuration-changes-in-microsoft-365.html

# How to Track Permission and Configuration Changes in Microsoft 365
## On this page
- Prerequisites
- Track Permission Changes in Microsoft 365
- Track Configuration Changes in Microsoft 365
- How Lepide Helps
- Frequently Asked Questions
As organizations deepen their reliance on Microsoft 365, the ability to detect and respond to changes in permissions and configurations is becoming essential. If you can’t answer “who changed what, and when?” you can’t secure your environment, pass an audit, or investigate an incident. That’s exactly why tracking permission and configuration changes in Microsoft 365 has become a core responsibility for IT and security teams.
Microsoft Purview Audit enables authorized administrators to search, filter, and review audit events across supported Microsoft 365 services, including Exchange Online, SharePoint Online, OneDrive for Business, Microsoft Teams, and Microsoft Entra ID.
This guide explains how to track permission and configuration changes with the help of the Microsoft Purview Audit feature.
Why Permission and Configuration Changes Matter
Permission and configuration changes have become an important part of Microsoft 365 for the following reasons:
- Security: Unauthorized permission changes, unexpected admin roles, and abused sharing links can put your data at risk. Detecting them early helps stop threats before they spread.
- Compliance: Regulations such as GDPR, HIPAA, SOX, and ISO 27001 are just a few that organizations are being compelled to follow. They require organizations to closely monitor how their sensitive data is distributed and keep track of any changes in access.
- Troubleshooting: Audit logs help identify the root cause of an issue. When an issue arises, it becomes simpler to determine the cause, whether it has to do with permissions, mailbox forwarding, or even a policy change.
Without visibility into these changes, organizations often rely on users to report problems instead of identifying them early.
## Prerequisites
Before setting up a full-scale monitoring program, certain technical and strategic prerequisites must be met.
Enable Microsoft Purview Audit: For most Microsoft 365 organizations, Unified Audit Logging is enabled by default. Administrators should verify that auditing is enabled, particularly in older or migrated tenants.
Required Permissions
- Audit Reader Role: View-only access to audit search results.
- Audit Logs Role: Audit (or Audit Logs) permissions are assigned through Microsoft Purview role groups such as Audit Reader or Audit Manager, depending on the required level of access.
- Global Administrator: Global Administrators have full access by default, though it’s best practice to assign narrower, purpose-built roles rather than relying on Global Administrator for routine audit work.
## Track Permission Changes in Microsoft 365
A permission change is any modification to access rights, group membership, sharing links, or administrative roles across Microsoft 365 resources. Permission changes are the most sensitive category to monitor, since they directly control who can access what. Here’s how to search for them using Microsoft Purview Audit.
- Open Microsoft Purview Audit: Sign in to the Microsoft Purview portal and navigate to Audit from the left-hand solutions menu. This is the central hub for all unified audit log activity across Microsoft 365.
- Date Range: Narrow this to the relevant investigation window; shorter ranges mean faster, more manageable results.
- Users (Optional): Filter to specific accounts if you already suspect who made the change.
- Workload (Optional): Scope the search to SharePoint, Exchange, Entra ID, etc.
- SharePoint Permission Changes: Examples include sharing permission updates, permission level changes, and other supported permission-related audit events. Not every permission inheritance change generates a dedicated audit event.
- File and Folder Sharing: New sharing links and external sharing grants.
- Microsoft Entra Role Assignments: Users added to or removed from admin roles.
- Mailbox Permission Changes: Search for Exchange Online administrative operations such as Add-MailboxPermission, Remove-MailboxPermission, Add-RecipientPermission, Remove-RecipientPermission, and related mailbox permission changes.
- Microsoft 365 Group Membership Changes: Additions or removals that affect downstream access.
- Who Made the Change: The initiating user or service account
- What Permissions Changed: The specific role, access level, or sharing setting affected.
- Target Object: The file, site, mailbox, or group to which the change applied.
- Timestamp: The exact date and time, useful for correlating with other events or incidents
## Track Configuration Changes in Microsoft 365
Configuration changes extend beyond permissions to include updates to security policies, administrative settings, connectors, compliance configurations, and workload-specific settings across Microsoft 365 services.
- Open Microsoft Purview Audit: As before, navigate to Microsoft Purview > Audit.
- Set your date range
- Apply user filters if needed
- Select the appropriate workload for the configuration area being investigated.
Workload | What to Search
Exchange Online | Transport rule creation or modification Events Mailbox Configuration Changes Connector Changes Mailbox Permission Changes
Microsoft Entra ID | Role Assignments Conditional Access Policy Updates Authentication Method Policy Changes Application Updates
SharePoint Online | Site Collection Settings Sharing Policy Change Site Administrator Changes Tenant Configuration Updates
Microsoft Teams | Meeting Policy Changes Messaging Policy Changes Calling Policy Changes Team Settings Changes
Microsoft Purview | Retention Policy Changes Sensitivity Label Updates DLP Policy Modifications eDiscovery Configuration Changes
Microsoft Defender for Office 365 | Defender administrative audit events related to Safe Links. Safe Attachments Anti-phishing policies Anti-malware policies
- Administrator who made the change
- Configuration Modified
- Time of Change
- Workload Affected
- Additional Event Details (where available; not all audit events include before-and-after values)
### Limitations of Native Auditing
Microsoft Purview Audit provides the audit data needed to investigate permission and configuration changes. Administrators often need to manually search audit logs across multiple Microsoft 365 workloads to reconstruct the full sequence of events. Depending on the Microsoft 365 service involved, audit details, retention periods, and available event information can also vary. As environments grow larger and more complex, investigating permission and configuration changes can become increasingly time-consuming.
## How Lepide Helps
Lepide Auditor for Microsoft 365 centralizes permission and configuration change auditing across Microsoft Entra ID, Exchange Online, SharePoint Online, OneDrive for Business, and Microsoft Teams, making it easier to identify exactly who changed what, when it changed, and where it occurred.
With Lepide, organizations can:
- Track permission changes across Microsoft Entra ID, SharePoint Online, OneDrive for Business, and Exchange Online, including role assignments, mailbox permissions, sharing permissions, and group membership changes.
- Audit configuration changes to Exchange Online, SharePoint Online, and Microsoft 365 settings with detailed information about who made the change, what was modified, and when it occurred, including before-and-after values, where available.
- Receive real-time alerts for critical permission and configuration changes, such as Global Administrator role assignments, mailbox permission modifications, external sharing changes, and other high-risk administrative activities.
- Use pre-built reports to quickly review permission changes, configuration updates, and administrative activity without manually searching audit logs, simplifying security investigations and compliance reporting.
By consolidating permission and configuration auditing into a single interface, Lepide helps security and IT teams detect unauthorized changes faster, investigate incidents more efficiently, and maintain stronger control over their Microsoft 365 environment.
## Frequently Asked Questions
The Microsoft 365 Unified Audit Log, accessed through Microsoft Purview Audit, records supported audit events across Microsoft 365 workloads. Supported permission and configuration changes generate audit events that can be searched through Microsoft Purview Audit.
In Microsoft Purview Audit, scope the search to the Microsoft Entra ID workload and filter for supported role assignment activities (such as adding or removing directory role members). This surfaces every instance where a user was added to or removed from an admin role, along with who performed the action and when it was performed, critical for catching unauthorized privilege escalation.
Search the audit log for Exchange Online activities related to mailbox permissions, such as Add-MailboxPermission or Add-RecipientPermission events. These records show the account that granted or revoked access (Full Access, Send As, or Send on Behalf), the target mailbox, and the timestamp of the change
Use Purview Audit to search for SharePoint and OneDrive sharing activities, including new sharing links, external access grants, and permission level changes. For ongoing compliance monitoring, many organizations schedule recurring searches or use a third-party tool like Lepide to generate automated compliance reports rather than running manual searches each time.
Microsoft Purview alert policies can be configured to notify administrators when supported audited activities occur, such as users being added to admin roles or other selected high-risk events.
For most organizations, Unified Audit Logging is already enabled by default. Administrators should verify this setting, especially in older tenants
Native audit log retention depends on licensing for some tiers, and searches must be run manually unless alert policies are configured. The log also does not always present before-and-after values in an easily readable format, which can slow down investigations
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
Microsoft 365
### How to Monitor Mailbox, Teams, and OneDrive Activity
### How to Audit User Activities Across Microsoft 365
### How to Investigate Risky Sign-ins in Microsoft Entra ID

---

PAGE: How to Audit Permissions Changes in Active Directory
FILE: how-to-track-permission-changes-in-active-directory.html

# How to Audit Permissions Changes in Active Directory
## On this page
- Detecting Permission changes in Active Directory using Native Auditing
- Audit Permission Changes with Lepide Active Directory Auditor
## Detecting Permission changes in Active Directory using Native Auditing
### Step 1: Modify an existing or a new Group Policy Object
- Go to “Control Panel” ➔ “Administrative Tools”, double-click “Group Policy Management Console” to access its window.
- Navigate to “Forest” ➔ “Domains” ➔ “www.domain.com” in the left panel.
- Right-click “Default domain policy” or any customized domain wide policy. NOTE: Our experts recommended to create a new customized GPO, link it to the domain and edit it from there. Click “Edit” option in this menu to open the window of “Group Policy Management Editor”.
- Go to “Computer Configuration” ➔ “Policies” ➔ “Windows Settings” ➔ “Security Settings” ➔ “Advanced Audit Policy Configuration” ➔ “Audit Policies”.
- Click “Audit Policies” and all of the policies are displayed in right panel. Figure 1: “Group Policy Management Editor”
Figure 1: “Group Policy Management Editor”
- Double-click “DS Access” to define the required settings.
- Right-click “Audit Directory Service Changes” policy and click “Properties” option to access policy properties. Figure 2: Enable policy for both “Success” and “Failure”
Figure 2: Enable policy for both “Success” and “Failure”
- Click “Define these policy settings” option to select it.
- Click checkboxes of both “Success” and “Failure”.
- Click “Apply” and “OK”.
- Close “Group Policy Management Editor” window.
### Step 2: Enable auditing using ADSI
- In the “Run” box or “Command Prompt”, type “ADSIEdit.msc” and press “Enter” key to open its console
- Right-click “ADSI Edit”, a top most node in the left panel.
- Select “Connect to” in the context menu to access “Connection Settings” window.
- To establish a connection with a naming context, click “Select a well known naming context”.
- Click “Default naming context” in the drop-down menu. Figure 3: “Connection Settings” window
Figure 3: “Connection Settings” window
- Right-click “DC=www,DC=domain,DC=com” under “Default naming context” in the left panel.
- Click “Properties” in the context menu to access the properties of above node.
- In its window, switch to “Security” tab. Figure 4: “Security” tab in Properties
Figure 4: “Security” tab in Properties
- Click “Advanced” to open “Advanced Security Settings” window.
- Switch to “Auditing” tab. Figure 5: “Advanced Security Settings” window
Figure 5: “Advanced Security Settings” window
- To add an auditing entry, click “Add”. Figure 6: “Auditing Entry” window
Figure 6: “Auditing Entry” window
- In “Auditing Entry” window, click “Select a principal” and add “Everyone” (any specific user, computer, group or service account can be added).
- Select “All” in “Types” drop-down menu.
- In “Applies to” drop-down menu, select “This object and all descendent objects”.
- In “Permissions” section, select only “Modify permissions” option. Uncheck all other permissions.
- Click “OK”.
- You can see auditing entry with this permission in “Auditing” tab of “Advanced Security Settings” window.
- Click “Apply” and “OK” to close “Advanced Security Settings” window. It takes you back to “Security” tab for object properties.
- Here also, click “Apply” and “OK” to close the properties window.
- Close “ADSIEdit” window.
### Step 3: View the event in Event Viewer
- In “Event Viewer” window, go to “Windows Logs” ➔ “Security” logs.
- Click on “Filter current log” under “Action” in the right panel.
- Search for Event ID 5136 that identifies permission changes in Active Directory.You can double-click on the searched event to view “Event Properties”. Figure 7: Event Properties – Permission changes in Active Directory
Figure 7: Event Properties – Permission changes in Active Directory
Get-EventLog Security –Newest 10 | Where-Object {$_.EventID –eq 5136} | Format-List
Figure 8: Event details captured using “Active Directory Module for Windows PowerShell.”
## Audit Permission Changes with Lepide Active Directory Auditor
Figure 9: Permissions Modification Report
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
Microsoft 365
### How to Investigate Risky Sign-ins in Microsoft Entra ID
### What is Entra ID Sign-in Error Code 50126?
### How to Find Admin Users in Microsoft 365

---

PAGE: How to Audit Permission Changes on File Servers
FILE: how-to-track-permission-changes-on-file-servers.html

# How to Audit Permission Changes on File Servers
## On this page
- Steps to Audit Permission Changes on File Servers using Event Logs
- How Lepide File Server Auditor Tracks Permission Changes
## Steps to Audit Permission Changes on File Servers using Event Logs
### Step 1: Open Local Security Policy
Figure 1: Local Security Policy
### Step 2: Enable Audit Object Access policy.
Figure 2: Local Security Policies
Figure 3: Audit Object Access Properties
### Step 3: Track permission changes
Figure 4: Properties Window
### Step 4: Add a new auditing entry
Figure 5: Add a new audit entry
Figure 6: Add a new Audit Entry
Figure 7: Select user
Figure 8: Creating auditing entry
### Step 5: View changes in Event Viewer
Figure 9: Windows Event Viewer
### Step 6: Search for the Event ID 4670
Figure 10: Event properties window
## How Lepide File Server Auditor Tracks Permission Changes
- What – Permission that was changed.
- When – When it was changed.
- Who – Who changed the permission.
- Object Name – File or folder, whose permission was changed.
- Object Path – The location of the object.
- Operation – What was exact operation, what was changed
- Process Name – process name
- From – From which computer the permission was changed.
### Conclusion:
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
Microsoft 365
### How to Monitor Mailbox, Teams, and OneDrive Activity
### How to Track Permission and Configuration Changes in Microsoft 365
### How to Audit User Activities Across Microsoft 365

---

PAGE: How to Check Files and Folders Permissions in Windows
FILE: how-to-track-permissions-applied-on-files-and-folders-in-windows-file-server.html

# How to Check Files and Folders Permissions in Windows
## On this page
- How to Check File and Folder Permissions in Windows File Server
- Understanding NTFS and Share Permissions
- Limitations of Checking File and Folder Permissions Using Native Windows Tools
- How Lepide File Server Auditor Analyzes File and Folder Permissions
- Frequently Asked Questions
- NTFS Permissions: Right-click the file or folder → Properties → Security → Advanced.
- Share Permissions: Right-click the shared folder → Properties → Sharing → Advanced Sharing → Permissions.
- Effective Permissions: Open Advanced Security Settings → Effective Access → Select a user → View effective access.
For files and folders accessed over a network share, both NTFS and share permissions determine the user’s access.
File and folder permissions in Windows determine which users and groups can access, modify, or manage files and folders. Regularly reviewing these permissions helps administrators identify excessive access, verify user permissions, and protect sensitive data from unauthorized access.
On Windows File Servers, administrators can check NTFS permissions, share permissions, and effective permissions using built-in Windows tools.
## How to Check File and Folder Permissions in Windows File Server
You can use File Explorer to check the permissions assigned to files and folders in Windows Server. The following methods explain how to view NTFS permissions, check share permissions on shared folders, and determine effective permissions for a specific user.
### Check NTFS Permissions on Files and Folders
NTFS permissions determine which users and groups can access, modify, or manage files and folders stored on NTFS volumes.
- Locate the File or Folder: Open File Explorer and navigate to the file or folder whose permissions you want to check.
- Open Properties: Right-click the file or folder and select Properties .
- Open Advanced Security Settings: Select the Security tab to view the users and groups listed for the object. Click Advanced to view detailed permission entries.
- Review NTFS Permissions: In the Permissions tab, review the users and groups, their assigned access rights, and whether permissions are inherited or explicitly assigned. The Inherited from column identifies the parent object from which a permission entry is inherited. Entries marked None are explicitly assigned.
### Check Share Permissions on a Shared Folder
Share permissions control access to shared folders over the network. They work alongside NTFS permissions to determine what users can access through a network share.
- Locate the Shared Folder: Open File Explorer and navigate to the shared folder whose permissions you want to check.
- Open Share Permissions: Right-click the folder and select Properties → Sharing → Advanced Sharing → Permissions.
- Review Share Permissions: Check the users and groups listed under Group or user names . Select each entry to view its assigned permissions, including Read , Change , and Full Control , and any configured Deny entries.
### Check Effective Permissions for a User
Effective permissions help administrators determine the access a particular user or group has to a file or folder after Windows evaluates applicable NTFS permission entries, including inherited permissions and group memberships.
- Open Advanced Security Settings: Right-click the file or folder and select Properties → Security → Advanced.
- Select Effective Access: In the Advanced Security Settings window, open the Effective Access tab.
- Select a User or Group: Click Select a user , enter the user or group name, and click OK .
- View Effective Access: Click View effective access to calculate and display the selected identity’s effective NTFS permissions.
Note: For files and folders accessed through a network share, share permissions also restrict access. The Effective Access results should not be treated as a complete assessment of network access unless the applicable share permissions have also been evaluated.
## Understanding NTFS and Share Permissions
Windows File Server uses NTFS permissions and share permissions to control access to files and folders. NTFS permissions apply to files and folders stored on NTFS volumes, while share permissions control access through network shares.
NTFS Permissions | Share Permissions
Apply to individual files and folders. | Apply to shared folders.
Control local and network access. | Control access through network shares.
Include permissions such as Read, Write, Modify, and Full Control. | Include Read, Change, and Full Control.
Support permission inheritance from parent folders. | Do not use NTFS-style permission inheritance.
When users access files or folders over a network share, both NTFS and share permissions apply. The resulting access is restricted by both permission sets. When accessing files locally, only NTFS permissions apply.
## Limitations of Checking File and Folder Permissions Using Native Windows Tools
Windows File Explorer provides a straightforward way to check file and folder permissions, but reviewing access across large file server environments can be challenging.
- Manual Permission Reviews: Administrators must inspect individual files and folders, making it time-consuming to review permissions across multiple directories and file servers.
- Complex Group Memberships: Users may inherit access through multiple Active Directory security groups, including nested groups, making it difficult to determine who has access to specific resources.
- NTFS and Share Permission Complexity: Administrators must consider both NTFS and share permissions to understand access through network shares.
- Limited Centralized Reporting: File Explorer does not provide a consolidated permissions report across multiple folders and file servers.
- Difficulty Identifying Excessive Access: Finding users or groups with unnecessary access to sensitive files and folders requires additional investigation, especially in environments with complex permission structures.
## How Lepide File Server Auditor Analyzes File and Folder Permissions
With comprehensive permissions management software like Lepide File Server Auditor in place, administrators can analyze current effective permissions held by users on files and folders, as well as modifications made to permissions.
Our solution allows you to view permissions assigned to everyone, filter and sort reports, identify stale objects, and determine whether permission inheritance is broken at a particular level.
Lepide File Server Auditor generates reports for inherited, direct, and indirect permissions. All 13 default permissions are represented using different colors and icons in our reports.
Effective permissions on an object are calculated after carefully analyzing and comparing both the NTFS and share permissions being applied.
You can also keep track of all changes in the permissions of files and folders and roll back any applied permissions .
Lepide can add more context to your permissions management by classifying files that contain sensitive data . With this context, you can track who has access to sensitive, regulated data and receive alerts when permissions are changed.
## Frequently Asked Questions
Full Control allows users to read, write, modify, and delete files and folders, as well as change permissions and take ownership. Modify allows users to read, write, modify, and delete files and folders but does not include the ability to change permissions or take ownership.
NTFS permissions are access controls that determine which users and groups can access, modify, or manage files and folders stored on NTFS volumes. They apply to both local and network access and include permissions such as Read, Write, Modify, and Full Control.
Permission inheritance allows files and subfolders to receive inheritable permissions from their parent folder. Administrators can also assign explicit permissions or disable inheritance to control access to specific files and folders.
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
PowerShell
### How to Use Remove-Item PowerShell cmdlet to Delete Files
### How to Get an Access Control List (ACL) for Folders and Subfolders
### How to Monitor New File Creation in Folders with PowerShell

---

PAGE: How to Track Privileged Users’ Activities in Active Directory
FILE: how-to-track-privileged-user-activities-in-active-directory.html

# How to Track Privileged Users’ Activities in Active Directory
## On this page
- Steps to Track Privileged Users’ Activities with Native Auditing
- How Lepide Active Directory Auditor Tracks Activities of Privileged Users
In the Active Directory, privileged accounts have controlling rights and permissions, and they can do all the designated tasks in the Active Directory, on domain controllers, and on client computers. On the flip side, privileged account abuse can result in data breaches, downtime, failed compliance audits, and other worse situations. In this article, the process of tracking activities of privileged user accounts through native method is explained. Towards the end of the article, an easier way of tracking Active Directory is also added.
## Steps to Track Privileged Users’ Activities with Native Auditing
### Step 1 – Identify the privileged user accounts
Following users, groups and accounts are considered as Privileged Accounts.
- Members of administrative groups. If a group is a member of any administrative group, then all members of this group will also be Privileged Users.
- Users/Groups who have received administrative privileges through their Organizational Unit.
- Local user accounts and service accounts that may have received administrative privileges locally on domain controllers.
- Users who have privileges to reset passwords and unlock accounts of other users.
- Users who can access Service Accounts having administrative privileges.
- Users who have write access to Group Policy Objects related to domain controllers.
- Users who have access to any application that manages Active Directory.
- Users who are administrator of Virtual System Environment.
Majorly, you can use “Active Directory Users and Computers”, “Group Policy Management Console”, and any virtualization application to list all privileged users. You may also have to run customized scripts to find out other privileged user accounts.
For example, you can browse any Administrative Group to view its members. All of them are privileged users.
Figure 1: “Member of” tab of “Properties” of DomainAdmins Group
Here, all members (including users and groups) are privileged accounts. As “TestUser” is also a member of “DomainAdmins” group, so all members of “TestUser” are also privileged users.
### Step 2: Configuring the required audit policies
Follow the below steps to set up the necessary audit policies:
- Go to “Start” ➔ “Administrative Tools” ➔ “Group Policy Management”.
- Go to “Forest” ➔ “Domains” ➔ domain name ➔ “Domain Controllers”. Here, you have to edit default or other group policy object created at domain controller level.
- Right-click on “Default Domain Controllers Policy” or another policy, click “Edit”.
- “Group Policy Management Editor” window opens up.
- Go to “Computer Configuration” ➔ “Policies” ➔ “Windows Settings” ➔ “Security Settings” ➔ “Local Policies”, and select “Audit Policy”. It lists all of its sub-policies in the right panel, which are listed here in the following table.
Table 1: List of Local Audit Policies
Local Audit Policies | Additional Configuration | Purpose
Account logon events | Validating account credential by computer.
Account management | Enable this audit to track account name change, account enabling and disabling, account creation and deletion, account password change, and user group change.
Directory service access | Specify SACL for objects | When someone accesses an Active Directory Service object that has its own system access control list (SACL).
Logon events | When someone logs on or off a computer (both manual and network logon).
Object access | Specify SACL for objects with types of access | Access non-AD objects such as files, folders, printers, registry keys and other objects.
Policy change | Changes to local security policies, user rights assignments, auditing policies, and trust policies.
Privilege use | When someone exercises a user right.
Process tracking | Process creation, termination, handle duplication, and indirect object access.
System events | System generated events.
- You have to select what all policies you want to enable. It is recommended to enable a policy for both its successful and failure events.
Figure 2: Configuring audit policies
- Double-click the necessary policy on the right based on your specific requirement. It displays the policy properties.
- In “Properties” window, click “Define these settings” checkbox.
- Select “Success” or “Failure”, or both.
- Click “Apply” and “OK” to close “Properties” window.
### Step 3 – Configuring the advanced audit policy
In the same Group Policy Management Editor, go to “Computer Configuration” ➔ “Policies” ➔ “Windows Settings” ➔ “Security Settings” ➔ “Advanced Audit Policy Configuration”. Select “Audit Policies” to list all of its policies in the right panel, which are listed herein below.
Table 2: List of Advanced Audit Policies
Advanced Security Audit Policies (Categories) | Purpose
Account logon | To track domain attempts to authenticate account data, either to a domain controller (DC) or a local Security Accounts Manager (SAM).
Account management | To audit changes to user and computer accounts and groups.
Detailed tracking | To track activities of applications, how a computer is being used, and the activities of users on that computer.
Directory service access | To monitor attempts to access and modify objects in Active Directory Domain Services (AD DS). These audit events are logged only on DCs.
Logon/Logoff events | To audit attempts to log on to a computer interactively or over a network. This auditing is very useful for tracking user activity and identifying potential attacks on network resources.
Object access | To track attempts to access specific objects or types of objects on a network or computer.
Policy change | To audit changes to important security policies on a local system or network.
Privilege use | To track privilege use security policy settings and audit events allow you to track the use of certain privileges on one or more systems.
System | To monitor system-level changes to a computer that are not included in other categories and that have potential security implications.
Global Object Access Auditing | Global Object Access Auditing policy settings allow administrators to define computer system access control lists (SACLs) per object type for either the file system or registry.
Here, you have to decide what all policies you want to enable. Double-click a policy under any subcategory (listed above). Configure it for both “Success” and “Failure” options.
Figure 3: Configuring advanced audit policy
Similarly, you can set more audit policies if required.
### Step 4 – View events using Windows Event Viewer
After you have enabled the auditing, you can use Event Viewer to see the logs and investigate events. Perform the following steps.
- Go to “Start” ➔ “Administrative Tools” ➔ “Event Viewer”.
- Expand “Windows Logs” and select “Security”. Event Viewer shows you all the events logged in security logs.
- To see events for a specific privileged account, you can either make a search using “Find” option or create a custom view to show the events generated by a particular user only. For our example, we have created a custom view “User Modifications” to see modifications in user accounts made by Privileged Users. Following is a screenshot of deleting a user account by “TestAdmin” – a privileged user. Figure 4: User Account deleted by TestAdmin – a Privileged User
Figure 4: User Account deleted by TestAdmin – a Privileged User
Native methods to audit the domain are complex in nature. There can be more than two events for a particular task like creation or deletion of a user. It increases noise in the audit data and consumes the important time of IT Auditor.
The Administrator may also have to run PowerShell Scripts (downloaded from Internet) to create a handy report. Such reports are more than necessary to track all activities performed by privileged user accounts.
## How Lepide Active Directory Auditor Tracks Activities of Privileged Users
Lepide Active Directory Auditor (part of Lepide Data Security Platform) overcomes the drawbacks of native auditing and provides a better way to audit user activities performed in Active Directory.
In the following image, “Admin Group Changes” report has been shown that displays all changes made by “Administrator” (a privileged account).
Figure 5: Tracking privileged user activities
### Conclusion
In this article, the native method to monitor privileged users’ activity has been explained. However, sometimes you may find the process as reactive, noisy and not very user-friendly. Therefore, Lepide’s Active Directory audit software can be preferred to audit privilege users easily.
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
Group Policy
### How to Audit Group Policy Changes Using Event Logs
### How to Track Who Deleted a GPO in Active Directory
### PowerShell to Backup and Restore Group Policy Objects

---

PAGE: How to Track Exchange Server Shared Mailboxes Access using EAC
FILE: how-to-track-shared-exchange-mailboxes-access.html

# How to Track Exchange Server Shared Mailboxes Access using EAC
## On this page
- Steps to Audit Shared Mailbox Access using EAC
- Use Lepide Exchange Server Auditor to Audit Shared Mailbox Access
In many organizations you will commonly find multiple users accessing the same mailboxes, which can lead to some users having unauthorized access to sensitive data. It is very important to have suitable monitoring mechanisms in place to make sure that only those with the correct permissions have access to the correct data in shared mailboxes. PowerShell cmdlets enable tracking of shared mailbox access. Using PowerShell cmdlets you can enable mailbox auditing and then view the audit reports in the Exchange Admin Center.
With the launch of Exchange Server 2013, audit reports can be accessed through the Exchange Admin Center (EAC) too. In this article, we will show you show to generate these reports using PowerShell commands and view them using the EAC.
## Steps to Audit Shared Mailbox Access using EAC
Please follow below steps
### Step 1. Enabling Auditing for Shared Mailbox
In order to enable shared mailbox auditing, run the following cmdlets in the Exchange Management Shell:
Set-Mailbox –Identity “TestUser1” -AuditEnabled $true
In the above cmdlet, “TestUser1” is the mailbox id of the shared mailbox
### Step 2. Checking the Audit Status of Mailbox
After you have enabled the auditing, you can confirm it by running the below cmdlets:
Get-Mailbox TestUser1 |FL
As you can see in the above image, the “AuditEnabled” parameter is showing “True”.
### Step 3. Generate a Non-Owner Mailbox Access Report
Open the “Exchange admin center”, go to “compliance management”, click on “auditing” tab at the top, and click on “Run a non-owner mailbox access report”.
### Step 4. Search for Audit Entries
When the search window opens up, enter the start date, and end date. Go to “Search for access by” section, select “All non-owners” from the drop down, and click on “Search”. After the search is over, a list showing audited mailboxes and the last accessed times will be displayed on the bottom-left section. If you click on a mailbox in the list, its audit details will be displayed in the bottom-right corner.
## Use Lepide Exchange Server Auditor to Audit Shared Mailbox Access
Lepide Exchange Server Auditor is an automated solution that allows users to audit shared mailboxes in real time. Simply add the Exchange Server to the solution, and it will start auditing the chosen server. There are pre-defined audit reports available to for all manner of security, systems management and compliance questions you may want answered. The below report gives details of a shared mailbox accessed by a non-owner. As you can see the answers to the “who, what, when, and where” questions can be found in one record:
### Conclusion
Shared mailboxes in Exchange can be accessed by many users who have the required permissions. To ensure that these shared inboxes are secure, it is imperative to regularly audit user activities. This can be done using the native Exchange tools, but the process can be time consuming and reactive. To ensure real-time auditing of Exchange Server shared mailboxes, you may wish to deploy a pro-active solution, like Lepide’s Exchange Server audit solution. This solution automates auditing to help tighten security and enables organizations meet regulatory compliance challenges.
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
Exchange Server
### How to Compare Permissions in Exchange Server
### How to Track Who Accessed Mailboxes in Exchange Server 2016
### How to Monitor the Health of Exchange Server

---

PAGE: How to Track Who Created a User Account in Active Directory
FILE: how-to-track-user-creation-in-active-directory.html

# How to Track Who Created a User Account in Active Directory
## On this page
- Steps to Track Active Directory User Creation with Native Auditing
- How Lepide Active Directory Auditor Tracks User Creation in AD
In the context of IT compliance and IT security, a common question that IT managers ask is, “How do I keep track of user creations in Active Directory?” To answer this question, you have to enable the audit of Account Management in Group Policy Objects at the primary domain controller, and search for the security logs through the event viewer. In this article, you will see the way to audit user creation in Active Directory. Later on, you will also see a simpler, quicker, and better option to achieve the same objective through Lepide Active Directory Auditor.
## Steps to Track Active Directory User Creation with Native Auditing
### Step 1: Create New Policy or Modify an Existing Policy
- Open “Group Policy Management Console”.
- Create a new group policy object at the domain controller level and provide a name to it.
- Right-click on the policy and click “Edit”. NOTE: You can also modify an existing Group Policy Object.
### Step 2: Enable Account Management Policy
- In Group Policy Management Console Editor, go to “Computer Configuration” → “Policies” → “Windows Settings” → “Security Settings” → “Local Policies”.
- Click “Audit Policy”. All of its audit policies are displayed in the right pane.
- Double-click “Audit Account Management” to access its properties.
- Select “Define these policy settings” checkbox.
- Now, click both “Success” and “Failure” checkboxes.
- Click “Apply” and “OK” to close the “Properties” window.
- Close “Group Policy Management Editor” and “Group Policy Management” windows.
### Step 3. Relevant Event IDs
- Once you have done the audit settings, Event Viewer displays the following events for User Creations in the security log.
- Event ID 4720 is displayed for User Creation in Windows Server 2016, Windows Server 2012 R2, Windows Server 2012, Windows Server 2008 R2, Windows Server 2007, Windows 8.1, Windows 8, and Windows 7.
- The corresponding Event Id for Windows 2003 is 624.
### Step 4: View the Event in Event Viewer
Perform the following steps:
- In the “Event Viewer” window, go to Windows → Security.
- Click “Filter Current Log” to open its window, and search for the relevant event ID that is “4720” or “624” depending on the Windows version.
- Double – click on the event to open “Properties” window.
It has two tabs: “General” and “Details”. The “General” tab show you the name of the person ‘who’ created the account in the “Account Name” field, and when this account was created in the “Logged” field, some other details are also there. On the “Details” tab, you get more information about the event.
## How Lepide Active Directory Auditor Tracks User Creation in AD
In the following image, you can see “User Creation” report of Lepide Active Directory Auditor which gives information about all user additions done in Active Directory in a given time-period. The report has “Grid View” and “Graph View” to present the same information in two different ways. The records can be sorted, filtered and exported to hard disk.
### Conclusion
In this article, you have gone through two ways of tracking user additions in Active Directory. While the native auditing is also useful, at times it can get complex and time-consuming because of noise. The second option is Lepide Active Directory Auditor, a trusted AD auditing solution.
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
Group Policy
### How to Disable Control Panel using Group Policy
### How to Use Group Policy to Map Network Drives on Windows
### How to Audit Group Policy Changes Using Event Logs

---

PAGE: How to Track Who Accessed Mailboxes in Exchange Server 2016
FILE: how-to-track-who-accessed-mailboxes-in-exchange-server-2016.html

# How to Track Who Accessed Mailboxes in Exchange Server 2016
## On this page
- Steps to Track Mailboxes Access with Native Auditing
- Audit Mailbox Access with Lepide Exchange Server Auditor Auditing non-owner mailbox access is a vital aspect of ensuring your mailboxes remain safe and secure. In order to truly ensure that you know what is happening within your Exchange Server, it may be wise to deploy a proactive solution like Lepide Exchange Server Auditor (part of Lepide Data Security Platform). Following report shows all non-owner accesses made to a user mailbox. Figure 5: All Modifications in Exchange Server Report The above report gives details of who accessed a mailbox (user or a group), when and from where. You get all these details in one single record.
Exchange Server Mailboxes contain high business impact information (HBI) and personally identifiable information (PII), making them a prime target for attackers. Whenever there is non-owner access to a mailbox, it could lead to inappropriate access to sensitive data. Knowing when and where a mailbox has been accessed by a non-owner is critical to mailbox security. To ensure the security of a mailbox, it is important to regularly audit the user activities within them. This can be achieved using native Exchange auditing tools. The details of how to do this are below:
## Steps to Track Mailboxes Access with Native Auditing
### Step 1. Check whether Mailbox Audit Logging is enabled
Go to ‘Start’ menu and open the ‘Exchange Management Shell.’ In the Shell, type the below command to get the ‘Exchange Server.’ In the shell, type the following command to verify whether auditing is enabled on a mailbox.
Get-Mailbox –Identity TestUser1 | Format-List *audit*
If Audit is enabled, you will get a true value. Under AuditAdmin and Audit Delegate, you will get all the functions the mailbox can perform.
Figure 1: Check Mailbox Auditing for TestUser1
### Step 2. Enable-Mailbox Audit Logging
To enable mailbox audit logging, type the below command in Exchange Management Shell:
Set-Mailbox -Identity “TestUser1” -AuditEnabled $True
This command enables audit for TestUser1
Figure 2: EnableMailbox Audit Logging for TestUser1
### Step 3. Enable-Mailbox audit logging for users and operations
Administrators, delegates or owners can enable mailbox auditing for specified operations. Run the below commands in Exchange Management Shell:
Set-Mailbox -Identity “TestUser1” -AuditAdminHardDelete, SoftDelete -AuditEnabled $True
Set-Mailbox -Identity “TestUser1” -AuditDelegateSendAsSendOnBehalf -AuditEnabled $True
Set-Mailbox -Identity” TestUser1” -AuditOwnerMoveToDeletedItems –AuditEnabled $True
Figure 3: EnableMailbox audit logging for TestUser1 by operations
### Step 4. Get-Mailbox audit log data for one or more mailboxes
To get the audit log data by email (for TestUser1 mailbox), run:
New-MailboxAuditLogSearch –Mailboxes “TestUser1” –LogonTypes admin, Delegate –StartDate 07/12/2017 –EndDate 11/12/2017 –StatusMailRecipientsadministrator@www.domain.com –ShowDetails
Here, you will get information on logon details, start and end audit date, and recipients mail address on which you will receive mail.
Figure 4: Get audit log data for accesses made to TestUser1 by email
An Administrator can also view the audit log for mailbox access in the Exchange Administrative Center.
### Issues with the Native Method
The above method requires a sound knowledge of Exchange Management Shell. It can also be time-consuming and complex to perform. Using the native method may also be too reactive, meaning you could miss the chance to prevent a security breach before it spirals out of control. Administrators also have to create the audit entries manually for an audit report, which can be time consuming.
## Audit Mailbox Access with Lepide Exchange Server Auditor Auditing non-owner mailbox access is a vital aspect of ensuring your mailboxes remain safe and secure. In order to truly ensure that you know what is happening within your Exchange Server, it may be wise to deploy a proactive solution like Lepide Exchange Server Auditor (part of Lepide Data Security Platform) . Following report shows all non-owner accesses made to a user mailbox. Figure 5: All Modifications in Exchange Server Report The above report gives details of who accessed a mailbox (user or a group), when and from where. You get all these details in one single record.
Auditing non-owner mailbox access is a vital aspect of ensuring your mailboxes remain safe and secure. In order to truly ensure that you know what is happening within your Exchange Server, it may be wise to deploy a proactive solution like Lepide Exchange Server Auditor (part of Lepide Data Security Platform) .
Following report shows all non-owner accesses made to a user mailbox.
Figure 5: All Modifications in Exchange Server Report
The above report gives details of who accessed a mailbox (user or a group), when and from where. You get all these details in one single record.
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
Exchange Server
### How to Compare Permissions in Exchange Server
### How to Monitor the Health of Exchange Server
### How to Track Permission Changes on Exchange Server Mailboxes

---

PAGE: How to Audit File Access Events on Windows File Server
FILE: how-to-track-who-read-files-on-your-windows-file-servers.html

# How to Audit Who Read a File on Windows File Server
## On this page
- Prerequisites
- How to Audit File Access on Windows File Server Using Event Logs
- Limitations of Native Auditing
- How Lepide File Server Auditor Helps
- Frequently Asked Questions
File access auditing is a Windows security feature that can record when users read, modify, or delete files on a server, provided the appropriate audit policies and file or folder auditing entries are configured. This capability is essential for data security, regulatory compliance (such as HIPAA, GDPR, and SOX), and forensic investigations. When properly configured, file access auditing captures the username, timestamp, file path, and type of access attempted.
In any enterprise that uses file servers to store and share data, auditing is important to ensure data security. Proper monitoring of all file servers in your domain can help you to spot unwanted or potentially damaging events, including file accesses and read events on files containing sensitive data.
In this article, you will see how to track who accesses files on Windows File Server in your organization using Windows Event Logs. At the end of the article, you will also see how much simpler the process is when using Lepide File Server Auditor.
Key Event IDs Reference
Event ID | Description | Information Captured
4656 | A handle to an object was requested | User account, file path, requested access permissions, timestamp
4663 | An attempt was made to access an object | User account, file path, access rights used (such as ReadData), timestamp
## Prerequisites
Before beginning the audit configuration, ensure you have:
- Administrator permissions to configure Group Policy and auditing settings on the target file server.
- Group Policy Management Console (GPMC) installed if configuring auditing through domain Group Policy.
- Access to Windows Event Viewer on the target file server.
- Windows Server 2016, 2019, 2022, or 2025.
## How to Audit File Access on Windows File Server Using Event Logs
To track file-read activity on Windows File Server, you must first enable the Audit File System policy through Advanced Audit Policy Configuration.
- Open Group Policy Management by pressing Win + R , typing gpmc.msc , and pressing Enter.
- In the Group Policy Management console, create a new Group Policy Object (GPO) or select an existing GPO that applies to your file servers. If creating a new GPO, link it to the Organizational Unit (OU) containing the target file servers.
- Right-click the selected GPO and choose Edit to open the Group Policy Management Editor.
- Navigate to: Computer Configuration → Policies → Windows Settings → Security Settings → Advanced Audit Policy Configuration → Audit Policies → Object Access.
- Double-click Audit File System and select Configure the following audit events .
- Select Success to record successful file access operations. Optionally, select Failure to record unsuccessful access attempts. Click Apply and OK .
Computer Configuration → Policies → Windows Settings → Security Settings → Local Policies → Security Options.
Enable Audit: Force audit policy subcategory settings (Windows Vista or later) to override audit policy category settings.
- On the target file server, open Command Prompt as administrator and run the following command to refresh Group Policy: gpupdate /force
gpupdate /force
auditpol /get /subcategory:"File System"
Confirm that the output shows Success or Success and Failure , depending on your configuration.
Note: Enabling Audit File System does not automatically record file-read events for every file. You must also configure auditing entries on the specific files or folders, as explained in Step 2.
### Step 2 – Enable File Server Auditing to Track File Access
After enabling the Audit File System policy, configure auditing on the files or folders you want to monitor. This determines which user activities Windows records in the Security event log.
- Open File Explorer on the target file server and navigate to the file or folder you want to audit.
- Right-click the file or folder and select Properties .
- Go to the Security tab and click Advanced to open the Advanced Security Settings window.
- Select the Auditing tab and click Add to create a new auditing entry. If prompted, click Continue with administrator permissions.
- Click Select a principal and choose the user or security group whose file access you want to audit. To monitor all users, enter Everyone and click Check Names , but be aware that auditing all users can generate a large number of events.
- Under Type , select Success to track successful file reads. Select Failure if you also want to track denied access attempts.
- If auditing a folder, set Applies to to This folder, subfolders and files to include files within the folder. For a specific file, the auditing entry applies to that file.
- Under Basic permissions , click Show advanced permissions and select Read data for file-read auditing. If auditing a folder, the corresponding permission may appear as List folder / read data .
- Click OK to save the auditing entry.
- In the Advanced Security Settings window, verify that the new auditing entry appears with the correct principal, access type, permissions, and scope.
- Click Apply and OK to save the changes and close the Properties window.
Note: Auditing an entire folder with inherited entries can generate a large number of events, especially on busy file servers. Configure auditing only for the files, folders, and users relevant to your monitoring requirements.
### Step 3 – Search Relevant Event IDs in Windows Event Viewer
After configuring the audit policy and file-level auditing settings, you can use Windows Event Viewer to identify who accessed or read a file.
- On the target file server, press Win + R , type eventvwr.msc , and press Enter to open Event Viewer .
- Navigate to Windows Logs → Security .
- In the right-hand Actions pane, click Filter Current Log .
- In the Event IDs field, enter 4663 and click OK to display recorded file access events.
- Account Name: Identifies the user account associated with the file access.
- Object Name: Shows the full path of the accessed file.
- Accesses: Look for ReadData to identify file-read operations.
- Process Name: Identifies the application or process that accessed the file.
- Logged: Shows when the event was recorded.
- Confirm that Object Type is File and the Accesses field includes ReadData . This indicates that a file-read access right was used.
- If you need additional information about requested access, search for Event ID 4656 . This event records requests for object handles but does not confirm that the requested file operation was performed.
Note: Event ID 4663 with ReadData indicates a file-read operation, but it does not necessarily mean that a person opened and viewed the document. Background applications, antivirus software, and automated processes can also generate file-read events.
For example, the following screenshot shows Event ID 4663 recording a file-read operation. The Account Name field identifies the user ( jdoe ), while the Logged field shows when the event was recorded.
The Object Name field displays the file path ( C:\Shared\Finance\Q4_Report.xlsx ), and the Accesses field shows ReadData , indicating that the file-read access right was used.
## Limitations of Native Auditing
While Windows native auditing can track file-read activity, it has several limitations:
- High Log Volume: Busy file servers can generate large numbers of audit events, making manual review difficult.
- Event Correlation Challenges: Investigating related events, such as Event IDs 4656 and 4663, and distinguishing file reads from other access operations can require additional analysis.
- Limited Built-in Alerting: Windows supports event-triggered tasks and event forwarding, but configuring centralized monitoring and alerts for suspicious file access requires additional setup.
- Limited Reporting: Generating consolidated file access reports across multiple servers typically requires custom scripts or additional tools.
- Log Retention and Storage: Security event logs have size and retention limits, so organizations must configure appropriate log retention and collection to avoid losing audit records.
## How Lepide File Server Auditor Helps
Lepide File Server Auditor simplifies tracking who read files on Windows File Servers by providing centralized audit reports without requiring administrators to manually search through Windows Security event logs.
With Lepide, you can:
- Track Successful File Reads: Use the dedicated Read Successful report to identify which user accounts accessed specific files, when the activity occurred, and the affected file paths.
- Monitor Failed Read Attempts: Identify users who attempted to access files without the required permissions using dedicated failed-read reports.
- Search and Filter File Access Events: Filter audit reports by user, file, or other available criteria to investigate specific file-read activities.
- Monitor Other File Activities: Track file modifications, deletions, copies, moves, and permission changes from a centralized auditing platform.
- Identify Suspicious Activity: Use alerts and behavioral analytics to help identify unusual file access patterns and potential security risks.
The following screenshot shows Lepide File Server Auditor’s Read Successful report, which provides details of successful file-read operations.
## Frequently Asked Questions
Event ID 4663 records audited file access operations. To identify file reads, check the Accesses field for ReadData . The Account Name field identifies the user account associated with the activity, while Object Name shows the file path. Event ID 4656 provides additional information about requested access.
Group Policy changes generally take effect after the target file server receives and processes the updated policy. You can run gpupdate /force to trigger a policy refresh and verify the effective configuration using auditpol /get /subcategory:"File System" . Domain replication delays may affect when updated GPO settings become available.
Common causes include the Audit File System policy not being enabled, missing file or folder auditing entries (SACLs), or Security log retention settings. Verify the effective policy using auditpol /get /subcategory:"File System" and ensure the relevant files or folders have auditing entries configured for the required access operations.
Yes. You can use Group Policy to enable Audit File System across multiple file servers by targeting the appropriate Organizational Units (OUs). However, you must also configure auditing entries on the relevant files or folders on each server. For centralized monitoring, Windows Event Forwarding or an auditing solution can collect events from multiple servers.
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
Microsoft 365
### How to Monitor Mailbox, Teams, and OneDrive Activity
### How to Track Permission and Configuration Changes in Microsoft 365
### How to Audit User Activities Across Microsoft 365

---

PAGE: How to Use Remove-Item PowerShell cmdlet to Delete Files
FILE: how-to-using-powershell-to-delete-files.html

# How to Use Remove-Item PowerShell cmdlet to Delete Files
## On this page
- How to Use PowerShell to Delete Files?
- How Lepide File Server Auditor helps in Tracking File and Folder Deletion
Management of files and directories is an everyday task in computing, particularly in the Windows PowerShell environment. However, the deletion of files and cleaning up of folders can be a time-consuming task, especially when you need to perform the same task regularly on multiple computers. However, by using PowerShell, you can create scripts that will delete a file quickly and efficiently by using the Remove-Item cmdlet.
PowerShell allows you to delete a single file, an entire directory or a group of files based on specific criteria. Using PowerShell, it’s possible to only delete a file if it exists, files that are older than x number of days, or delete files based on a wildcard pattern using just a few PowerShell commands.
In this article we will look at how to use PowerShell to delete files and then look at how Lepide File Server Auditor helps with tracking files and folders which have been deleted.
## How to Use PowerShell to Delete Files?
The Remove-Item cmdlet in PowerShell is used for deleting files and directories, as well as other types of items in PowerShell such as local file systems as well as other PowerShell providers like the Registry, Certificate Store, and Environment variables. Remove-Item can also accept input from other cmdlets through the pipeline, enabling more dynamic operations and automation of file management tasks.
It is important to note that by default, items deleted with Remove-Item are permanently removed from the system and are not sent to the Recycle Bin. It is, therefore, important to be certain about actions when using this cmdlet.
Below are some examples of where you might want to use the Remove-Item command to delete files:
- Removing Old Backups : Deleting old backup files helps to save space.
- Deleting Temporary Files : Regularly removing temporary files helps to maintain system performance.
- Batch Deletion : Removing multiple files with a specific extension is time saving and efficient.
- Removing Empty Directories : Removing empty folders in a directory structure helps to keep things organized.
- Registry Key Cleanup : Deleting specific registry keys that are no longer needed
### The basic syntax for the Remove-Item cmdlet is as follows:
Remove-Item [-Path] <string[]> [-Force] [-Recurse] [-LiteralPath <string[]>] [-Confirm] [-WhatIf] [-ErrorAction ] [-WarningAction ] [-InformationAction ] [-InformationVariable ] []
Below are some examples of how to use the Remove-Item cmdlet
To delete a single file : To delete a file called accounts.txt the command would be:
Remove-Item -Path "C:\Training\accounts.txt"
To delete a specific folder : To delete a folder named “OldExamples” located in “C:\training, the command would be.
Remove-Item -Path "C:\Training\OldExamples"
To delete a folder and all its contents : To delete a folder and all its contents, you will need to use the “-Recurse” parameter to make sure that the folder, together with all its files and subfolders, is deleted. If this parameter is not included, the cmdlet will not delete the folder if it contains files or other folders. You can use the cmdlet as follows:
Remove-Item -Path "C:\Trainng\OldExamples" -Recurse
To delete multiple files within a directory : If you want to delete all files of a specific type within a directory, you can use the asterisk (*) wildcard with the file extension. For example, to delete all “.txt” files in a specific folder, you can use the following: Remove-Item -Path "C:\Training\OldExamples\*.txt"
## How Lepide File Server Auditor helps in Tracking File and Folder Deletion
Lepide Auditor for File Server reports on changes happening to your key systems and data and it helps to reduce your threat surface area, detect threats and meet compliance demands. The Lepide’s File Server auditing tool includes many pre-defined reports to provide visibility enabling you to identify threats, reduce risk and mitigate damage. One of these reports is the Files and Folders Deleted Report and an example of this is shown below:
To run this report:
- Select Lepide Auditor, Reports
- From here, expand File Server
- Select Files and Folders Deleted
- Specify a date range if required or leave as the default of today
- Select Generate Report
The report is generated and can be filtered, sorted and exported to CSV and PDF formats.
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
PowerShell
### How to Check AD User Account Status using PowerShell
### How to List and Filter Users in Entra ID using PowerShell
### How to Get an Access Control List (ACL) for Folders and Subfolders

---

PAGE: How to Check Active Directory Audit Logs in Event Viewer
FILE: how-to-view-active-directory-audit-logs.html

# How to Check Active Directory Audit Logs in Event Viewer
## On this page
- Using the Native Method
- How Lepide can Help
It is crucial to keep track of changes to your Active Directory so that any potentially malicious activity can be quickly identified, and remedial action taken to ensure the security of your network.
The tracking of users’ logon events can help detect unusual logon patterns such as logons occurring at unusual times, logons to unauthorized hosts, and any other suspicious activities. It also helps administrators identify and respond to sudden spikes in failed logon attempts, as this could indicate the possibility of a brute force attack.
In this article, we will look at how to view Active Directory event logs using Event Viewer and then look at a more straightforward way to monitor logon events using the Lepide Auditor for Active Directory.
## Using the Native Method
The Event Viewer is the native solution for reviewing security logs. It is free and is included in the administrative tools package of every Microsoft Windows system. After you enable Active Directory auditing, Windows Server writes events to the Security log on the domain controller. The security event log registers the following information:
- Action taken
- The user who performed the action
- The success of the event and any errors that occurred
- The time the event occurred
Events can be exported from the Event Viewer, however as different types of events have different schema, this complicates parsing the events to an audit file. Also, Event Viewer requires admins to learn the specific event ID numbers they want to search for or filter by, which makes the monitoring of changes to AD objects even more complex.
Another limitation of the native auditing solutions is that they do not provide the complete visibility which is required. The data is hard to read due to the lack of formatting and the searching of the event log is slow. Even using the default log size, you will have to spend a lot of time waiting for the search to finish, which will delay any threat response.
### Enable Account Logon Events Auditing using the GPMC
Before you can use the Event Viewer, your domain’s audit policy needs to be enabled. The steps to do this are as follows:
- Open the Group Policy Management Console (GPMC) or run the command gpmc.msc:
- Navigate to Domain Controllers and right click on the required domain controller’s policy and choose Edit
- In the Group Policy Management Editor, on the left pane, navigate to Computer Configuration , Policies , Windows Settings , Security Settings , Local Policies , Audit Policy
- ­Audit account management: “Success”
- ­Audit directory service access: “Success”
- ­Audit logon events: “Success” and “Failure”
### An alternative way to do this is to set Advanced audit policies:
- In the Group Policy Management Editor, expand Computer Configuration
- Go to Policies, Windows Settings, Security Settings, Advanced Audit Policy Configuration, Audit Policies and set the following audit policies:
Account Management
- Audit Computer Account Management: “Success”
- Audit Distribution Group Management: “Success”
- Audit Security Group Management: “Success”
- Audit User Account Management: “Success”
DS Access
- Audit Directory Service Access: “Success”
Logon/Logoff
- Audit Logoff: “Success”
- Audit Logon: “Success”
### Find Account Logon Events Using the Event Viewer:
Once the above steps are complete, account logon events are recorded as event logs using various Event IDs. These events can be viewed in the Event Viewer by following the steps below:
- Click Start , Event Viewer
- On the left pane of the Event Viewer, navigate to Windows log , Security
- Here, you will find a list of all the security events that are logged
- On the right pane, under security, click on Filter current log
- In the pop-up window, enter the required Event ID and click OK
The example below shows the properties for Event ID 4768:
## How Lepide can Help
As you can see, getting an overview of logon events on your network is a tedious task using native auditing. An administrator would have to search for the Event ID and view each event’s properties individually, which is highly impractical.
A more straightforward solution to this native way to track logon events is to use the Lepide Auditor for Active Directory . The Lepide Solution includes many pre-defined reports to monitor Active Directory activity and one example of these is the Admin Group Changes Report which is shown below:
To run this Report:
- Select Lepide Auditor, Reports. From this screen, expand Active Directory and select Admin Group Changes
- Specify a date range
- Select Generate Report
- The report is generated and can be filtered, sorted and exported to CSV and PDF format
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
Exchange Server
### How to Track Who Accessed Mailboxes in Exchange Server 2016
### How to Monitor the Health of Exchange Server
### How to Track Permission Changes on Exchange Server Mailboxes

---

PAGE: How to View SQL Server Database File Locations
FILE: how-to-view-sql-server-database-file-locations.html

# How to View SQL Server Database File Locations
## On this page
- Native Methods to View SQL Server Database File Locations
- How Lepide can Help
Auditing SQL Server is a necessity for identifying potential security issues and ensuring that the integrity and confidentiality of critical data is maintained. In addition to this, auditing SQL Server is a compliance requirement for many regulations including PCI DSS and HIPAA.
Visibility over exactly where important SQL database files are stored is also essential for several reasons. These include the facilitating of backup and recovery processes, transferring files to another location, or to locate a folder if a server instance was installed in a non-standard location.
There are two file extensions used by SQL Server for storing data:
- ­ MDF files : These are data files that hold data and objects such as tables, indexes, stored procedures, and views.
- ­ LDF files : These are the transaction log files that record all transactions, and the database modifications made by each transaction.
The default SQL server data file location path depends on the version of the Microsoft SQL Server software and these are as follows:
SQL Server 2017 — C:\Program Files\Microsoft SQL Server\MSSQL14.MSSQLSERVER\MSSQL\DATA\
SQL Server 2019 — C:\Program Files\Microsoft SQL Server\MSSQL15.MSSQLSERVER\MSSQL\DATA\
SQL Server 2022 — C:\Program Files\Microsoft SQL Server\MSSQL16.MSSQLSERVER\MSSQL\DATA\
## Native Methods to View SQL Server Database File Locations
The two native methods are either by using the SQL Server Management Studio (SSMS) or alternatively by using a T-SQL query. One disadvantage of using the SSMS method is that it allows you to check only one database at a time; however, a disadvantage of writing and executing a T-SQL query is that it requires expertise and time.
Using the SQL Server Management Studio (SSMS) : This is done by right-clicking on the instance name and navigating to the Database Settings tab.
Using a T-SQL query :
- Start Microsoft SQL Server Management Studio (MSSMS)
- In the Server type list box, select Database Engine
- ­In the Server name box, type the name of the SQL cluster server
- In the Authentication list box, choose your SQL Server Authentication method and specify the user credentials. If you do not want to re-type the password every time you connect to the server, check Remember password .
- Click Connect
- Upon connection, click New Query and paste the following script into the query field: SELECT mdf.database_id, mdf.name, mdf.physical_name as data_file, ldf.physical_name as log_file, db_size = CAST((mdf.size * 8.0)/1024 AS DECIMAL(8,2)), log_size = CAST((ldf.size * 8.0 / 1024) AS DECIMAL(8,2)) FROM (SELECT * FROM sys.master_files WHERE type_desc = 'ROWS' ) mdf JOIN (SELECT * FROM sys.master_files WHERE type_desc = 'LOG' ) ldf ON mdf.database_id = ldf.database_id
SELECT mdf.database_id, mdf.name, mdf.physical_name as data_file, ldf.physical_name as log_file, db_size = CAST((mdf.size * 8.0)/1024 AS DECIMAL(8,2)), log_size = CAST((ldf.size * 8.0 / 1024) AS DECIMAL(8,2)) FROM (SELECT * FROM sys.master_files WHERE type_desc = 'ROWS' ) mdf JOIN (SELECT * FROM sys.master_files WHERE type_desc = 'LOG' ) ldf ON mdf.database_id = ldf.database_id
- Click Execute (or hit the F5 key).
- Review the list of SQL database locations in the query execution results:
## How Lepide can Help
With the Lepide Solution implemented into your organization, all aspects of SQL server can be audited with ease. All changes made to the configuration of SQL users, permissions, logins, triggers, databases, and other SQL elements are audited. The raw logs are aggregated into meaningful audit data, saved long-term in a SQL Server database, and displayed in pre-defined audit reports. You can customize these reports to create a long audit-trail to understand how a change was made and to track a specific critical change.
Here is an example of the All Database Object Changes Report from the Lepide SQL Server Auditor :
This report is run as follows:
- Select Lepide Auditor, Reports
- Select All Database Object Changes from SQL Server reports
- Specify a Date Range
- Select Generate Report
The report is generated and can be filtered, sorted and exported to CSV and PDF format.
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
SQL
### How to Get User Permissions in SQL Server
### How to Track Login Password Changes in SQL Server
### How to List User Roles in SQL Server

---

PAGE: What is Entra ID Sign-in Error Code 50126?
FILE: how-to-what-is-entra-id-sign-in-error-code-50126.html

# What is Entra ID Sign-in Error Code 50126?
## On this page
- What is Azure Sign in Error Code 50126?
- Why does Error Code 50126 Occur?
- How to Resolve Error Code 50126
- Common Reasons which Cause Error Code 50126
- How Lepide Auditor Helps
It is crucial for administrators to have complete visibility over all activities which occur in their Active Directory environment. This helps to identify any suspicious activity which may take place, allowing them to take remedial action to mitigate damage.
The Microsoft Entra ID (formerly Azure AD) sign-in logs enable you to find answers to questions around managing access to the applications in your organization, including:
- The sign-in pattern of a user?
- The number of users who have signed in over a week
- The status of these sign-ins?
Sign-in logs can also help you troubleshoot sign-in failures for users in your organization.
This guide explains native solutions that can help you resolve this error in a few simple steps, and then looks at how using the Lepide Data Security Platform can help with solving issues with Entra ID in a straightforward way.
## What is Azure Sign in Error Code 50126?
The Azure sign in error code 50126 is an authentication failure message which usually happens when users attempt to sign in to Entra ID or related Microsoft services. This error indicates that the credentials provided (username and password combination) were invalid or rejected during the authentication process leading to a failed login attempt.
## Why does Error Code 50126 Occur?
Several factors can trigger the azure sign in error code 50126, including:
- Incorrect username or password: This could be just a typo or outdated password.
- Account lockout or disablement: Multiple failed attempts may temporarily lock the account.
- Conditional access policies: Security policies requiring multi-factor authentication (MFA) or device compliance can block access.
- Expired credentials or password policies: This could be passwords that have expired or don’t meet security requirements.
- Misconfigured authentication settings: Problems with Azure AD app registration or token issuance.
- Network or connectivity issues: Intermittent network problems can prevent proper authentication.
## How to Resolve Error Code 50126
Here’s a step-by-step guide to help you identify and resolve the issue:
- Verify the user credentials to confirm that the username and password entered are correct
- Check the account status in Entra ID
- Review conditional access policies
- Navigate to Azure AD, Sign-ins
- ­Filter logs by user or error code 50126
- Test network and connectivity
Here are some best practices to minimize the occurrence of error code 50126:
- Implement self-service password reset (SSPR): Authorize users to reset passwords without admin intervention.
- Educate users on secure password practices by encouraging strong, unique passwords and regular updates.
- Use multi-factor authentication (MFA) to add an additional security layer and reduce credential-based attacks.
- Regularly review and update conditional access policies to ensure that policies are aligned with business needs and user capabilities.
- Monitor sign-in activity proactively by setting up alerts for unusual login patterns or repeated failures.
- Keep Entra ID app registrations up to date by periodically auditing app configurations and permissions.
## Common Reasons which Cause Error Code 50126
Here are some scenarios which may cause the error:
- New employee onboarding: A new user might not have completed MFA setup or license assignment.
- Password expiration: Users unaware of password policies may attempt to sign in with expired credentials.
- Third-party app integration: Misconfigured OAuth tokens or permissions in custom apps can trigger authentication failures.
- Account lockout due to brute force attempts: Security systems may lock accounts after multiple failed sign-ins.
## How Lepide Auditor Helps
A straightforward approach to resolving issues with Entra ID error codes is to use Lepide Auditor for Entra ID . Using the Lepide Solution, it is a straightforward process to run reports for Azure AD to identify issues that can be quickly and easily resolved.
The example below shows the All Modifications in Azure AD Report which is one of several Azure AD Reports included within the Lepide Solution:
To run the report:
- From Lepide Auditor reports
- Expand Azure AD
- Select All Azure AD Changes
- Select a time period if required
- Select Generate Report
## See how Lepide can help.
Lepide gives you visibility into who has access to your sensitive data, what they are doing with it, and alerts you to threats in real time.
## More how-to guides
Microsoft 365
### How to Monitor Mailbox, Teams, and OneDrive Activity
### How to Track Permission and Configuration Changes in Microsoft 365
### How to Audit User Activities Across Microsoft 365
