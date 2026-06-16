import pandas as pd
import random
import os

random.seed(42)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Priority signals — words that naturally indicate urgency
HIGH_CONTEXTS = [
    "affecting entire office",
    "production system down",
    "all users impacted",
    "critical system failure",
    "business operations halted",
    "urgent executive escalation",
    "entire team cannot work",
    "customer facing system down",
]

MEDIUM_CONTEXTS = [
    "affecting one department",
    "workaround in place",
    "intermittent issue",
    "some users impacted",
    "non critical but needs fixing",
    "reported by team lead",
    "happening since yesterday",
]

LOW_CONTEXTS = [
    "minor inconvenience",
    "when time permits",
    "low impact single user",
    "cosmetic issue only",
    "not urgent",
    "user preference change",
    "general question",
    "nice to have",
]

tickets = {
    "Network": [
        "VPN not connecting",
        "Unable to access shared network drive",
        "Internet connection dropping",
        "Cannot reach internal server",
        "Wi-Fi disconnecting",
        "Slow network speeds",
        "Remote desktop timing out",
        "DNS resolution failing",
        "Firewall blocking ports",
        "Network printer not visible",
        "VPN tunnel keeps dropping",
        "Cannot ping gateway",
        "Network switch port down",
        "Packet loss on connection",
        "Cannot access file server",
    ],
    "Hardware": [
        "Laptop screen flickering",
        "Keyboard keys not responding",
        "Monitor showing no signal",
        "Computer not turning on",
        "USB ports not recognising devices",
        "Laptop battery draining fast",
        "Hard drive making clicking noise",
        "Mouse cursor freezing",
        "Printer paper jam",
        "Docking station not detected",
        "Laptop overheating",
        "Second monitor not detected",
        "Headset microphone not working",
        "Touchpad not responding",
        "Hard drive showing SMART failure",
    ],
    "Software": [
        "Microsoft Teams crashing",
        "Excel file corrupted",
        "Outlook not syncing emails",
        "Application throwing error",
        "Software update failing",
        "Browser blocking internal tools",
        "PDF reader not opening files",
        "Antivirus flagging legitimate program",
        "System running slow after update",
        "Cannot install required software",
        "Zoom audio not working",
        "SharePoint not loading",
        "VS Code extensions not installing",
        "Database connection error",
        "Python module not found error",
    ],
    "Access": [
        "Account locked out",
        "New employee needs system access",
        "User cannot log in to portal",
        "Password reset not working",
        "MFA not sending code",
        "Access to shared mailbox needed",
        "Permission denied on folder",
        "SSO failing for application",
        "Admin rights needed for install",
        "User locked out after device change",
        "New contractor needs VPN credentials",
        "Role permissions need updating",
        "Google Workspace access needed",
        "User cannot access payroll system",
        "Two factor authentication app lost",
    ],
    "Security": [
        "Suspicious email with attachment received",
        "Possible phishing link clicked",
        "Unauthorised login attempt detected",
        "Ransomware popup on screen",
        "Data sent to wrong recipient",
        "Malware detected on endpoint",
        "Unknown USB drive found",
        "Unusual account activity detected",
        "Company data found on public website",
        "Laptop reported stolen",
        "Ransomware encrypting files",
        "Phishing email bypassed spam filter",
        "Suspicious process in task manager",
        "User clicked malicious link",
        "Trojan detected on workstation",
    ],
}

# Priority weights per category
WEIGHTS = {
    "Network":  {"High": 0.33, "Medium": 0.34, "Low": 0.33},
    "Hardware": {"High": 0.30, "Medium": 0.35, "Low": 0.35},
    "Software": {"High": 0.25, "Medium": 0.40, "Low": 0.35},
    "Access":   {"High": 0.33, "Medium": 0.34, "Low": 0.33},
    "Security": {"High": 0.60, "Medium": 0.25, "Low": 0.15},
}

CONTEXT_MAP = {
    "High":   HIGH_CONTEXTS,
    "Medium": MEDIUM_CONTEXTS,
    "Low":    LOW_CONTEXTS,
}

rows = []
for ticket_id in range(1, 3001):
    category = random.choice(list(tickets.keys()))
    base_text = random.choice(tickets[category])
    w = WEIGHTS[category]
    priority = random.choices(
        list(w.keys()),
        weights=list(w.values()),
        k=1
    )[0]

    # Add a context phrase that signals the priority level
    context = random.choice(CONTEXT_MAP[priority])
    text = f"{base_text} - {context}"

    rows.append({
        "ticket_id": ticket_id,
        "text":      text,
        "category":  category,
        "priority":  priority,
    })

df = pd.DataFrame(rows)
df.to_csv(os.path.join(BASE_DIR, "data", "incidents.csv"), index=False)

print(f"Dataset created: {len(df)} rows")
print("\nCategory breakdown:")
print(df["category"].value_counts())
print("\nPriority breakdown:")
print(df["priority"].value_counts())
print("\nSample rows:")
print(df[["text","priority"]].head(9).to_string())