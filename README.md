[README.md](https://github.com/user-attachments/files/35599847/README.md)
# 🧭 LifePilot AI — Personal Task & Decision Agent

## Project Overview
LifePilot AI is a personal task and decision-support agent designed to help users organize everyday responsibilities, identify priorities, create a daily focus plan and break large tasks into manageable steps. It combines an interactive Streamlit interface with explainable priority scoring and SQLite persistence in the integrated version.

The project is developed as a Day 2–Day 6 progression. Each day's folder contains its own app prototype and detailed README describing objectives, concepts, task instructions, run steps, limitations and outcome.

## Objectives
- Create an interactive task-management interface.
- Capture task titles, deadlines, importance and estimated time.
- Rank tasks using urgency and importance.
- Recommend a next task and daily focus list.
- Break larger tasks into manageable steps.
- Save tasks with SQLite in the integrated app.

## Technologies
Python · Streamlit · SQLite · GitHub · Optional Gemini API

## Day-wise Tasks
### Day 2 — UI Foundation and Task Capture
Build a form and in-session task list to capture task title, deadline and importance.
Run: `streamlit run day2/app.py`
Details: [Day 2 README](day2/README.md)

### Day 3 — Decision Agent
Calculate task scores from deadline and importance and recommend the next task.
Run: `streamlit run day3/app.py`
Details: [Day 3 README](day3/README.md)

### Day 4 — Planning and Task Breakdown
Capture task duration, build a focus list and show task-step checklists.
Run: `streamlit run day4/app.py`
Details: [Day 4 README](day4/README.md)

### Day 5 — Database and Memory
Use SQLite and test task creation, retrieval, completion, reactivation and deletion.
Run: `streamlit run day5/app.py`
Details: [Day 5 README](day5/README.md)

### Day 6 — Integration and Deployment
Verify the integrated app and prepare it for GitHub and Streamlit Community Cloud.
Run: `streamlit run day6/app.py`
Details: [Day 6 README](day6/README.md)

## Repository Structure
```text
LifePilot_AI/
├── README.md
├── app.py
├── database.py
├── requirements.txt
├── agent/
├── day2/app.py + README.md
├── day3/app.py + README.md
├── day4/app.py + README.md
├── day5/app.py + README.md + database + agent
└── day6/app.py + README.md + database + agent
```

## Setup (integrated app)
```bash
python -m venv .venv
```
Windows PowerShell:
```powershell
.venv\Scripts\Activate.ps1
```
Install and run:
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Agent Workflow
1. Observe task details and status.
2. Prioritize tasks using a transparent scoring rule.
3. Recommend a focus task or plan.
4. Break tasks into actionable steps.
5. Remember task records using SQLite in the integrated version.

## Limitations and Future Scope
The current agent uses rule-based scoring and does not schedule around a calendar. SQLite deployment persistence depends on the hosting environment. Possible extensions include calendar integration, reminders, user accounts and adaptive scheduling.

## Disclaimer
Recommendations are organizational aids; review them and adjust to actual availability.
