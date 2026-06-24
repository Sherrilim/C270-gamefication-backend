questions = {
    "Devops": {
        1: [
            {
                "question": "Which of the following is NOT one of the main modules covered in the DevNet Associate curriculum?",
                "options": ["Network Fundamentals", "Software Development and Design", 
                "Infrastructure and Automation", "Advanced Quantum Computing"],
                "answer": "Advanced Quantum Computing",
            },
            {
                "question": "What are the primary prerequisite skillsets reviewed in Module 1 to determine if a student is ready for the DEVASC course?",
                "options": ["Basic Python programming and Linux skills", "HTML design and CSS styling", 
                "Mobile app development and Swift programming", "SQL database administration"],
                "answer": "Basic Python programming and Linux skills",
            },
             {
                "question": "In the DevNet developer program, what is a Sandbox",
                "options": ["A text editor used to write python code", "Production-like development and testing environments for a host of technologies", 
                "A specific discussion forum for troubleshooting code errors", 
                "A physical storage drive located at Cisco headquarters"],
                "answer": "Production-like development and testing environments for a host of technologies",
            },
             {
                "question": "Which DevNet resource provides self-paced tutorials covering topics from basic coding to using REST APIs?",
                "options": ["Ecosystem Exchange", "Developer Support Tickets", "Learning Labs", 
                "GitHub Core"],
                "answer": "Learning Labs",
            },
             {
                "question": "Where should a developer look to find a curated repository of sample source code and tools shared by other community members?",
                "options": ["Code Exchange", "Knowledge Base", 
                "Support Case", "WebEx Teams Space"],
                "answer": "Code Exchange",
            },
        ],

        2: [
            {
                "question": "How many distinct phases make up the traditional Software Development Life Cycle (SDLC) process according to the module?",
                "options": ["2", "4", "6", "10"],
                "answer": "6",
            },
            {
                "question": "What major document is created at the conclusion of the Requirements and Analysis phase in the classic waterfall method?",
                "options": ["Low-Level Design (LLD)", "Software Requirement Specification (SRS)", 
                "High-Level Design (HLD)", "Pull Request (PR)"],
                "answer": "Software Requirement Specification (SRS)",
            },
            {
                "question": "Which software development methodology focuses strictly on minimizing waste and maximizing value to the customer?",
                "options": ["Waterfall", "Extreme Programming (XP)", 
                "Lean", "Feature-Driven Development (FDD)"],
                "answer": "Lean",
            },
            {
                "question": "In Agile Scrum, what is a Sprint?",
                "options": ["A 15-minute daily standup meeting", "A prioritized list of all features remaining in the codebase", 
                "A specific period of time (usually 2-4 weeks) to accomplish a set of user stories", "The process of deploying functional code directly to production"],
                "answer": "A specific period of time (usually 2-4 weeks) to accomplish a set of user stories",
            },
            {
                "question": "Which software design pattern uses a subscription/notification setup that lets objects receive real-time data events when changes occur in an object they are watching?",
                "options": ["Model-View-Controller (MVC)", "Observer Pattern", "Class Inheritance", "Structural Polling"],
                "answer": "Observer Pattern",
            },
        ],

        3: [
            {
                "question": "What sets Git apart from several other older version control systems regarding how it handles data tracking?",
                "options": ["It only saves files locally and cannot connect to a server", "It locks files so only one developer can make edits at a time", 
                "It stores data as snapshots instead of differences (deltas)", "It does not maintain a history of file changes"],
                "answer": "It stores data as snapshots instead of differences (deltas)",
            },
            {
                "question": "Git is organized by (3s) —meaning three stages and three states. What are the three stages of Git?",
                "options": ["Local, Central, Distributed", "Repository, Working Directory, Staging Area", "Committed, Modified, Staged", 
                "Init, Clone, Push"],
                "answer": "Repository, Working Directory, Staging Area",
            },
            {
                "question": "Which Git command should you use to create an empty local Git repository or turn an existing project folder into a monitored Git repository?",
                "options": ["git clone", "git init", "git status", "git commit"],
                "answer": "git init",
            },
            {
                "question": "If you want to remove a file from your Git tracking staging area but keep the physical file entirely safe and untouched within your local working directory, which command is correct?",
                "options": ["git rm <file path>", "rm <file path>", "git rm --cached <file path>", "git commit -m (remove)"],
                "answer": "git rm --cached <file path>",
            },
            {
                "question": "When reading a unified .diff file during a code review, what does a line starting with a minus symbol (-) indicate?",
                "options": ["The line has been successfully added", "The line has been removed", "The line contains a merge conflict error", 
                "The file was completely deleted from the directory"],
                "answer": "The line has been removed",
            },
        ],
    },

    "Linux": {
        1: [
            {
                "question": "n the Linux directory structure, what does the single top-level directory denoted by a forward slash (/) represent?",
                "options": ["The user's home folder", "The root directory", "The temporary files folder", "The system administration binaries directory"],
                "answer": "The root directory",
            },
            {
                "question": "Which standard file descriptor channel is represented by the number 2 in a running Linux process?",
                "options": ["stdin (Standard Input)", "stdout (Standard Output)", "stderr (Standard Error)", "filename (Other Files)"],
                "answer": "stderr (Standard Error)",
            },{
                "question": "Which of the following is considered an open-source software (OSS) example where anyone can view, modify, and share its source code?",
                "options": ["Linux OS", "Microsoft Windows", "Apple iOS", "Adobe Photoshop"],
                "answer": "Linux OS",
            },
            {
                "question": "Which directory in the Linux File System Hierarchy is traditionally used to store configuration files specific to the local system?",
                "options": ["/var", "/bin", "/etc", "/usr"],
                "answer": "/etc",
            },
            {
                "question": "What is the default numeric value (file descriptor) used by the shell to read Standard Input (stdin) from the keyboard?",
                "options": ["0", "1", "2", "3"],
                "answer": "0",
            },
        ],

        2: [
            {
                "question": "Which Linux redirection operator is used to redirect standard output (stdout) to a file in a way that appends the data rather than overwriting it?",
                "options": [">", ">>", "<", "2>"],
                "answer": ">>",
            },
            {
                "question": "If a file's long listing permissions are displayed as octal value 755 (rwxr-xr-x), what specific rights do members of the group and others have?",
                "options": ["They can read, write, and execute the file.", "They can only write to the file.", "They can read and execute the file, but cannot write to it.",
                 "They have absolutely no rights to the file."],
                "answer": "They can read and execute the file, but cannot write to it.",
            },
            {
                "question": "When looking at a long listing (ls -l) output in Linux, what does it mean if the very first character of the permission string is a d?",
                "options": ["It is a regular text file.", "It is a block storage device file.", "t is a symbolic link.", "It is a directory."],
                "answer": "It is a directory.",
            },
            {
                "question": "Which Linux command line utility is explicitly used to create a new group with a specified Group ID (GID) on the system?",
                "options": ["groupadd", "useradd", "usermod", "chmod"],
                "answer": "groupadd",
            },
            {
                "question": "What is a primary limitation or challenge of executing tasks manually via the Command Line Interface (CLI) compared to using automated shell scripts?",
                "options": ["CLI tasks cannot accept any manual keyboard input.", "Performing repetitive tasks in the CLI is time-consuming and prone to human error.",
                 "The CLI cannot execute administrative or root-level commands.", "CLI outputs are encrypted by default."],
                "answer": "Performing repetitive tasks in the CLI is time-consuming and prone to human error.",
            },
        ],

        3: [
            {
                "question": "In a bash script designed to automate administrative tasks, which loop syntax can be combined with brace expansion (e.g., for I in user{1,2,3}) to dynamically iterate through a sequence of elements?",
                "options": ["while ... do ... done", "for ... do ... done", "case ... esac", "if ... then ... fi"],
                "answer": "for ... do ... done",
            },
            {
                "question": "Mass storage units such as SATA/SAS hard drives or SSDs provide low-level access via the operating system using what type of device file pattern?",
                "options": ["Character devices (e.g., /dev/tty)", "Named pipes (e.g., /dev/pipe)", "Block devices (e.g., /dev/sda)", "Local sockets (e.g., /dev/log)"],
                "answer": "Block devices (e.g., /dev/sda)",
            },
             {
                "question": "When viewing connected storage structures using the lsblk command, what type of component layer represents Logical Volume Management (LVM) allocations rather than traditional standard partitions?",
                "options": ["part", "disk", "rom", "lvm"],
                "answer": "lvm",
            },
             {
                "question": "What is the fundamental purpose of utilizing virtual memory or (swap space) within a Linux storage design?",
                "options": ["To bypass file-system permission structures entirely.", "To supplement physical memory (RAM) when the system runs low on execution space.",
                 "To speed up the transfer rates of optical CD-ROM drives.", "To serve as an encrypted backup for user home directories."],
                "answer": "To supplement physical memory (RAM) when the system runs low on execution space.",
            },
            {
                "question": "Which system configuration file must be modified to ensure that a newly created partition or storage block device automatically mounts to a specific mount point directory every time the system boots up?",
                "options": ["/etc/passwd", "/etc/fstab", "/etc/group", "/etc/bashrc"],
                "answer": "/etc/fstab",
            },
        ],
    },

    "ITBiz": {
        1: [
            {
                "question": "Which process is primarily responsible for ensuring that all current and planned IT services are delivered to agreed achievable targets?",
                "options": ["Supplier Management", "Capacity Management", "Service Level Management (SLM)", "Financial Management"],
                "answer": "Service Level Management (SLM)",
            },
            {
                "question": "What does an SLA structure look like if it covers an agreement for a single, specific customer group addressing all the IT services they use?",
                "options": ["Service-based SLA", "Customer-based SLA", "Corporate-based SLA", "Multi-level SLA"],
                "answer": "Customer-based SLA",
            },
            {
                "question": "In the ITIL 4 framework, what is defined as (the perceived benefits, usefulness, and importance of something)?",
                "options": ["Service Provision", "Value", "Service Offering", "Cost Centre"],
                "answer": "Value",
            },
            {
                "question": "In Service Financial Management, what is the core purpose of (Budgeting)?",
                "options": ["Tracking how money was actually spent historically", "Predicting and planning the future income and expenditure of IT services",
                 "Recovering costs directly from the users of the service", "Reviewing the legal terms of third-party suppliers"],
                "answer": "Predicting and planning the future income and expenditure of IT services",
            },
            {
                "question": "Which Capacity Management sub-process focuses on the performance and utilization of individual hardware infrastructure elements, such as hard drives or network bandwidth?",
                "options": ["Business Capacity Management", "Service Capacity Management", "Component Capacity Management", "Financial Capacity Management"],
                "answer": "Component Capacity Management",
            },
        ],
        2: [
            {
                "question": "An IT organizational unit wants to track its operations solely as a (Cost Centre) What is the primary objective of a Cost Centre?",
                "options": ["To maximize profits by selling services to external markets", "To establish complex charging schemes to generate excess revenue", 
                "To accumulate costs without directly recovering them to make a profit", "To act as an independent business entity running commercial software"],
                "answer": "To accumulate costs without directly recovering them to make a profit",
            },
            {
                "question": "If an IT manager applies a single flat fee to every department each month for using a shared data repository regardless of individual storage consumption, what type of charging plan is being used?",
                "options": ["Activity-Based Costing", "Blanket Charging", "Notional Charging", "Tiered Rate Charging"],
                "answer": "Blanket Charging",
            },
            {
                "question": "Which of the following represents an Operational Cost (OpEx) rather than a Capital Cost (CapEx)?",
                "options": ["Purchasing a new high-end database server hardware", "Paying the annual maintenance and support fee for a server in its 4th year",
                 "Setting up a brand-new storage area network (SAN) facility", "Buying permanent software licenses for a new department rollout"],
                "answer": "Paying the annual maintenance and support fee for a server in its 4th year",
            },
            {
                "question": "What sub-process of Capacity Management acts as the interface translating future corporate business drivers, strategy, and projected staff growth into explicit IT infrastructure demands?",
                "options": ["Service Capacity Management", "Component Capacity Management", "Business Capacity Management", "Supplier Relationship Management"],
                "answer": "Business Capacity Management",
            },
            {
                "question": "What is a key benefit of introducing (Charging) or cost-recovery mechanics to internal business departments for an IT resource like shared storage?",
                "options": ["It completely eliminates the need to perform system backups.", "It encourages accountable usage and prevents resource abuse or data hoarding.", 
                "It shifts the legal responsibility of data breaches onto the third-party provider.", "It automatically expands physical hardware limits without extra costs."],
                "answer": "It encourages accountable usage and prevents resource abuse or data hoarding.",
            },
        ],

        3: [
            {
                "question": "When compiling a formal Capacity Plan document, which component outlines the associated financial impacts and expenditures required to support both the current performance targets and future forecasts?",
                "options": ["Scope of the plan", "Options for service improvement", "Cost model", "Resource summary"],
                "answer": "Cost model",
            },
            {
                "question": "In Service Financial Management, what is the crucial operational distinction between (Accounting and Budgeting)?",
                "options": ["Budgeting records past historical spending, while Accounting focuses on the future.", "Accounting tracks and accounts for actual expenditures, whereas Budgeting forecasts planned financial targets.", 
                "Accounting handles external supplier negotiations, while Budgeting only manages internal staff payroll.", "Budgeting is an automated real-time process, whereas Accounting must be done manually at the terminal prompt."],
                "answer": "Accounting tracks and accounts for actual expenditures, whereas Budgeting forecasts planned financial targets.",
            },
            {
                "question": "If SkyLuxe Airlines sets up a RAID 1 configuration using half of its total drive bay capability for mirror redundancy to secure a Customer Data Repository Service, this design element directly acts as an input to which operational management discipline?",
                "options": ["Service Financial Accounting", "Service Level Agreement Structural Design", "Capacity & Availability Management",
                 "Supplier Performance Reviewing"],
                "answer": "Capacity & Availability Management",
            },
            {
                "question": "Under the ITIL 4 definition of Service Relationship Management, how are the joint activities between a service provider and a service consumer characterized?",
                "options": ["They are designed to ensure continuous value co-creation based on agreed and available service offerings.", "They exist solely to settle legal financial disputes via standard financial audits.",
                "They dictate that the consumer takes complete ownership of the provider's underlying hardware infrastructure.",
                "They are meant to phase out internal IT capabilities in favor of fully outsourced public web engines."],
                "": "They are designed to ensure continuous value co-creation based on agreed and available service offerings.",
            },
            {
                "question": "When a Service Level Management process carries out its core operational cycle, what activities must follow the initial signing of the SLA to keep it relevant?",
                "options": ["Ignoring historical call statistics to save processing overhead", "Continually monitoring, measuring, and reporting performance metrics against the agreed SLA targets",
                "Replacing all service-based SLA structures with blanket charging plans without notice", "Forcing the consumer organization to act permanently as a commercial Profit Centre"],
                "answer": "Continually monitoring, measuring, and reporting performance metrics against the agreed SLA targets",
            },
        ],
    },
}