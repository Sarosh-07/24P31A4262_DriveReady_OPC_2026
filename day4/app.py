import streamlit as st
from datetime import date

def score(t):
    days=(date.fromisoformat(t['due'])-date.today()).days
    urgency=10 if days<0 else 8 if days==0 else 5 if days<=2 else 2 if days<=7 else 0
    return urgency+{'Low':1,'Medium':3,'High':5}[t['importance']]

def breakdown(title):
    return [f"Clarify the goal: {title}","Gather required resources","Work on the first small step","Complete remaining steps","Review and verify","Mark it complete"]

st.set_page_config(page_title="LifePilot - Day 4",page_icon="📅")
st.title("📅 LifePilot — Day 4: Planning and task breakdown")
if 'tasks' not in st.session_state: st.session_state.tasks=[]
with st.form('task'):
    title=st.text_input('Task title'); due=st.date_input('Deadline',date.today()); importance=st.selectbox('Importance',['Low','Medium','High']); hours=st.number_input('Estimated hours',0.25,24.0,1.0,0.25); add=st.form_submit_button('Add task')
if add and title.strip(): st.session_state.tasks.append({'title':title.strip(),'due':due.isoformat(),'importance':importance,'hours':hours})
ranked=sorted(st.session_state.tasks,key=score,reverse=True)
if st.button('Build a simple daily plan'):
    st.subheader('Suggested focus')
    for i,t in enumerate(ranked[:3],1): st.write(f"{i}. {t['title']} — {t['hours']} hour(s)")
for i,t in enumerate(st.session_state.tasks):
    with st.expander(t['title']):
        st.caption(f"Deadline {t['due']} · Priority {t['importance']} · Estimate {t['hours']}h")
        if st.button('Break into steps',key=f'break{i}'):
            for step in breakdown(t['title']): st.write('• '+step)
