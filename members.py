import tkinter as tk
from tkinter import filedialog
from db import get_connection
from datetime import date, timedelta
from logger import log_info, log_error

def member_screen():
    win = tk.Toplevel()
    win.title("Members")

    name = tk.Entry(win)
    age = tk.Entry(win)
    mobile = tk.Entry(win)
    plan = tk.Entry(win)
    photo_path = tk.StringVar()

    def upload_photo():
        photo_path.set(filedialog.askopenfilename())
        log_info(f"PHOTO SELECTED PATH={photo_path.get()}")

    def save():
        query = """
        INSERT INTO members
        (name,age,mobile,plan,join_date,expiry_date,photo)
        VALUES (%s,%s,%s,%s,%s,%s,%s)
        """
        try:
            with open(photo_path.get(),'rb') as f:
                photo = f.read()

            conn = get_connection()
            cur = conn.cursor()
            cur.execute(query, (
                name.get(),
                age.get(),
                mobile.get(),
                plan.get(),
                date.today(),
                date.today()+timedelta(days=30),
                photo
            ))
            conn.commit()
            conn.close()

            log_info(
                f"MEMBER ADDED NAME={name.get()} MOBILE={mobile.get()}",
                query
            )
        except Exception as e:
            log_error(f"MEMBER INSERT FAILED {e}", query)

    tk.Label(win,text="Name").pack()
    name.pack()
    tk.Label(win,text="Age").pack()
    age.pack()
    tk.Label(win,text="Mobile").pack()
    mobile.pack()
    tk.Label(win,text="Plan").pack()
    plan.pack()

    tk.Button(win,text="Upload Photo",command=upload_photo).pack()
    tk.Button(win,text="Save Member",command=save).pack()
