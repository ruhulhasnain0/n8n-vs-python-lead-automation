"""Same task as the n8n workflow: receive a lead, validate it, classify, save."""
import csv, os, re

lead = {"name": "Ahmed", "email": "ahmed@example.com", "budget": 1500}
valid = bool(re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", lead["email"]))
lead["status"] = "HOT" if valid and lead["budget"] >= 1000 else "WARM"
out = os.path.join(os.path.dirname(__file__), "leads.csv")
with open(out, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["name", "email", "budget", "status"])
    w.writeheader(); w.writerow(lead)
print(f"Lead: {lead['name']} <{lead['email']}> budget=${lead['budget']}")
print(f"Email valid: {valid}")
print(f"Status: {lead['status']} lead")
print("Saved: leads.csv")
