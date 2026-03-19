from tkinter import *
from tkinter import messagebox
from tkinter import ttk
import sqlite3
try:

    def add_emp():
        id = id_entry.get()
        name = name_entry.get()
        salary = salary_entry.get()
        mobile = mobile_entry.get()
        email = email_entry.get()

        if id=="" or name=="" or salary=="" or mobile=="" or email=="":
                messagebox.showwarning("Input Error","All fields are required")
                return
    
        cur.execute("INSERT INTO employee(id,name,salary,mobile,email) VALUES(?,?,?,?,?)",(id,name,salary,mobile,email))
        con.commit()
        messagebox.showinfo("SUCCESS","Employee Added Successfully")
        
        # Clear input fields
        id_entry.delete(0, END)
        name_entry.delete(0, END)
        salary_entry.delete(0, END)
        mobile_entry.delete(0, END)
        email_entry.delete(0, END)
    
    def show_emp():
        new_win=Toplevel(th)
        new_win.title("Employee List")
        new_win.geometry("600x300")
        
        scroll = Scrollbar(new_win)        
        scroll.pack(side=RIGHT, fill=Y)

        table = ttk.Treeview(new_win)

        table.config(yscrollcommand=scroll.set)
        scroll.config(command=table.yview)
        
        table['columns'] = ("ID", "Name", "Salary", "Mobile", "Email")
        table.column("#0", width=0, stretch=NO)
        table.column("ID", anchor=CENTER, width=60)
        table.column("Name", anchor=CENTER, width=120)
        table.column("Salary", anchor=CENTER, width=100)
        table.column("Mobile", anchor=CENTER, width=120)
        table.column("Email", anchor=CENTER, width=180)

        table.heading("#0", text="")
        table.heading("ID", text="ID")
        table.heading("Name", text="Name")
        table.heading("Salary", text="Salary")
        table.heading("Mobile", text="Mobile")
        table.heading("Email", text="Email")

        cur.execute("SELECT * FROM employee")
        rows = cur.fetchall()
        
        #inserting rows in table/treeview/tree
        for r in rows:
            table.insert("", END, values=r)

        table.pack(fill=BOTH,expand=True)

    def search_emp():
        emp_id = id_entry.get()
        if emp_id == "":
            messagebox.showwarning("Input Error", "Enter Employee ID")
            #clearing input field    
            name_entry.delete(0, END)
            salary_entry.delete(0, END)
            mobile_entry.delete(0, END)
            email_entry.delete(0, END)            
            return
        
        cur.execute("SELECT * FROM employee WHERE id=?", (emp_id,))
        row = cur.fetchone()
    
        if row:
            messagebox.showinfo("Employee Found", f"ID: {row[0]}\nName: {row[1]}\nSalary: {row[2]}\nMobile: {row[3]}\nEmail: {row[4]}")
        else:
            messagebox.showerror("Not Found", "No employee with this ID")   

        #clearing input field
        id_entry.delete(0, END)
        name_entry.delete(0, END)
        salary_entry.delete(0, END)
        mobile_entry.delete(0, END)
        email_entry.delete(0, END)
        
    def update_email():
        emp_id = id_entry.get()
        new_email = email_entry.get()
    
        if emp_id == "" or new_email == "":
            messagebox.showwarning("Input Error", "Enter ID and new Email")
            # Clear input fields    
            name_entry.delete(0, END)
            salary_entry.delete(0, END)
            mobile_entry.delete(0, END)
            return
    
        cur.execute("UPDATE employee SET email=? WHERE id=?", (new_email, emp_id))
        con.commit()
    
        if cur.rowcount > 0:
            messagebox.showinfo("Success", "Email updated successfully")
        else:
            messagebox.showerror("Error", "Employee not found")    
        
        # Clear input fields
        id_entry.delete(0, END)
        name_entry.delete(0, END)
        salary_entry.delete(0, END)
        mobile_entry.delete(0, END)
        email_entry.delete(0, END)

    def delete_emp():
        emp_id = id_entry.get()
    
        if emp_id == "":
            messagebox.showwarning("Input Error", "Enter Employee ID")
            # Clear input fields
            name_entry.delete(0, END)
            salary_entry.delete(0, END)
            mobile_entry.delete(0, END)
            email_entry.delete(0, END)
    
            return
    
        cur.execute("DELETE FROM employee WHERE id=?", (emp_id,))
        con.commit()
    
        if cur.rowcount > 0:
            messagebox.showinfo("Success", "Employee deleted successfully")
        else:
            messagebox.showerror("Error", "Employee not found")     

        # Clear input fields
        id_entry.delete(0, END)
        name_entry.delete(0, END)
        salary_entry.delete(0, END)
        mobile_entry.delete(0, END)
        email_entry.delete(0, END)
       
    def total_emps():
        cur.execute("SELECT COUNT(*) FROM employee")
        count = cur.fetchone()[0]
        messagebox.showinfo("Total Employees", f"Total employees: {count}")

    def close_app():
        con.close()
        th.destroy()


    th = Tk()
    th.title("Employee Management System")
    th.geometry("500x400")

    Label(th, text="Employee ID",height=2).grid(row=0, column=0)
    Label(th, text="Name",height=2).grid(row=1, column=0)
    Label(th, text="Salary",height=2).grid(row=2, column=0)
    Label(th, text="Mobile",height=2).grid(row=3, column=0)
    Label(th, text="Email",height=2).grid(row=4, column=0)

    id_entry = Entry(th)
    name_entry = Entry(th)
    salary_entry = Entry(th)
    mobile_entry = Entry(th)
    email_entry = Entry(th)

    id_entry.grid(row=0, column=1)
    name_entry.grid(row=1, column=1)
    salary_entry.grid(row=2, column=1)
    mobile_entry.grid(row=3, column=1)
    email_entry.grid(row=4, column=1)

    con=sqlite3.connect("project1.db")
    print("Database Connected")
    cur=con.cursor()
    cur.execute("""CREATE TABLE IF NOT EXISTS employee(id INTEGER PRIMARY KEY,name TEXT,salary REAL,mobile INTEGER,email TEXT)""")

    Button(th, text="Add Employee",command=add_emp).grid(row=6, column=0)
    Button(th, text="Show Employees",command=show_emp).grid(row=6, column=1)
    Button(th, text="Search by ID",command=search_emp).grid(row=7, column=0)
    Button(th, text="Update Email",command=update_email).grid(row=7, column=1)
    Button(th, text="Delete Employee",command=delete_emp).grid(row=8, column=0)
    Button(th, text="Total Employees",command=total_emps).grid(row=8, column=1)

    th.protocol("WM_DELETE_WINDOW",close_app)
    th.mainloop()
except Exception as ex:
    print ("error=",ex)    