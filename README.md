# Lead automation demo (Short #17)
Same task shown two ways in the video: a new lead is validated, classified
(HOT if budget >= 1000) and saved. `lead_automation.py` is the Python version,
run and verified 15 Dec 2026: Ahmed / $1500 -> Email valid True -> HOT lead,
saved to leads.csv. The n8n version in the video is the equivalent workflow
design (Webhook -> IF -> Edit Fields -> Google Sheets), shown as a diagram;
n8n itself was not executed in production.
Run: `python3 lead_automation.py`
