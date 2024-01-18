# Attendance Management System

Enterprise attendance platform by **Prime Consult** for workforce time tracking, leave, shifts, and reporting.

## Features

- Authentication with JWT (register / login)
- Employee and organization user management
- Department masters
- Daily attendance check-in / check-out (office, remote, hybrid)
- Leave requests, approvals, and leave balances
- Shift catalog and employee shift assignments
- Company holiday calendar
- Attendance analytics reports and monthly timesheets
- In-app notifications
- Organization settings
- Docker Compose deployment for backend and frontend

## Stack

- **Backend:** Flask, Flask-RESTful, Flask-JWT-Extended, MongoEngine
- **Frontend:** Angular 12, Bootstrap / Paper Dashboard
- **Database:** MongoDB
- **Optional:** DeepFace for face-verified attendance workflows

## API Overview

| Method | Path | Description |
|--------|------|-------------|
| POST | `/api/v1/register` | Register org admin |
| POST | `/api/v1/login` | Login |
| GET/POST | `/api/v1/user` | List / create users |
| GET/POST/PUT/DELETE | `/api/v1/department` | Departments |
| GET/POST | `/api/v1/attendance` | Attendance log / punch |
| GET | `/api/v1/attendance/summary` | Monthly summary |
| GET/POST/PUT | `/api/v1/leave` | Leave requests |
| GET | `/api/v1/leave/balance` | Leave balance |
| GET/POST | `/api/v1/shift` | Shifts |
| GET/POST | `/api/v1/shift/assignment` | Shift assignments |
| GET/POST/DELETE | `/api/v1/holiday` | Holidays |
| GET/POST/PUT | `/api/v1/notification` | Notifications |
| GET | `/api/v1/report/attendance` | Attendance report |
| GET | `/api/v1/report/timesheet` | Monthly timesheet |

## Getting Started

### Backend

```bash
pip install -r requirements.txt
# Start MongoDB locally on port 27017
python app.py
```

### Frontend

```bash
cd frontend
npm install
npm start
```

### Docker

```bash
docker-compose up --build
```

## Project Structure

```
├── app.py                 # Flask API entrypoint
├── controller/            # REST resources
├── model/                 # MongoEngine models
├── configuration/         # DB setup
└── frontend/              # Angular admin console
```

## License

Proprietary — Prime Consult
