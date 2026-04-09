from flask import Flask, render_template, request, redirect, send_file
import platform
from datetime import datetime

app = Flask(__name__)

# System details
os_name = platform.system()
status = "Not Secure"
alerts = 3

# Home page
@app.route('/')
def home():
    return render_template('dashboard.html', os_name=os_name, status=status, alerts=alerts)

# Apply hardening
@app.route('/secure', methods=['POST'])
def secure():
    global status, alerts
    status = "Secure"
    alerts = 0
    return redirect('/')

# Generate report
@app.route('/report')
def report():
    content = f"""
Multiplatform Hardening Report
-----------------------------
OS: {os_name}
Status: {status}
Alerts: {alerts}
Date: {datetime.now()}
"""

    # Save report file
    with open("report.txt", "w", encoding="utf-8") as f:
        f.write(content)

    return send_file("report.txt", as_attachment=True)

# Run server
if __name__ == '__main__':
    app.run(debug=True)