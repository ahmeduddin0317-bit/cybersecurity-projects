login_attempts = [
    {"username": "Ahmed", "status": "success"},
    {"username": "Ali", "status": "failed"},
    {"username": "Ahmed", "status": "failed"},
    {"username": "Sara", "status": "success"},
    {"username": "Ali", "status": "failed"},
    {"username": "Ali", "status": "failed"},
]

failed = 0
successful = 0
user_failures = {}

for attempt in login_attempts:
    username = attempt["username"]

    if attempt["status"] == "failed":
        failed += 1
        user_failures[username] = user_failures.get(username, 0) + 1
    else:
        successful += 1

print("SECURITY REPORT")
print("----------------")
print("Failed Logins:", failed)
print("Successful Logins:", successful)

print("\nSUSPICIOUS ACTIVITY")

for username, count in user_failures.items():
    if count >= 3:
        print(username, "has", count, "failed login attempts!")
        report = f"""
SECURITY REPORT
---------------
Failed Logins: {failed}
Successful Logins: {successful}

SUSPICIOUS ACTIVITY
"""

for username, count in user_failures.items():
    if count >= 3:
        report += f"{username} has {count} failed login attempts!\n"

with open("security_report.txt", "w") as file:
    file.write(report)

print("\nReport saved successfully!")
