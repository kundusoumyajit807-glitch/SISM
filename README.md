# SISM — Student Internship Management System

A runnable academic prototype with a Flask back-end, SQLite database and responsive HTML/CSS/JavaScript front-end.

## Implemented features
- Internship listing and search
- Student internship application submission
- Duplicate application prevention (same email + internship)
- Student application tracking with status
- Employer internship posting and deletion
- Employer review: Pending / Accepted / Rejected
- Admin dashboard statistics and demo-data reset

Registration and login are intentionally excluded as permitted by the assignment brief. This academic demo uses open role sections and seeded sample internships.

## Requirements
- Python 3.9+
- pip

## Run on Windows
1. Extract the ZIP.
2. Open Command Prompt in the `SISM` folder.
3. Create a virtual environment (recommended):
   `py -m venv venv`
4. Activate it:
   `venv\\Scripts\\activate`
5. Install dependencies:
   `pip install -r requirements.txt`
6. Start:
   `python app.py`
7. Open `http://127.0.0.1:5000` in your browser.

## Run on Linux / Ubuntu
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python3 app.py
```
Open `http://127.0.0.1:5000`.

The SQLite database `sism.db` is created automatically on first run and sample internships are inserted automatically.

## Demo flow
1. Open Internships and apply using a sample student name and email.
2. Scroll to Application records to see the submitted application.
3. In Employer Portal, publish a new internship.
4. Change the application's status to Accepted or Rejected and press Update.
5. Confirm that the status is reflected in Application records and dashboard counts.
6. Use Reset demo data to restore the three sample postings and clear applications.

## GitHub publishing
Create a public repository named `SISM`, upload all files and folders from this project, and copy the repository URL. Then replace the placeholder in `SISM.txt` with that URL. Do not upload the local `venv` folder.
