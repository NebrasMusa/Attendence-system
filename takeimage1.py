import csv
import os, cv2
import numpy as np
import pandas as pd
import datetime
import time

# Function to capture user images
def TakeImage(enrollment, name, haarcascade_path, train_image_path,notification_label,show_error,speak_text):
    # Validate input
    if not enrollment or not name:
        t = "Please enter both Enrollment Number and Name!"
        speak_text(t)
    try:
        # Initialize camera and face detector
        cam = cv2.VideoCapture(0)
        detector = cv2.CascadeClassifier(haarcascade_path)
        Enrollment = enrollment
        Name = name
        sample_num = 0
        
        # Create directory for saving images
        directory = f"{enrollment}_{name}"
        path = os.path.join(train_image_path, directory)
        os.mkdir(path)

        while True:
            ret, frame = cam.read()
            gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = detector.detectMultiScale(gray_frame, scaleFactor=1.3, minNeighbors=5)

            for (x, y, w, h) in faces:
                # Save face images
                sample_num += 1
                cv2.imwrite(f"{path}\{name}_{enrollment}_{sample_num}.jpg", gray_frame[y:y+h, x:x+w])
                cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)
                cv2.imshow("Capturing Images", frame)

            # Stop capturing after 50 images or pressing 'q'
            if cv2.waitKey(1) & 0xFF == ord('q') or sample_num >= 50:
                break

        cam.release()
        cv2.destroyAllWindows()

        # Save user details to CSV
        
        row = [Enrollment, Name]
        with open("StudentDetails/studentdetails.csv", "a", newline="") as csvFile:
            writer = csv.writer(csvFile, delimiter=",")
            writer.writerow(row)
            csvFile.close()
            res = "successfully Enrollment No:{},Name:{}".format(enrollment, name)
            notification_label.configure(text=res)
    except FileExistsError as F:
        F = "Student Data already exists"
        notification_label.configure(text=F)

        
# Example usage
#TakeImage("12345", "John Doe", "haarcascade_frontalface_default.xml", "TrainingImage")
