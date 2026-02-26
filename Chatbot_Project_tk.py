# Chatbot Project with tkinter

import json
import tkinter as tk
from tkinter import messagebox
# Load Database in Chatbot
def load_database(filename="Database.json") :
    try :
        with open(filename , "r") as d :
            return json.load(d)
    except FileNotFoundError :
        return {}
# Save in Database
def save_database(database , filename="Database.json") :
    with open(filename , "w") as d :
        json.dump(database, d , indent=4)
# Close Button Function
def close() :
    window.destroy()
# Login
def login() :
    login_window = tk.Tk()
    login_window.title("Login")
    login_window.geometry("300x200")
    login_window.resizable(0 , 0)
    login_window.iconbitmap("login.ico")
    # Create Frame
    login_frame = tk.Frame(login_window , padx = 20 , pady = 20)
    login_frame.pack(expand = True)
    # User Name Label
    name_lbl = tk.Label(login_frame , text = "User Name : ")
    name_lbl.grid(row = 0 , column = 0 , columnspan = 1 , pady = 10)
    # User Name Entry
    string_var = tk.StringVar()
    user_name = tk.Entry(login_frame , textvariable = string_var)
    user_name.grid(row = 0 , column = 1 , columnspan = 2 , pady = 10)
    # User Password Label
    pass_lbl = tk.Label(login_frame , text = "User Password : ")
    pass_lbl.grid(row = 1 , column = 0 , columnspan = 1 , pady = 10)
    # User Password Entry
    string_var = tk.StringVar()
    user_pass = tk.Entry(login_frame , textvariable = string_var , show = "\u25CF")
    user_pass.grid(row = 1 , column = 1 , columnspan = 2 , pady = 10)
    # Login Check
    def check() :
        # Information
        name = "admin"
        admin_name = "kia"
        password = "1234"
        global check_flag
        if user_name.get() == name or user_name.get() == admin_name and user_pass.get() == password :
            print(messagebox.showinfo(title = "Successful" , message = "your Login is successful"))
            check_flag = True
        else :
            print(messagebox.showwarning(title = "Not Successful" , message = "your Login is not successful"))
            check_flag = False
        login_window.destroy()
    # Button for Check User Name and Password
    login_check = tk.Button(login_frame , text = "Check" , width = 10 , command = check)
    login_check.grid(row = 2 , column = 1 , columnspan = 2 , pady = 10)
# Main Code
def main_code() :
    if insert.get() in dict(database) :
        result_label.config(text=f"{database[insert.get()]}")
        # save in txt file
        f_txt.write(f"{insert.get()} \n")
        f_txt.write(database[insert.get()])
        f_txt.write("\n-----\n")
    # Math Question
    elif check_math.get() == True :
        result_label.config(text=f"{eval(insert.get())}")
        # save in txt file
        f_txt.write(f"{insert.get()} \n")
        f_txt.write(str(eval(insert.get())))
        f_txt.write("\n-----\n")
    else :
        print(messagebox.showerror(title = "Error" , message = "Not find in my Database !"))
        f_txt.write("Not find in my Database !")
        if check_flag :
            # Save in Database
            save_window = tk.Tk()
            save_window.title("Save in Database")
            save_window.geometry("300x200")
            save_window.resizable(0 , 0)
            save_window.iconbitmap("database.ico")
            # Create Frame
            save_frame = tk.Frame(save_window , padx = 20 , pady = 20)
            save_frame.pack(expand = True)
            # Save Label
            save_label = tk.Label(save_frame , text = f"Enter value [{insert.get()}] : ")
            save_label.grid(row = 0 , column = 0 , columnspan = 1 , pady = 10)
            # Save Entry
            string_var = tk.StringVar()
            save_entry = tk.Entry(save_frame , textvariable = string_var)
            save_entry.grid(row = 0 , column = 1 , columnspan = 2 , pady = 10)
            def save() :
                database[insert.get()] = save_entry.get()
                print(messagebox.showinfo(title = "Save" , message = "I save in my Database !"))
                save_database(database)
                f_txt.write("I save in my Database !")
                save_window.destroy()
            # Save Button
            save_btn = tk.Button(save_frame , text = "Save" , width = 10 , command = save)
            save_btn.grid(row = 1 , column = 1 , columnspan = 1 , pady = 10) 
# Window
window = tk.Tk()
window.title("Chatbot")
window.geometry("300x300")
window.resizable(0 , 0)
window.iconbitmap("chatbot.ico")
try :
    # load database
    database = load_database()
    # save in txt file
    f_txt = open("save.txt" , "a")
except FileNotFoundError :
    database = {}
    with open("Database.json" , "w") as d :
        json.dump(database, d)
# Create Frame
frame = tk.Frame(window , padx = 20 , pady = 20)
frame.pack(expand = True)
# Start Label
lbl = tk.Label(frame , text = "Start Chatbot")
lbl.grid(row = 0 , column = 0 , columnspan = 4 , pady = 10)
f_txt.write("Start Chatbot :\n")
# User Entry
user_insert = tk.Label(frame , text = "User : ")
user_insert.grid(row = 1 , column = 0 , columnspan = 1 , pady = 10)
insert = tk.Entry(frame)
insert.grid(row = 1 , column = 1 , columnspan = 2 , pady = 10)
# Result Label
bot_result = tk.Label(frame , text = "Chatbot : ")
bot_result.grid(row = 2 , column = 0 , columnspan = 1 , pady = 10)
result_label = tk.Label(frame, text="", fg="blue")
result_label.grid(row = 2 , column = 1 , columnspan = 2 , pady = 10)
# Answer Button
tk.Button(frame , text="answer" , width = 15 , command=main_code).grid(row = 3 , column = 1 , columnspan = 2 , pady = 10)
# Math Checkbutton
check_math = tk.BooleanVar()
math_checkbutton = tk.Checkbutton(frame , text = "Math" , variable = check_math)
math_checkbutton.grid(row = 3 , column = 0 , columnspan = 1 , pady = 10)
# Close Button
close_btn = tk.Button(frame , text = "Close" , width = 15 , command = close)
close_btn.grid(row = 4 , column = 1 , columnspan = 2 , pady = 10)
# Login Button
login_btn = tk.Button(frame , text = "Login" , width = 10 , command = login)
login_btn.grid(row = 4 , column = 0 , columnspan = 1 , pady = 10)

window.mainloop()