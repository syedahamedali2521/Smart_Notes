import streamlit as st
import random
import datetime

# Page configuration
st.set_page_config(page_title="Smart Notes", page_icon="📝", layout="wide")

# Custom CSS
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600&display=swap');

body {
    font-family: 'Poppins', sans-serif;
    background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
    color: #333;
}

.header {
    text-align: center;
    padding: 20px;
    background: rgba(255, 255, 255, 0.8);
    border-radius: 18px;
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
    margin-bottom: 30px;
}

.note-card {
    background: white;
    border-radius: 18px;
    padding: 20px;
    margin: 10px 0;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
    transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.note-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 8px 40px rgba(0, 0, 0, 0.15);
}

.note-title {
    font-weight: 600;
    color: #2c3e50;
}

.note-content {
    color: #7f8c8d;
    margin-top: 10px;
}

.btn-edit, .btn-delete {
    border: none;
    border-radius: 8px;
    padding: 8px 16px;
    cursor: pointer;
    font-size: 14px;
    transition: background-color 0.3s ease;
}

.btn-edit {
    background-color: #3498db;
    color: white;
}

.btn-edit:hover {
    background-color: #2980b9;
}

.btn-delete {
    background-color: #e74c3c;
    color: white;
}

.btn-delete:hover {
    background-color: #c0392b;
}

.search-bar {
    margin-bottom: 20px;
}

.sidebar {
    background: rgba(255, 255, 255, 0.9);
    padding: 20px;
    border-radius: 18px;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
}

.add-note-section {
    background: rgba(255, 255, 255, 0.9);
    padding: 20px;
    border-radius: 18px;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
    margin-bottom: 30px;
}

.view-notes-section {
    background: rgba(255, 255, 255, 0.9);
    padding: 20px;
    border-radius: 18px;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
}
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'notes' not in st.session_state:
    st.session_state.notes = []

if 'edit_mode' not in st.session_state:
    st.session_state.edit_mode = False

if 'edit_id' not in st.session_state:
    st.session_state.edit_id = None

# Functions
def add_note(title, content):
    note_id = random.randint(1000, 9999)
    timestamp = datetime.datetime.now()
    st.session_state.notes.append({
        "id": note_id,
        "title": title,
        "content": content,
        "timestamp": timestamp
    })
    st.session_state.notes.sort(key=lambda x: x['timestamp'], reverse=True)
    st.success("Note added successfully! ✨")

def edit_note(note_id, new_title, new_content):
    for note in st.session_state.notes:
        if note['id'] == note_id:
            note['title'] = new_title
            note['content'] = new_content
            note['timestamp'] = datetime.datetime.now()
            break
    st.session_state.notes.sort(key=lambda x: x['timestamp'], reverse=True)
    st.success("Note updated successfully! 📝")

def delete_note(note_id):
    st.session_state.notes = [note for note in st.session_state.notes if note['id'] != note_id]
    st.warning("Note deleted! 🗑️")

# Header
st.markdown("""
<div class="header">
    <h1>📝 Smart Notes</h1>
    <p>Your personal note-taking companion ✨</p>
</div>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown('<div class="sidebar">', unsafe_allow_html=True)
    st.header("About")
    st.write("Welcome to Smart Notes! 📓")
    st.write("Organize your thoughts with style.")
    st.write("---")
    # Dark mode toggle (optional, basic implementation)
    dark_mode = st.checkbox("🌙 Dark Mode (Coming Soon)")
    if dark_mode:
        st.info("Dark mode feature is under development! 🚧")
    st.markdown('</div>', unsafe_allow_html=True)

# Main content
col1, col2 = st.columns([1, 2])

with col1:
    st.markdown('<div class="add-note-section">', unsafe_allow_html=True)
    st.subheader("➕ Add New Note")
    with st.form("add_note_form"):
        title = st.text_input("Title", placeholder="Enter note title...")
        content = st.text_area("Content", placeholder="Write your note here...")
        submitted = st.form_submit_button("Add Note")
        if submitted:
            if title and content:
                add_note(title, content)
            else:
                st.error("Please fill in both title and content.")
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="view-notes-section">', unsafe_allow_html=True)
    st.subheader("📋 View / Edit / Delete Notes")

    # Search bar
    search_query = st.text_input("🔍 Search Notes", placeholder="Search by title or content...", key="search")

    # Filter notes
    filtered_notes = [note for note in st.session_state.notes if search_query.lower() in note['title'].lower() or search_query.lower() in note['content'].lower()]

    if not filtered_notes:
        st.info("No notes found. Add some notes to get started! 📝")
    else:
        for note in filtered_notes:
            with st.container():
                st.markdown(f"""
                <div class="note-card">
                    <div class="note-title">{note['title']}</div>
                    <div class="note-content">{note['content']}</div>
                </div>
                """, unsafe_allow_html=True)
                col_edit, col_delete = st.columns(2)
                with col_edit:
                    if st.button("✏️ Edit", key=f"edit_{note['id']}"):
                        st.session_state.edit_mode = True
                        st.session_state.edit_id = note['id']
                        st.rerun()
                with col_delete:
                    if st.button("🗑️ Delete", key=f"delete_{note['id']}"):
                        delete_note(note['id'])
                        st.rerun()

    # Edit mode
    if st.session_state.edit_mode:
        st.subheader("✏️ Edit Note")
        note_to_edit = next((note for note in st.session_state.notes if note['id'] == st.session_state.edit_id), None)
        if note_to_edit:
            with st.form("edit_note_form"):
                new_title = st.text_input("Title", value=note_to_edit['title'])
                new_content = st.text_area("Content", value=note_to_edit['content'])
                col_save, col_cancel = st.columns(2)
                with col_save:
                    if st.form_submit_button("💾 Save Changes"):
                        edit_note(st.session_state.edit_id, new_title, new_content)
                        st.session_state.edit_mode = False
                        st.session_state.edit_id = None
                        st.rerun()
                with col_cancel:
                    if st.form_submit_button("❌ Cancel"):
                        st.session_state.edit_mode = False
                        st.session_state.edit_id = None
                        st.rerun()

    st.markdown('</div>', unsafe_allow_html=True)
