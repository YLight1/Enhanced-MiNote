# MiNote

MiNote is a simple yet functional Python application that allows users to write personal notes, edit them, and create structured “To-Do Lists” (Activities Lists) to help increase productivity and track goals. The application is designed to make note-taking quick and easy through a clear and minimal graphical interface built with Tkinter, which runs entirely in Python without any external libraries.  

This project was created as part of a learning project in Python, demonstrating how much can be done using only Python’s standard features. All data is stored persistently in plain text files inside the `MiNote/` folder, ensuring that users’ notes and to-do lists are saved and accessible across sessions.


## Features

MiNote allows users to:

- Add personal notes with timestamps
- Edit existing notes and save changes
- Search through stored notes or todo lists by title
- Delete unwanted notes
- Create to-do lists with numbered items
- Save to-do lists with creation timestamps
- Use a simple and intuitive GUI for all operations


## How It Works

When the program starts, the main window opens with buttons to:

- **Save Note**: Click to enter a new note. You will be asked for a note title, then you can type your content and save it.
- **Search Note**: Click to find a note by title. You can view, edit, or delete it.
- **To-Do List**: Click to open a to-do list window. Add tasks by typing and pressing Enter for a new line. Save the list when finished.

All actions are accompanied by dialogs and feedback messages, making the application easy to use even for beginners.

Notes are saved with a timestamp indicating when they were created or last modified. To-Do Lists are numbered automatically and saved with a timestamp for easy tracking.


## Installation & Running

No external libraries are required; Python 3 and Tkinter (built-in) are sufficient.

Clone the repository:

```bash
git clone https://github.com/Ahmad-Alsawalhi/Enhanced-MiNote.git
cd MiNote
python MiNote.py 