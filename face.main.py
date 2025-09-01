from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from student import Student# make sure student.py exists and has Student class
import os
from time import strftime
from datetime import datetime
import tkinter
from train import Train
from face_recognition import Face_Recognition
from attendance import Attendance
from developer import Developer
from help import Help

class Face_Recognization_System:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")

        # First Image
        img = Image.open(r"C:\Users\babal\OneDrive\Pictures\Screenshots\Screenshot 2025-06-25 190201.png")
        img = img.resize((500, 130), Image.Resampling.LANCZOS)  
        self.photoimg = ImageTk.PhotoImage(img)
        f_lbl = Label(self.root, image=self.photoimg)
        f_lbl.place(x=0, y=0, width=500, height=130)

        # Second Image
        img1 = Image.open(r"C:\Users\babal\OneDrive\Pictures\Screenshots\Screenshot 2025-06-22 223646.png")
        img1 = img1.resize((500, 130), Image.Resampling.LANCZOS)  
        self.photoimg1 = ImageTk.PhotoImage(img1)
        f_lbl = Label(self.root, image=self.photoimg1)
        f_lbl.place(x=500, y=0, width=500, height=130)

        # Third Image
        img2 = Image.open(r"C:\Users\babal\OneDrive\Pictures\Screenshots\Screenshot 2025-06-25 185804.png")
        img2 = img2.resize((500, 130), Image.Resampling.LANCZOS)  
        self.photoimg2 = ImageTk.PhotoImage(img2)
        f_lbl = Label(self.root, image=self.photoimg2)
        f_lbl.place(x=1000, y=0, width=550, height=130)

        # Background Image
        img3 = Image.open(r"C:\Users\babal\OneDrive\Pictures\Screenshots\Screenshot 2025-06-27 200345.png")
        img3 = img3.resize((1530, 710), Image.Resampling.LANCZOS)  
        self.photoimg3 = ImageTk.PhotoImage(img3)
        bg_img = Label(self.root, image=self.photoimg3)
        bg_img.place(x=0, y=130, width=1530, height=710)

        title_lbl = Label(bg_img, text="FACE RECOGNITION ATTENDANCE SYSTEM SOFTWARE",
                          font=("times new roman", 35, "bold"), bg="white", fg="red")
        title_lbl.place(x=0, y=0, width=1530, height=45)


        def time():
            string=strftime('%H:%M:%S %p')
            lbl.config(text=string)
            lbl.after(1000,time)
        lbl=Label(title_lbl,font=('times new roman',14,'bold'),bg='white',fg='blue')
        lbl.place(x=0,y=0,width=110,height=50)
        time()
                           

        # ================= Buttons ==================

        # Student Button
        img4 = Image.open(r"C:\Users\babal\OneDrive\Pictures\Screenshots\Screenshot 2025-06-27 065626.png")
        img4 = img4.resize((220, 220), Image.Resampling.LANCZOS)  
        self.photoimg4 = ImageTk.PhotoImage(img4)

        Button(bg_img, image=self.photoimg4, command=self.student_details, cursor="hand2").place(x=200, y=100, width=220, height=220)
        Button(bg_img, text="Student Details", command=self.student_details, cursor="hand2",
               font=("times new roman", 15, "bold"), bg="dark blue", fg="white").place(x=200, y=300, width=220, height=40)

        # Face Detector
        img5 = Image.open(r"C:\Users\babal\OneDrive\Pictures\Screenshots\Screenshot 2025-06-27 070256.png")
        img5 = img5.resize((220, 220), Image.Resampling.LANCZOS)
        self.photoimg5 = ImageTk.PhotoImage(img5)

        Button(bg_img, image=self.photoimg5, cursor="hand2",command=self.face_data).place(x=500, y=100, width=220, height=220)
        Button(bg_img, text="Face Detector", cursor="hand2",command=self.face_data, font=("times new roman", 15, "bold"),
               bg="dark blue", fg="white").place(x=500, y=300, width=220, height=40)

        # Attendance
        img6 = Image.open(r"C:\Users\babal\OneDrive\Pictures\Screenshots\Screenshot 2025-06-27 072910.png")
        img6 = img6.resize((220, 220), Image.Resampling.LANCZOS)
        self.photoimg6 = ImageTk.PhotoImage(img6)

        Button(bg_img, image=self.photoimg6, cursor="hand2",command=self.attendance_data).place(x=800, y=100, width=220, height=220)
        Button(bg_img, text="Attendance Face", cursor="hand2",command=self.attendance_data, font=("times new roman", 15, "bold"),
               bg="dark blue", fg="white").place(x=800, y=300, width=220, height=40)

        # Help Desk
        img7 = Image.open(r"C:\Users\babal\OneDrive\Pictures\Screenshots\Screenshot 2025-06-27 073320.png")
        img7 = img7.resize((220, 220), Image.Resampling.LANCZOS)
        self.photoimg7 = ImageTk.PhotoImage(img7)

        Button(bg_img, image=self.photoimg7, cursor="hand2",command=self.help_data).place(x=1100, y=100, width=220, height=220)
        Button(bg_img, text="Help Desk", cursor="hand2",command=self.help_data, font=("times new roman", 15, "bold"),
               bg="dark blue", fg="white").place(x=1100, y=300, width=220, height=40)

        # Train Button
        img8 = Image.open(r"C:\Users\babal\OneDrive\Pictures\Screenshots\Screenshot 2025-06-27 073709.png")
        img8 = img8.resize((220, 220), Image.Resampling.LANCZOS)
        self.photoimg8 = ImageTk.PhotoImage(img8)

        Button(bg_img, image=self.photoimg8, cursor="hand2",command=self.train_data).place(x=200, y=380, width=220, height=220)
        Button(bg_img, text="Train Button", cursor="hand2",command=self.train_data, font=("times new roman", 15, "bold"),
               bg="dark blue", fg="white").place(x=200, y=580, width=220, height=40)

        # Photos Button
        img9 = Image.open(r"C:\Users\babal\OneDrive\Pictures\Screenshots\Screenshot 2025-06-27 074104.png")
        img9 = img9.resize((220, 220), Image.Resampling.LANCZOS)
        self.photoimg9 = ImageTk.PhotoImage(img9)

        Button(bg_img, image=self.photoimg9, cursor="hand2").place(x=500, y=380, width=220, height=220)
        Button(bg_img, text="Photos", cursor="hand2",command=self.open_img, font=("times new roman", 15, "bold"),
               bg="dark blue", fg="white").place(x=500, y=580, width=220, height=40)

        # Developer
        img10 = Image.open(r"C:\Users\babal\OneDrive\Pictures\Screenshots\Screenshot 2025-06-27 074228.png")
        img10 = img10.resize((220, 220), Image.Resampling.LANCZOS)
        self.photoimg10 = ImageTk.PhotoImage(img10)

        Button(bg_img, image=self.photoimg10, cursor="hand2",command=self.developer_data).place(x=800, y=380, width=220, height=220)
        Button(bg_img, text="Developer", cursor="hand2",command=self.developer_data ,font=("times new roman", 15, "bold"),
               bg="dark blue", fg="white").place(x=800, y=580, width=220, height=40)

        # Exit
        img11 = Image.open(r"C:\Users\babal\OneDrive\Pictures\Screenshots\Screenshot 2025-06-27 074405.png")
        img11 = img11.resize((220, 220), Image.Resampling.LANCZOS)
        self.photoimg11 = ImageTk.PhotoImage(img11)

        Button(bg_img, image=self.photoimg11, cursor="hand2",command=self.iExit).place(x=1100, y=380, width=220, height=220)
        Button(bg_img, text="Exit", cursor="hand2",command=self.iExit, font=("times new roman", 15, "bold"),
               bg="dark blue", fg="white").place(x=1100, y=580, width=220, height=40)
    def open_img(self):
        os.startfile("data")

    def iExit(self):
        self.iExit=tkinter.messagebox.askyesno("Face Recognition","Are you sure exit this project",parent=self.root)
        if self.iExit>0:
            self.root.destroy()
        else:
            return
        

        

    # ========= Function Called by Student Button =========
    def student_details(self):
        self.new_window = Toplevel(self.root)
        self.app = Student(self.new_window)

    def train_data(self):
        self.new_window = Toplevel(self.root)
        self.app = Train(self.new_window)

    def face_data(self):
        self.new_window = Toplevel(self.root)
        self.app = Face_Recognition(self.new_window)

    def attendance_data(self):
        self.new_window = Toplevel(self.root)
        self.app = Attendance(self.new_window)

    def developer_data(self):
        self.new_window = Toplevel(self.root)
        self.app =Developer(self.new_window)

    def help_data(self):
        self.new_window = Toplevel(self.root)
        self.app =Help(self.new_window)








# ======= Main Function =======
if __name__ == "__main__":
    root = Tk()
    obj = Face_Recognization_System(root)
    root.mainloop()
