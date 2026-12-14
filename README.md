# HR / IT Helpdesk AI Agent

Voice + Text support for Leave, Payslip, Password Reset, VPN & IT tickets.

## Features
- HR: Leave Balance, Leave Apply, Payslip, Holiday List
- IT: Password Reset, VPN Fix, Laptop Issue Ticket Creation
- Knowledge Base: WiFi, Outlook, PF, Salary FAQs
- Voice Interface: Browser SpeechRecognition + SpeechSynthesis
- Tool Use: Ticket ID generation, User DB lookup

## How to Run
pip install -r requirements.txt
pytest tests/ -v
python app.py
Open http://127.0.0.1:5000

## Test Results
- test_leave: PASS - Returns 12 days balance
- test_password: PASS - Returns Ticket IT-2045
- test_vpn: PASS - Returns VPN fix steps
- test_holiday: PASS - Returns Christmas holiday

## Demo
Try: "leave balance", "password reset", "vpn not working", "holiday list"
Click Voice button and speak!

## Tech Stack
Python, Flask, HTML/JS Web Speech API
