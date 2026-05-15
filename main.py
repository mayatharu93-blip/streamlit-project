import streamlit as st
import requests

st.set_page_config(page_title="FastAPI Todo", page_icon="✅")
st.title("📝 Task Manager")

# Configuration
API_URL = "http://127.0.0.1:8000/todos"

# --- SIDEBAR: Add Task ---
st.sidebar.header("Add New Task")
task_id = st.sidebar.number_input("Task ID", min_value=1, step=1)
task_text = st.sidebar.text_input("Task Description")

if st.sidebar.button("Add Task"):
    if task_text:
        payload = {"id": task_id, "task": task_text}
        response = requests.post(API_URL, json=payload)
        if response.status_code == 200:
            st.sidebar.success("Task added!")
            st.rerun()

# --- MAIN PAGE: View & Delete ---
st.subheader("Current Todo List")
response = requests.get(API_URL)

if response.status_code == 200:
    todos = response.json()
    if not todos:
        st.info("No tasks yet. Add one in the sidebar!")
    
    for todo in todos:
        col1, col2 = st.columns([0.6, 0.4])
        with col1:
            st.write(f"**{todo['id']}.** {todo['task']}")
        with col2:
            if st.button("Edit", key=f"edit_{todo['id']}"):
                new_task = st.text_input("New Task Description", key=f"input_{todo['id']}")
                if st.button("Update", key=f"update_{todo['id']}"):
                    payload={"task": new_task}
                    requests.patch(f"{API_URL}/{todo['id']}", json=payload)
                    st.rerun()      
            if st.button("Delete", key=f"del_{todo['id']}"):
                requests.delete(f"{API_URL}/{todo['id']}")
                st.rerun()
            
else:
    st.error("Could not connect to Backend.")