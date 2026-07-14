# tkinter module and library-[ collection of module]
# import tkinter for creating GUI apps
import tkinter as tk
from tkinter import filedialog, messagebox

# Main window code
root= tk.Tk()
root.title("Simlpe Text Editor")
root.geometry("800x800")

# create text area
text= tk.Text(
    root,
    wrap=tk.WORD,
    font=("Bold",18)
)

text.pack(expand=True,fill=tk.BOTH)

#main logic start here 

# Funcyion 1 - to create a new file 


def new_file():
    text.delete(1.0, tk.END)


# Funcyion 2 - to open a new file 
def open_file():
    # open file dialogue
    file_path= filedialog.askopenfilename(
        defaultextension=".txt",
        filetypes=[("text files","*.txt")]
    )

    if file_path:
        #open selected file
        with open(file_path, "r") as file:
            text.delete(1.0, tk.END)
            text.insert(tk.END, file.read())

# Funcyion 3 - save the file 

def save_file():
    #open save file dialogue
    file_path= filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("text files","*.txt")]
    )

    if file_path:
        with open(file_path, "w") as file:
            file.write(text.get(1.0, tk.END))

    messagebox.showinfo("info","file saved successfully")

# create Menu bar 
menu= tk.Menu(root)
root.config(menu=menu)
file_menu= tk.Menu(menu)

# New ,Open file, Save , Exit

# add file menu to menu bar
menu.add_cascade(label="File", menu=file_menu)

file_menu.add_command(label="New", command=new_file)
file_menu.add_command(label="Open", command=open_file)
file_menu.add_command(label="Save", command=save_file)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=root.quit)

# start & keep window open
root.mainloop()