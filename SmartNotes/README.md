# 📝 Smart Notes

A beautiful, modern note-taking web app built with Python and Streamlit. Organize your thoughts with style and ease!

## ✨ Features

- **Add Notes**: Create new notes with title and content
- **View Notes**: Display notes as aesthetic cards
- **Edit Notes**: Modify existing notes with an intuitive form
- **Delete Notes**: Remove notes with confirmation
- **Search Notes**: Find notes by title or content
- **Responsive Design**: Clean, minimal UI with custom CSS
- **Local Storage**: Notes stored in session state
- **Notifications**: Toast messages for user actions

## 🎨 UI Highlights

- Soft gradient background
- Rounded note cards with shadows
- Smooth hover animations
- Poppins font for modern look
- Sidebar with About section
- Dark mode toggle (coming soon)

## 🚀 Getting Started

### Prerequisites

- Python 3.7+
- Streamlit

### Installation

1. Clone or download the project
2. Navigate to the project directory
3. Install dependencies:
   ```bash
   pip install streamlit
   ```

### Running the App

```bash
streamlit run app.py
```

The app will open in your default browser at `http://localhost:8502`

## 📁 Project Structure

```
SmartNotes/
├── app.py          # Main Streamlit application
└── README.md       # This file
```

## 🛠️ Technologies Used

- **Python**: Core programming language
- **Streamlit**: Web app framework
- **HTML/CSS**: Custom styling
- **Session State**: Local data storage

## 📝 Usage

1. **Add a Note**: Fill in the title and content in the "Add New Note" section and click "Add Note"
2. **View Notes**: All notes are displayed as cards in the "View / Edit / Delete Notes" section
3. **Edit a Note**: Click the "✏️ Edit" button on a note card to modify it
4. **Delete a Note**: Click the "🗑️ Delete" button to remove a note
5. **Search**: Use the search bar to filter notes by title or content

## 🎯 Data Structure

Notes are stored as objects with the following structure:

```python
{
    "id": <unique_id>,
    "title": "Note title",
    "content": "Note content",
    "timestamp": <creation/modification_time>
}
```

## 🤝 Contributing

Feel free to fork this project and submit pull requests with improvements!

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

Made with ❤️ using Streamlit
