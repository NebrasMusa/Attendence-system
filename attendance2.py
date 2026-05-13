import tkinter as tk
from tkinter import *
import os
import cv2
import shutil
import csv
import numpy as np
import pandas as pd
import datetime
import time
import tkinter.font as font
import tkinter.ttk as ttk
import pyttsx3
from glob import glob
from PIL import Image, ImageTk


# Importing project-specific modules
import show_attendance2
import takeimage1
import trainimage2
import autoattendance2

# Function to speak text using the pyttsx3 text-to-speech engine
def speak_text(text):
    engine = pyttsx3.init()
    # Uncomment the line below to enable speech output
    # engine.say(text)
    engine.runAndWait()

# Define file paths and directories for training and student data
cascade_path = "haarcascade_frontalface_default.xml"
train_label_path = "./TrainingImageLabel/Trainner.yml"
train_image_folder = "./TrainingImage"  # Using a relative path

# Create the TrainingImage folder if it doesn't exist
if not os.path.exists(train_image_folder):
    os.makedirs(train_image_folder)

student_details_path = "./StudentDetails/studentdetails.csv"
attendance_folder = "Attendance"

# Create the main window for the application
window = tk.Tk()
window.title("Face Recognizer")
window.geometry("1280x720")
window.configure(background="#1c1c1c")

# Function to display an error message when enrollment or name is missing
def show_error():
    error_window = tk.Toplevel(window)
    error_window.geometry("400x110")
    error_window.iconbitmap("AMS.ico")
    error_window.title("Warning!!")
    error_window.configure(background="#1c1c1c")
    error_window.resizable(False, False)
    tk.Label(
        error_window,
        text="Enrollment & Name required!!!",
        fg="#00b300",
        bg="#1c1c1c",
        font=("Verdana", 16, "bold")
    ).pack()
    tk.Button(
        error_window,
        text="OK",
        command=error_window.destroy,
        fg="#00b300",
        bg="#333333",
        width=9,
        height=1,
        activebackground="red",
        font=("Verdana", 16, "bold")
    ).pack()

# Function to verify that the enrollment input consists only of digits
def validate_digit(input_str, action_type):
    # action_type "1" corresponds to an insert operation
    if action_type == "1":
        return input_str.isdigit()
    return True

# Main title label for the application
title_label = tk.Label(
    window,
    text="CLASS Attendance",
    bg="#1c1c1c",
    fg="#00b300",
    font=("Verdana", 25, "bold")
)
title_label.place(x=450, y=12)

# Welcome message label
welcome_label = tk.Label(
    window,
    text="Welcome to CLASS",
    bg="#1c1c1c",
    fg="#00b300",
    font=("Verdana", 29, "bold"),
    bd=10
)
welcome_label.pack()

# Function to open the student registration window for capturing images
def open_register_student_window():
    reg_window = tk.Toplevel(window)
    reg_window.title("Take Student Image")
    reg_window.geometry("780x480")
    reg_window.configure(background="#1c1c1c")
    reg_window.resizable(False, False)
    
    # Header label for the registration window
    tk.Label(
        reg_window,
        text="Enter the details",
        bg="#1c1c1c",
        fg="#00b300",
        font=("Verdana", 25, "bold")
    ).place(x=270, y=12)

    
    

    
    # Enrollment Number label and entry field
    tk.Label(
        reg_window,
        text="Enrollment No",
        width=15,
        height=2,
        bg="#1c1c1c",
        fg="#00b300",
        bd=5,
        relief=tk.RIDGE,
        font=("Verdana", 14)
    ).place(x=70, y=100)
    
    enrollment_entry = tk.Entry(
        reg_window,
        width=24,
        bd=5,
        validate="key",
        bg="#333333",
        fg="#00b300",
        relief=tk.RIDGE,
        font=("Verdana", 18, "bold")
    )
    enrollment_entry.place(x=270, y=115)
    enrollment_entry.configure(validatecommand=(enrollment_entry.register(validate_digit), '%P', '%d'))
    
    #id_entry.configure(validate='key')
    #id_entry["validatecommand"] = (id_entry.register(validate_digit), '%P', '%d')


    #txt1["validatecommand"] = (txt1.register(testVal), "%P", "%d")
    

    tk.Label(
        reg_window,
        text="ID No",
        width=15,
        height=2,
        bg="#1c1c1c",
        fg="#00b300",
        bd=5,
        relief=tk.RIDGE,
        font=("Verdana", 14)
    ).place(x=70, y=180)
    
    id_entry = tk.Entry(
        reg_window,
        width=24,
        bd=5,
        validate="key",
        bg="#333333",
        fg="#00b300",
        relief=tk.RIDGE,
        font=("Verdana", 18, "bold")
    )
    id_entry.place(x=270, y=190)
    # Name label and entry field
    tk.Label(
        reg_window,
        text="Name",
        width=15,
        height=2,
        bg="#1c1c1c",
        fg="#00b300",
        bd=5,
        relief=tk.RIDGE,
        font=("Verdana", 14)
    ).place(x=70, y=250)
    
    name_entry = tk.Entry(
        reg_window,
        width=24,
        bd=5,
        bg="#333333",
        fg="#00b300",
        relief=tk.RIDGE,
        font=("Verdana", 18, "bold")
    )
    name_entry.place(x=270, y=260)
    
    # Notification label
    tk.Label(
        reg_window,
        text="Notification",
        width=15,
        height=2,
        bg="#1c1c1c",
        fg="#00b300",
        bd=5,
        relief=tk.RIDGE,
        font=("Verdana", 14)
    ).place(x=70, y=320)
    
    
    notification_label = tk.Label(
        reg_window,
        text="",
        width=35,
        height=2,
        bd=5,
        bg="#333333",
        fg="#00b300",
        relief=tk.RIDGE,
        font=("Verdana", 14, "bold")
    )
    notification_label.place(x=270, y=320)

 
    # Function to capture the student's image
    def capture_image():
        enrollment = enrollment_entry.get()
        name = name_entry.get()
        takeimage1.TakeImage(
            enrollment,
            name,
            cascade_path,
            train_image_folder,
            notification_label,
            show_error,
            speak_text
        )
        enrollment_entry.delete(0, tk.END)
        name_entry.delete(0, tk.END)
    
    # Button to capture the image
    tk.Button(
        reg_window,
        text="Take Image",
        command=capture_image,
        bd=10,
        font=("Verdana", 18, "bold"),
        bg="#333333",
        fg="#00b300",
        height=1,
        width=12,
        relief=tk.RIDGE
    ).place(x=130, y=400)
    
    # Function to train the model with the captured images
    def train_images():
        trainimage2.TrainImage(
            cascade_path,
            train_image_folder,
            train_label_path,
            notification_label,
        )
    
    # Button to train images
    tk.Button(
        reg_window,
        text="Train Image",
        command=train_images,
        bd=10,
        font=("Verdana", 18, "bold"),
        bg="#333333",
        fg="#00b300",
        height=1,
        width=12,
        relief=tk.RIDGE
    ).place(x=380, y=400)

# Button to register a new student
tk.Button(
    window,
    text="Register a new student",
    command=open_register_student_window,
    bd=10,
    font=("Verdana", 16),
    bg="black",
    fg="#00b300",
    height=2,
    width=20
).place(x=100, y=220)

# Function to start the automatic attendance procedure
def auto_attendance():
    autoattendance2.subjectChoose(speak_text)

tk.Button(
    window,
    text="Take Attendance",
    command=auto_attendance,
    bd=10,
    font=("Verdana", 16),
    bg="black",
    fg="#00b300",
    height=2,
    width=20
).place(x=100, y=320)

# Function to view the attendance records
def view_attendance():
    show_attendance2.subjectchoose(speak_text)

tk.Button(
    window,
    text="View Attendance",
    command=view_attendance,
    bd=10,
    font=("Verdana", 16),
    bg="black",
    fg="#00b300",
    height=2,
    width=20
).place(x=100, y=420)

# Button to exit the application
tk.Button(
    window,
    text="EXIT",
    command=window.quit,
    bd=10,
    font=("Verdana", 16),
    bg="black",
    fg="#00b300",
    height=2,
    width=20
).place(x=100, y=520)

# Start the main event loop
window.mainloop()
