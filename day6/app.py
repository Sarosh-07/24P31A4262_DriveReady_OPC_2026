import streamlit as st
from database import init_db, add_task, get_tasks, update_task, delete_task
from agent.core import agent_response, priority_score, break_task
from datetime import date

st.set_page_config(page_title='LifePilot AI', page_icon='🧭', layout='wide')
init_db()

st.markdown('''<style>
[data-testid="stAppViewContainer"] {background:linear-gradient(135deg,#101827,#15263a); color:#eef4ff;}
[data-testid="stSidebar"] {background:#101827;}
div.stButton>button {border-radius:10px;}
</style>''', unsafe_allow_html=True)

st.title('🧭 LifePilot AI')
st.caption('A tool-using personal planning agent for everyday tasks.')

with st.sidebar:
    st.header('➕ Add a task')
    title = st.text_input('Task name')
    details = st.text_area('Details (optional)')
    deadline = st.date_input('Due date', value=date.today())
    importance = st.select_slider('Importance', options=['Low','Medium','High'], value='Medium')
    hours = st.number_input('Estimated time (hours)', min_value=0.25, max_value=24.0, value=1.0, step=0.25)
    if st.button('Add task', use_container_width=True):
        if title.strip():
            add_task(title.strip(), details.strip(), deadline.isoformat(), importance, hours)
            st.success('Task added!')
            st.rerun()
        else:
            st.warning('Enter a task name first.')

rows = get_tasks()
active = [r for r in rows if not r['completed']]
completed = [r for r in rows if r['completed']]

c1,c2,c3 = st.columns(3)
c1.metric('Active tasks', len(active))
c2.metric('Completed', len(completed))
c3.metric('Due today', sum(1 for r in active if r['due_date']==date.today().isoformat()))

st.subheader('🤖 Agent: What should I do next?')
if st.button('Ask LifePilot to plan my day', type='primary'):
    if active:
        ranked=sorted(active,key=priority_score, reverse=True)
        st.session_state['plan']=agent_response(ranked)
    else:
        st.session_state['plan']='You have no active tasks. Add a task to get started.'
if 'plan' in st.session_state:
    st.info(st.session_state['plan'])

st.subheader('📋 Your tasks')
if not rows:
    st.write('No tasks yet. Add one using the sidebar.')
for r in sorted(rows, key=lambda x:(x['completed'], priority_score(x))):
    with st.container(border=True):
        col1,col2,col3=st.columns([5,2,1])
        with col1:
            st.markdown(f"**{'✅' if r['completed'] else '📝'} {r['title']}**")
            if r['details']: st.caption(r['details'])
            st.caption(f"Due: {r['due_date']} · Importance: {r['importance']} · Estimate: {r['hours']}h")
        with col2:
            if not r['completed']:
                if st.button('Break into steps', key=f"break{r['id']}"):
                    st.session_state[f"steps{r['id']}"]=break_task(r['title'],r['details'])
            if r['completed']:
                if st.button('Mark active',key=f"undo{r['id']}"):
                    update_task(r['id'],False); st.rerun()
            else:
                if st.button('Complete',key=f"done{r['id']}"):
                    update_task(r['id'],True); st.rerun()
        with col3:
            if st.button('🗑️',key=f"del{r['id']}"):
                delete_task(r['id']); st.rerun()
        if f"steps{r['id']}" in st.session_state:
            st.write(st.session_state[f"steps{r['id']}"])

st.subheader('📈 Agent activity')
st.markdown('''- **Observe:** Reads your saved tasks and deadlines.\n- **Prioritize:** Scores tasks using deadline, importance and completion status.\n- **Act:** Creates a daily recommendation or breaks a task into steps.\n- **Remember:** Task data is stored in a local SQLite database.''')

st.divider()
st.caption('LifePilot AI · Day 2–6 learning project')
