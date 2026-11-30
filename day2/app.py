import streamlit as st
from datetime import date
st.set_page_config(page_title="LifePilot - Day 2", page_icon="🧭")
st.title("🧭 LifePilot AI — Day 2")
st.write("Day 2: UI foundation and simple task capture")
if "tasks" not in st.session_state: st.session_state.tasks=[]
with st.form("add_task"):
    title=st.text_input("Task")
    due=st.date_input("Due date",date.today())
    importance=st.selectbox("Importance",["Low","Medium","High"])
    submitted=st.form_submit_button("Add task")
if submitted and title.strip(): st.session_state.tasks.append({"title":title.strip(),"due":due.isoformat(),"importance":importance}); st.success("Added")
for task in st.session_state.tasks: st.write(f"• {task['title']} — {task['due']} — {task['importance']}")
