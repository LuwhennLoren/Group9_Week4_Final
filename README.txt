CAMPUS PARKING MANAGEMENT SYSTEM
Local Handoff - Week 4

WHAT THIS IS:
A web app for managing campus parking: it tracks parking slots, records vehicles entering and leaving, and lets the admin reserve slots for events. This copy runs fully on your own computer. The database (db.sqlite3) is already included, with the sample accounts below.

WHAT YOU NEED INSTALLED FIRST (one time only):
- Python 3.12 or newer  (https://www.python.org)
- Node.js 20 or newer   (https://nodejs.org)

HOW TO RUN IT (3 STEPS, using Command Prompt):

1. START THE BACKEND
   Open Command Prompt inside the project folder and type these one at a time:
      cd backend
      python -m venv venv
      venv\Scripts\activate
      pip install -r requirements.txt
      python manage.py runserver 127.0.0.1:8000
   Leave this window open. (If "python" does not work, use "py".)

2. START THE FRONTEND
   Open a SECOND Command Prompt inside the project folder and type:
      cd frontend
      npm install
      npm run dev
   Leave this window open too. Then open your browser and go to: http://localhost:5173

3. STOP THE SYSTEM
   Click each of the two Command Prompt windows and press Ctrl + C (type Y if it asks to terminate). Then close the windows. To start again later, open two Command Prompt windows and run only:
      Window 1:  cd backend
                 venv\Scripts\activate
                 python manage.py runserver 127.0.0.1:8000
      Window 2:  cd frontend
                 npm run dev
   (The installs in steps 1 and 2 are only needed the first time.)

LOGIN ACCOUNTS (sample data only, not real people):
Use these ready-made accounts to access the system. Registering a new account needs an email verification code, which does not arrive in an inbox in this copy.

-Admin / Guard
   Email:    ramon.delacruz.cpms@gmail.com
   Password: Ramon-Admin2026!

-Student Assistant
   Email:    maria.consolacion.cpms@gmail.com
   Password: Maria-Parking2026!
   Vehicle:  motorcycle, plate 123 ABC

-Faculty
   Email:    elena.villanueva.cpms@gmail.com
   Password: Elena-Faculty2026!
   Vehicle:  car, plate NBK 4521

NOTES
- Email: no email service is connected, so emails are printed in the backend Command Prompt window instead of being sent. They still appear in the Email History page.
- The admin account also acts as the security guard. Only the admin records vehicle entry and exit. Students and faculty see a live map and their own parking history.
- To record a vehicle: log in as admin, open the Parking Map, choose an available slot, search the plate number (for example NBK 4521), and confirm. To record the exit, choose the occupied slot and confirm the exit.
