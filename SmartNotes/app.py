import streamlit as st
import random
import datetime

# Page configuration
st.set_page_config(page_title="Smart Notes", page_icon="📝", layout="wide")

# Initialize session state
if "theme" not in st.session_state:
    st.session_state.theme = "auto"  # auto = follow device theme

# --- CSS THEMES ---
light_theme = """
<style>
:root {
    --bg-color: #f5f7fa;
    --card-bg: rgba(255, 255, 255, 0.9);
    --text-color: #333;
    --title-color: #2c3e50;
    --shadow: rgba(0,0,0,0.1);
}
body {
    background: linear-gradient(135deg, var(--bg-color) 0%, #c3cfe2 100%);
    font-family: 'Poppins', sans-serif;
}
</style>
"""

dark_theme = """
<style>
:root {
    --bg-color: #1c1c1c;
    --card-bg: #2a2a2a;
    --text-color: #e0e0e0;
    --title-color: #ffffff;
    --shadow: rgba(0,0,0,0.3);
}
body {
    background: linear-gradient(135deg, #1c1c1c 0%, #121212 100%);
    font-family: 'Poppins', sans-serif;
    color: var(--text-color);
}
</style>
"""

# Auto-detect phone/PC theme using prefers-color-scheme
auto_theme = """
<style>
@media (prefers-color-scheme: dark) {
    :root {
        --bg-color: #1c1c1c;
        --card-bg: #2a2a2a;
        --text-color: #e0e0e0;
        --title-color: #ffffff;
        --shadow: rgba(0,0,0,0.3);
    }
    body {
        background: linear-gradient(135deg, #1c1c1c 0%, #121212 100%);
    }
}
@media (prefers-color-scheme: light) {
    :root {
        --bg-color: #f5f7fa;
        --card-bg: rgba(255, 255, 255, 0.9);
        --text-color: #333;
        --title-color: #2c3e50;
        --shadow: rgba(0,0,0,0.1);
    }
    body {
        background: linear-gradient(135deg, var(--bg-color) 0%, #c3cfe2 100%);
    }
}
</style>
"""

# Apply theme
if st.session_state.theme == "light":
    st.markdown(light_theme, unsafe_allow_html=True)
elif st.session_state.theme == "dark":
    st.markdown(dark_theme, unsafe_allow_html=True)
else:
    st.markdown(auto_theme, unsafe_allow_html=True)

# Additional UI CSS (uses theme variables)
st.markdown("""
<style>
.header {
    text-align: center;
    padding: 20px;
    background: var(--card-bg);
    border-radius: 18px;
    box-shadow: 0 8px 32px var(--shadow);
    margin-bottom: 30px;
    color: var(--text-color);
}

.note-card {
    background: var(--card-bg);
    border-radius: 18px;
    padding: 20px;
    margin: 10px 0;
    box-shadow: 0 4px 20px var(--shadow);
    transition: transform 0.3s ease, box-shadow 0.3s ease;
    color: var(--text-color);
}
.note-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 8px 40px var(--shadow);
}

.note-title {
    font-weight: 600;
    color: var(--title-color);
}

.add-note-section, .view-notes-section, .sidebar {
    background: var(--card-bg);
    padding: 20px;
    border-radius: 18px;
    box-shadow: 0 4px 20px var(--shadow);
    color: var(--text-color);
}

.btn-edit {
    background-color: #3498db;
    color: white;
}
.btn-delete {
    background-color: #e74c3c;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# --- FUNCTIONS ---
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
    st.success("Note updated! 📝")

def delete_note(note_id):
    st.session_state.notes = [note for note in st.session_state.notes if note["id"] != note_id]
    st.warning("Note deleted! 🗑")

# Initialize notes list
if "notes" not in st.session_state:
    st.session_state.notes = []

# --- SIDEBAR ---
with st.sidebar:
    st.markdown('<div class="sidebar">', unsafe_allow_html=True)
    st.header("Theme Settings")
    theme_choice = st.radio(
        "Choose Theme:",
        ("Auto (Follow Device)", "Light", "Dark"),
        index=0 if st.session_state.theme=="auto" else 1 if st.session_state.theme=="light" else 2
    )

    if theme_choice == "Auto (Follow Device)":
        st.session_state.theme = "auto"
    elif theme_choice == "Light":
        st.session_state.theme = "light"
    else:
        st.session_state.theme = "dark"

    st.markdown("</div>", unsafe_allow_html=True)

# Fix: reload after theme change
st.rerun()

