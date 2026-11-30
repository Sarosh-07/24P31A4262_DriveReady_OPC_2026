import streamlit as st
from datetime import date

def score(task):
    days=(date.fromisoformat(task["due"])-date.today()).days
    urgency=10 if days<0 else 8 if days==0 else 5 if days<=2 else 2 if days<=7 else 0
    importance={"Low":1,"Medium":3,"High":5}[task["importance"]]
    return urgency+importance

def next_action(tasks):
    if not tasks: return "Add a task first."
    ranked=sorted(tasks,key=score,reverse=True)
    return "Suggested next task: **"+ranked[0]["title"]+"** (based on urgency and importance)."

st.set_page_config(page_title="LifePilot - Day 3",page_icon="🤖")
st.title("🤖 LifePilot — Day 3: Decision Agent")
if "tasks" not in st.session_state: st.session_state.tasks=[]
with st.form("add"):
    title=st.text_input("Task")
    due=st.date_input("Deadline",date.today())
    importance=st.selectbox("Importance",["Low","Medium","High"])
    add=st.form_submit_button("Add")
if add and title.strip(): st.session_state.tasks.append({"title":title.strip(),"due":due.isoformat(),"importance":importance})
for t in st.session_state.tasks: st.write(f"{t['title']} | {t['due']} | {t['importance']} | score {score(t)}")
if st.button("Agent: decide next task"): st.info(next_action(st.session_state.tasks))
