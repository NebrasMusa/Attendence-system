import csv
import os
import cv2
import numpy as np
import pandas as pd
import datetime
import time
from PIL import ImageTk, Image


# Train Image
def TrainImage(haarcascade_path, train_image_folder, train_image_label_path, notification_label):
    # Initialize face recognizer and detector
    recognizer = cv2.face.LBPHFaceRecognizer_create()
    detector = cv2.CascadeClassifier(haarcascade_path)
    
    # Get faces and IDs from the training images
    faces, Ids = getImagesAndLabels(train_image_folder)
    
    # Validate training data
    if not faces or len(faces) < 2:
        notification_label.configure(text="Training data insufficient. Add more samples.")
        return
    
    # Train the recognizer with the faces and IDs
    recognizer.train(faces, np.array(Ids))
    recognizer.save(train_image_label_path)
    
    # Display success message
    res = "Image trained successfully"
    notification_label.configure(text=res)


# Function to get faces and IDs from images
def getImagesAndLabels(path):
    # Collect all subdirectories and image paths
    directories = [os.path.join(path, d) for d in os.listdir(path) if os.path.isdir(os.path.join(path, d))]
    image_paths = [
        os.path.join(directory, file)
        for directory in (directories)
        for file in os.listdir(directory)
    ]

    faces = []
    Ids = []
    for img_path in image_paths:
        pil_image = Image.open(img_path).convert("L")
        image_np = np.array(pil_image, "uint8")
            
        # Extract ID from the filename
        parts =int(os.path.split(img_path)[-1].split("_")[1])
        Id = int(parts[1])
        faces.append(image_np)
        Ids.append(Id)
        res = f"Successfully processed file {img_path} with ID: {Id}"
        notification_label.configure(text=res)

    return faces, Ids







# Example Usage:
# Ensure the `notification_label` is passed from your Tkinter UI where it is defined.
# TrainImage("haarcascade_frontalface_default.xml", "TrainingImage", "TrainingImageLabel/Trainner.yml", notification_label)





'''
import csv
import os, cv2
import numpy as np
import pandas as pd
import datetime
import time
from PIL import ImageTk, Image


# Function to train images
def TrainImage(haarcascade_path, train_image_path, train_image_label_path, notification_label):
    try:
        # Initialize face recognizer and detector
        recognizer = cv2.face.LBPHFaceRecognizer_create()
        detector = cv2.CascadeClassifier(haarcascade_path)

        # Get faces and IDs from the training images
        faces, ids = getImagesAndLabels(train_image_path, notification_label)

        # Train the recognizer with the faces and IDs
        recognizer.train(faces, np.array(ids))
        recognizer.save(train_image_label_path)

        # Display success message
        res = "Training completed successfully!"
        notification_label.configure(text=res)

    except Exception as e:
        # Handle any errors during the training process
        res = f"Training failed: {e}"
        notification_label.configure(text=res)

# Function to get faces and IDs from images
def getImagesAndLabels(path, notification_label):
    try:
        # Get all image paths from the training directory
        directories = [os.path.join(path, d) for d in os.listdir(path) if os.path.isdir(os.path.join(path, d))]
        image_paths = [
            os.path.join(directory, file)
            for directory in directories
            for file in os.listdir(directory)
            if file.endswith(".jpg") or file.endswith(".png")  # Process only images
        ]

        faces = []
        ids = []

        # Process each image
        for image_path in image_paths:
            try:
                # Convert the image to grayscale
                pil_image = Image.open(image_path).convert("L")
                image_np = np.array(pil_image, "uint8")

                # Extract the ID from the image filename
                parts = os.path.split(image_path)[-1].split("_")
                if len(parts) > 1:
                    id = int(parts[1])  # Extract ID from file name
                    # Append the face and ID to the lists
                    faces.append(image_np)
                    ids.append(id)
                else:
                    res = f"Skipping file {image_path}: Invalid filename format"
                    notification_label.configure(text=res)

            except Exception as e:
                res = f"Error processing image {image_path}: {e}"
                notification_label.configure(text=res)

        return faces, ids

    except Exception as e:
        res = f"Error accessing training directory: {e}"
        notification_label.configure(text=res)
        return [], []

    return faces, ids

'''

'''
# Function to train images
def TrainImage(haarcascade_path, train_image_path, train_image_label_path,notification_label):
    # Initialize face recognizer and detector
    recognizer = cv2.face.LBPHFaceRecognizer_create()
    detector = cv2.CascadeClassifier(haarcascade_path)

    # Get faces and IDs from the training images
    faces, ids = getImagesAndLabels(train_image_path)

    # Train the recognizer with the faces and IDs
    recognizer.train(faces, np.array(ids))
    recognizer.save(train_image_label_path)
    res = "Image Trained successfully"  # +",".join(str(f) for f in Id)
    notification_label.configure(text=res)
    


# Function to get faces and IDs from images
def getImagesAndLabels(path):
    # Get all image paths from the training directory
    directories = [os.path.join(path, d) for d in os.listdir(path) if os.path.isdir(os.path.join(path, d))]
    image_paths = [
        os.path.join(directory, file)
        for directory in directories
        for file in os.listdir(directory)
        if file.endswith(".jpg") or file.endswith(".png")  # تأكد من معالجة الصور فقط
    ]

    faces = []
    ids = []

    # Process each image
    for image_path in image_paths:
        try:
            # Convert the image to grayscale
            pil_image = Image.open(image_path).convert("L")
            image_np = np.array(pil_image, "uint8")

            # Extract the ID from the image filename
            parts = os.path.split(image_path)[-1].split("_")
            if len(parts) > 1:  
                id = int(parts[1])
                # Append the face and ID to the lists
                faces.append(image_np)
                ids.append(id)
                res = "successfully Trained No:{},Name:{}".format(enrollment, name)
                notification_label.configure(text=res)
                
            else:
                res = (f"Skipping file {image_path}: Invalid filename format")
                notification_label.configure(text=res)
               
        except Exception as e:
            res = (f"Error processing image {image_path}: {e}")
            notification_label.configure(text=res)

    return faces, ids


# Example usage
#TrainImage("haarcascade_frontalface_default.xml", "TrainingImage", "TrainingImageLabel/Trainner.yml")
'''