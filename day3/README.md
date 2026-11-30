# 🤖 LifePilot AI — Day 3: Task Prioritization and Decision Agent

## 1. Project Overview
Day 3 extends the Day 2 task-capture prototype with a rule-based decision agent. LifePilot evaluates each task using its deadline and importance, assigns a score, ranks tasks, and recommends which task to work on next.

The decision logic is transparent and deterministic. It does not require an API key or external language model.

## 2. Objectives
- Implement a basic decision-making mechanism.
- Calculate urgency from the task deadline.
- Convert importance into a numeric score.
- Rank tasks based on their combined score.
- Recommend the highest-scoring task.

## 3. Technologies Used
- Python
- Streamlit
- Python `datetime`

## 4. Key Concepts Implemented

### 4.1 Task Scoring
The `score(task)` function calculates the number of days between the deadline and the current date, then assigns urgency points.

### 4.2 Urgency Rules
The prototype assigns urgency points according to deadline proximity:
- Overdue: 10 points
- Due today: 8 points
- Due within two days: 5 points
- Due within seven days: 2 points
- Later: 0 points

### 4.3 Importance Score
Importance is converted into points:
- Low: 1
- Medium: 3
- High: 5

### 4.4 Combined Score
Urgency points and importance points are added together. A higher score indicates a task the agent considers more urgent or important.

### 4.5 Decision Function
The `next_action(tasks)` function sorts tasks by score and returns a recommendation for the highest-ranked task. If no tasks exist, it asks the user to add one.

### 4.6 Agent Interface
The interface displays each task and its score and includes a button that triggers the agent's next-task recommendation.

## 5. Day 3 Task
1. Run the Day 3 application.
2. Add tasks with varied due dates and importance.
3. Review each displayed score.
4. Use the decision button.
5. Check whether the recommended task matches the scoring rules.
6. Change a deadline or importance and observe the recommendation.

## 6. Run Instructions
```bash
pip install -r requirements.txt
streamlit run day3/app.py
```

## 7. Limitations
- The decision agent uses fixed rules rather than learning.
- Scores do not account for dependencies or a user's calendar.
- Task list data remains in session state for this prototype.

## 8. Final Outcome
Day 3 introduces explainable task ranking and a next-task recommendation, turning the basic task list into a small decision-support agent.

## 9. Conclusion
Day 3 implements the agent's first decision cycle: inspect task attributes, score tasks, rank them and recommend a next action. This prepares LifePilot for daily planning and task breakdown on Day 4.
