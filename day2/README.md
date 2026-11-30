# 🧭 LifePilot AI — Day 2: UI Foundation and Task Capture

## 1. Project Overview
LifePilot AI is a personal task and decision-support assistant intended to help users organize everyday responsibilities. Day 2 establishes the application's first working interface and task-capture workflow. The prototype lets a user enter a task, deadline, and importance and view tasks in the interface.

At this stage, task data is kept in Streamlit session state. The prototype is intended to demonstrate the user-interface foundation before adding decision logic and storage in later days.

## 2. Objectives
- Build the first interactive LifePilot AI interface.
- Capture task names and deadline dates.
- Allow the user to assign Low, Medium, or High importance.
- Display the tasks entered during the active session.
- Establish a foundation for later agent capabilities.

## 3. Technologies Used
- Python
- Streamlit
- Python `datetime`
- Streamlit Session State

## 4. Key Concepts Implemented

### 4.1 Streamlit Application
Configured the page title and icon, and created a simple interface using Streamlit components.

### 4.2 Session State
Initialized a `tasks` list in `st.session_state`. This allows the list to remain available while the current app session is active and the interface reruns.

### 4.3 Task Input Form
Created a form containing:
- Task title
- Due date
- Importance level

### 4.4 Task Creation
When the user submits a valid task title, the app stores the title, deadline and importance in the session task list and displays a success message.

### 4.5 Task Display
Iterates through the stored task list and displays the task details.

## 5. Day 2 Task
1. Launch the Day 2 application.
2. Add at least three tasks with different deadlines.
3. Assign different importance levels.
4. Confirm the tasks appear on the page.
5. Test submitting an empty title and observe that it is not added.

## 6. Run Instructions
From the project root folder:
```bash
pip install -r requirements.txt
streamlit run day2/app.py
```

## 7. Limitations
- Tasks are stored in session state, not a database.
- Tasks are not guaranteed to persist after the session ends.
- No AI decision-making is included yet.

## 8. Final Outcome
Day 2 delivers the initial LifePilot AI user interface and task-capture prototype. It provides the basic input and display workflow needed to develop an intelligent task agent in subsequent days.

## 9. Conclusion
Day 2 focuses on the application's foundation: interface design, task input, importance selection, deadline capture and displaying tasks. This initial prototype prepares the project for decision-making logic on Day 3.
