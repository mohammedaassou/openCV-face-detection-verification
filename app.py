import cv2
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk

from face_detection import test_face_recognition_async

# Webcam capture setup
cap = cv2.VideoCapture(0)


# GUI setup
root = tk.Tk()
root.title("Face Login System")
root.geometry("800x600")
root.configure(bg='#1e1e1e')

# Frame styling (center the frame)
frame = tk.Frame(root, bg="#2d2d2d", bd=10, relief="ridge")
frame.place(relx=0.5, rely=0.5, anchor="center", width=700, height=500)

label = tk.Label(frame, bg="#2d2d2d")
label.pack()

# Status label
status_label = tk.Label(root, text="", fg="white", bg="#1e1e1e", font=("Helvetica", 12))
status_label.place(relx=0.5, rely=0.9, anchor="center")

def start_webcam_feed(label):
    ret, frame = cap.read()
    if ret:
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        img = Image.fromarray(frame_rgb)
        img_tk = ImageTk.PhotoImage(image=img)
        label.imgtk = img_tk
        label.configure(image=img_tk)
    label.after(10, start_webcam_feed, label)

def UI_result():
    status_label.config(text="✅ Face recognized. Access granted!")
    messagebox.showinfo("Access Granted", "Welcome back! Face recognized.")

    # Hide the webcam feed and login button
    label.config(image="")  # Remove webcam image from the label
    frame.place_forget()  # Hide the webcam feed frame
    login_button.place_forget()  # Hide the login button

    cap.release()  # Release the webcam when face is recognized
    cv2.destroyAllWindows()  # Close any open OpenCV windows
def on_face_recognition_result(found):
    if found:
        UI_result()

        # contunue your logic here ...........
        #........................
        #........................
        #........................
        #........................
        #........................
        #........................
        #........................


    else:
        status_label.config(text="❌ Face not recognized.")
        messagebox.showwarning("Access Denied", "Face not recognized.")

# Capture image and start async recognition
def capture_and_login():
    status_label.config(text="Processing...")
    ret, frame = cap.read()
    if ret:
        filename = "face.png"
        cv2.imwrite(filename, frame)
        test_face_recognition_async(filename, on_face_recognition_result)
    else:
        status_label.config(text="❌ Error capturing image.")
        messagebox.showerror("Error", "Failed to capture image.")

# Button styling
login_button = tk.Button(root, text="Login", command=capture_and_login,
                         bg="#4CAF50", fg="white", font=("Helvetica", 14), padx=10, pady=5)
login_button.place(x=350, y=10)

if not cap.isOpened():
    print("Error: Could not open webcam.")
else:
    start_webcam_feed(label)

root.mainloop()

# Make sure to release the webcam after exiting the Tkinter window
cap.release()
cv2.destroyAllWindows()
