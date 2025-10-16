from flask import Flask, render_template, request, redirect, url_for, session, flash
from openpyxl import Workbook, load_workbook
import os

app = Flask(__name__)
app.secret_key = 'your_secret_key'  # Replace with a secure key

EXCEL_FILE = "project_data.xlsx"
USERS_FILE = "users.xlsx"

@app.context_processor
def inject_role():
    return dict(user_role=session.get('role'))

def validate_user(username, password):
    if not os.path.exists(USERS_FILE):
        return None
    wb = load_workbook(USERS_FILE)
    ws = wb.active
    for row in ws.iter_rows(min_row=2, values_only=True):
        user, pwd, role = row
        if user == username and pwd == password:
            return role
    return None

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        role = validate_user(username, password)
        if role:
            session['username'] = username
            session['role'] = role
            if role == 'developer':
                return redirect(url_for('developer_form'))
            elif role == 'tester':
                return redirect(url_for('tester_form'))
            elif role== 'Client':
                return redirect(url_for('Client_form'))
        else:
            flash('Invalid username or password', 'danger')
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

@app.route('/', methods=['GET', 'POST'])
def developer_form():
    if 'role' not in session or session['role'] != 'developer':
        return redirect(url_for('login'))
    if request.method == 'POST':
        project_id = request.form.get('projectId')
        project_name = request.form.get('projectName')
        module_name = request.form.get('moduleName')
        developer_name = request.form.get('developerName')
        iteration = request.form.get('iteration')
        config_count = request.form.get('configCount')
        start_date = request.form.get('startDate')
        end_date = request.form.get('endDate')
        unit_test_status = request.form.get('UnitTestDoc')
        bug_count = request.form.get('bugCount')
        bugs_fixed = request.form.get('bugsFixed')
        bugs_rejected = request.form.get('bugsRejected')

        save_to_excel([
            project_id, project_name, module_name, developer_name,
            iteration, config_count, start_date, end_date,
            unit_test_status, bug_count, bugs_fixed, bugs_rejected
        ], sheet_name="Developer Data")

        return redirect(url_for('developer_form'))
    return render_template('developer_form.html')

@app.route('/tester', methods=['GET', 'POST'])
def tester_form():
    if 'role' not in session or session['role'] != 'tester':
        return redirect(url_for('login'))
    if request.method == 'POST':
        project_id = request.form.get('projectId')
        project_name = request.form.get('projectName')
        module_name = request.form.get('moduleName')
        tester_name = request.form.get('testerName')
        test_case_count = request.form.get('testCaseCount')
        bugs_found = request.form.get('bugsFound')
        bugs_accepted = request.form.get('bugsAccepted')
        bugs_rejected = request.form.get('bugsRejected')
        bugs_crp_dry_run = request.form.get('bugsCRPDryRun')
        bugs_pq_dry_run = request.form.get('bugsPQDryRun')

        save_to_excel([
            project_id, project_name, module_name, tester_name,
            test_case_count, bugs_found, bugs_accepted, bugs_rejected,
            bugs_crp_dry_run, bugs_pq_dry_run
        ], sheet_name="Tester Data")

        return redirect(url_for('tester_form'))
    return render_template('tester_form.html')

@app.route('/Client', methods=['GET', 'POST'])
def Client_form():
    if 'role' not in session or session['role'] != 'Client':
        return redirect(url_for('login'))
    if request.method == 'POST':
        Client_id = request.form.get('ClientId')
        Client_name = request.form.get('ClientName')
        module_name = request.form.get('moduleName')
        iteration = request.form.get('iteration')
        config_count = request.form.get('configCount')
        bug_count = request.form.get('bugCount')
        bugs_fixed = request.form.get('bugsFixed')
        bugs_rejected = request.form.get('bugsRejected')
        date = request.form.get('date')

        save_to_excel([
            Client_id, Client_name, module_name, iteration, config_count,
            bug_count, bugs_fixed, bugs_rejected, date
        ], sheet_name="Client Data")

        return redirect(url_for('Client_form'))
    return render_template('Client_form.html')

@app.route('/Client_tracker_with_document', methods=['GET', 'POST'])
def Client_tracker_with_document():
    if 'role' not in session or session['role'] != 'Client':
        return redirect(url_for('login'))
    if request.method == 'POST':
        Client_id = request.form.get('ClientId')
        Client_name = request.form.get('ClientName')
        module_name = request.form.get('moduleName')
        iteration = request.form.get('iteration')
        document_type = request.form.get('documentType')
        bug_count = request.form.get('bugCount')
        bugs_fixed = request.form.get('bugsFixed')
        bugs_rejected = request.form.get('bugsRejected')
        date = request.form.get('date')

        save_to_excel([
            Client_id, Client_name, module_name, iteration, document_type,
            bug_count, bugs_fixed, bugs_rejected, date
        ], sheet_name="Client Data With Document")

        return redirect(url_for('Client_tracker_with_document'))
    return render_template('Client_tracker_with_document.html')

def save_to_excel(data, sheet_name):
    """
    Save the form data to an Excel file.
    If the file or sheet doesn't exist, create it and add headers.
    """
    if not os.path.exists(EXCEL_FILE):
        # Create a new workbook
        workbook = Workbook()
        workbook.save(EXCEL_FILE)

    # Load the workbook
    workbook = load_workbook(EXCEL_FILE)

    # Check if the sheet exists, otherwise create it
    if sheet_name not in workbook.sheetnames:
        sheet = workbook.create_sheet(title=sheet_name)
        if sheet_name == "Developer Data":
            headers = [
                "Project ID", "Project Name", "Module Name", "Developer Name",
                "Iteration", "Config Count", "Start Date", "End Date",
                "Unit Test Status", "Bug Count", "Bugs Fixed", "Bugs Rejected"
            ]
        elif sheet_name == "Tester Data":
            headers = [
                "Project ID",
                "Project Name",
                "Module Name",
                "Tester Name",
                "No. Test Case",
                "No. of Bugs Found",
                "Bugs Accepted",
                "Bugs Rejected",
                "Bugs Found in CRP Dry Run",
                "Bugs Found in PQ Dry Run"
            ]
        elif sheet_name == "Client Data":
            headers = [
                "Client ID", "Client Name", "Module Name", "Iteration", "Config Count",
                "Bug Count", "Bugs Fixed", "Bugs Rejected", "Date"
            ]
        elif sheet_name == "Client Data With Document":
            headers = [
                "Client ID", "Client Name", "Module Name", "Iteration", "Type of Document",
                "Bug Count", "Bugs Fixed", "Bugs Rejected", "Date"
            ]
        sheet.append(headers)
    else:
        sheet = workbook[sheet_name]

    # Append the data to the sheet
    sheet.append(data)
    workbook.save(EXCEL_FILE)

if __name__ == '__main__':
    app.run(debug=True)