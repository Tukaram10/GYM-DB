import tkinter as tk
from tkinter import messagebox
from db import get_connection
from logger import log_info, log_error

def login(root):
    def authenticate():
        query = """
        SELECT role FROM users
        WHERE username=%s AND password=%s
        """
        try:
            conn = get_connection()
            cur = conn.cursor()
            cur.execute(query, (user.get(), pwd.get()))
            row = cur.fetchone()
            conn.close()

            log_info(
                f"LOGIN ATTEMPT USER={user.get()}",
                query
            )

            if row:
                log_info(
                    f"LOGIN SUCCESS USER={user.get()} ROLE={row[0]}"
                )
                root.destroy()
                from dashboard import dashboard
                dashboard(row[0], user.get())
            else:
                log_error("LOGIN FAILED INVALID CREDENTIALS", query)
                messagebox.showerror("Error","Invalid Login")

        except Exception as e:
            log_error(f"LOGIN ERROR {e}", query)

    root.title("GYM Login")
    tk.Label(root,text="Username").pack()
    user = tk.Entry(root)
    user.pack()

    tk.Label(root,text="Password").pack()
    pwd = tk.Entry(root, show="*")
    pwd.pack()

    tk.Button(root,text="Login",command=authenticate).pack(pady=10)
