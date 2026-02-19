import os
from datetime import datetime
from tkinter import *
from tkinter import simpledialog, messagebox


#=========================== Note's functions ===========================
file_path = None

def saveNote(file_path = None):
    note_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S") #this format is for saving the time in: year-month-day hour:minute:second format
    note_title = simpledialog.askstring(
        "MiNote",
        "Enter note title:",
        parent = window #this dialog belongs to the main window
                ) #asks the user for the title through a simple window
    if note_title is None: #the title should not be empty
        return 
    newContent = text.get("1.0", "end-1c") #getting the nw content

    if file_path is None:
        file_path = f"MiNote/{note_title}"
    with open(file_path, "a", encoding = "utf-8") as file: #utf-8 is for supporting any language
        file.write(f"[{note_title}] [{note_time}] \n")
        file.write(f"{newContent}\n\n") #saving the new content


def searchNote():
    searched_note = simpledialog.askstring(
        "MiNote",
        "Enter the title of the note",
        parent = window
    )
    if searched_note is None: #if the users canceled the searching command
        pass
    elif searched_note.strip() == "":
        messagebox.showerror(title = "MiNote", message = "Note's title can't be empty!")
    else:
        file_path = f"MiNote/{searched_note}"
        if os.path.exists(file_path):
            with open(file_path, "r") as file:
                foundedNote = file.read()
                noteFrame = Toplevel(window) #we make a frame/window that will display the note
                noteWindow = Text(noteFrame) #we make the space for if the user wants to edit the note while displaying it
                noteWindow.insert("1.0", foundedNote) #we pass the note for the window so it can be displayed
                ButtonFrame = Frame(noteFrame)
                ButtonFrame.pack(side = "top", fill = "x", padx = 10, pady =5) #we need to pack the buttons together as we keep them as our original UI
                noteWindow.pack(expand = True, fill = "both", padx = 40, pady = 40) #we confirm the window, otherwise, if we packed it in the moment it was created, it won't recieve anything
                
                
                def SaveWidget():
                    new_content = noteWindow.get("1.0", "end-1c") #the new content in case the user edited the original note
                    with open(file_path, "w", encoding="utf-8") as file:
                        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                        file.write(f"[{searched_note}] [{current_time}]\n")
                        file.write(f"{new_content}\n\n")
                    messagebox.showinfo(title = "MiNote", message = "Note saved!") #saving the new content
                childeButtonSave = Button(ButtonFrame, text = "Save", relief = "flat",command = SaveWidget) #the button what will carry the mission of sending the saving command
                childeButtonSave.pack(side = "left", anchor = "w")
                
                
                def DeleteWidget():
                    os.remove(f"MiNote/{searched_note}")
                    noteFrame.destroy()
                    messagebox.showinfo(title = "MiNote", message = "Note deleted!")
                chileButtonDelete = Button(ButtonFrame, text = "Delete", relief = "flat", command = DeleteWidget)
                chileButtonDelete.pack(side = "left", anchor = "w")
        else:
            messagebox.showerror(title = "MiNote", message = "Note was not found!") #in case the note was not found


def todoLists():
    task_number = 1
    task_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    counter_var = 1

    textArea = Toplevel(window)
    todo_frame = Frame(textArea)

    tasksButtonsFrame = Frame(textArea)
    tasksButtonsFrame.pack(side = "top", fill = "x", padx = 10, pady = 5 )
    
    todo_frame.pack(expand = True, fill = "both", padx = 10, pady = 5)
    
    todo_scrollbar = Scrollbar(todo_frame)
    todo_scrollbar.pack(side = "right", fill = "y")
    
    textWriting = Text(todo_frame, yscrollcommand = todo_scrollbar.set)
    textWriting.pack(expand = True, fill = "both")
    textWriting.insert("1.0", f"{counter_var}.")
    
    todo_scrollbar.config(command = textWriting.yview)


    def add_new_task(event): 
        nonlocal task_number #we defined this variable above, if we want to manipulate it we must redefine it as a nonlocal
        task_number += 1
        textWriting.insert("end", f"\n{task_number}. ")
        return "break"

    textWriting.bind("<Return>", add_new_task) #binding the tasks with eachothers
    def saveTodoList(file_path = None):
        listTitle = simpledialog.askstring(
            "MiNote",
            "Enter list title:",
            parent = textArea
        )

        if listTitle is None:
            return
        if file_path is None:
            file_path = f"MiNote/{listTitle}"

        listContent = textWriting.get("1.0", "end-1c")
        with open (file_path, "w", encoding="utf-8") as file: # saving the file of the todo list in a certain path
            file.write(f"Created at [{task_time}]\n\n") # saving the time that the list was added in
            file.write(f"{listContent}\n") # saving every task 
        messagebox.showinfo(title = "MiNote", message = "Note saved!")
    saveTodo = Button(tasksButtonsFrame, text = "Save", relief = "flat", command = saveTodoList)
    saveTodo.pack(side = "left", anchor = "w")
    

def main():
    if not os.path.exists("MiNote"):
        os.makedirs("MiNote")


#=========================== Note's UI ===========================
window = Tk()

window.title("MiNote")
top_frame = Frame(window) #creat an area to hold all the buttons
top_frame.pack(fill = "x", padx = 10, pady = 5) #fill is when you expand the window it will hold its location 

save_button = Button(top_frame, 
                text = "Save",
                relief = "flat",
                command = saveNote).pack(side = "left", anchor = "w") #when expanding the window an empty spaces will appear, anchor holds the button in the "w=west" when these spaces appear

search_button = Button(top_frame,
                       text = "Search",
                       relief = "flat",
                       command = searchNote).pack(side = "left", anchor = "w")

todo = Button(top_frame,
                   text = "Todo",
                   relief = "flat",
                   command = todoLists).pack(side = "left", anchor = "w")

text_frame = Frame(window)
text_frame.pack(expand = True, fill = "both", padx = 10, pady = 5)

text_scrollbar = Scrollbar(text_frame)
text_scrollbar.pack(side = "right", fill = "y")

text = Text(text_frame, yscrollcommand = text_scrollbar.set)
text.pack(expand = True, fill = "both")

text_scrollbar.config(command = text.yview)

window.mainloop()

if __name__=="__main__":
    main()