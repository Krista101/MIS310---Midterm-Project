import tkinter as tk
from tkinter import messagebox

main_window = tk.Tk()
main_window.title("Employee Record System")
main_window.geometry("500x500")
main_window.resizable(width=False, height=False)

employees = []
curr_sel = None
name = tk.StringVar(value = "")
department = tk.StringVar(value = "Select Department")
isFulltime = tk.BooleanVar(value = True)

# ~Title~
tk.Label(main_window, text = "- Employee Record System -", font = ("Arial", 18, "bold"), bd = 2, relief = "groove", padx = 10, pady = 8).pack(pady = 10)

# - INPUT FRAME -
input_frame = tk.Frame(main_window)
input_frame.pack(pady = 10)

# ~Employee Name~
tk.Label(input_frame, text = "Employee name:", bd = 2, relief = "groove", padx = 5, pady = 5).grid(row = 0, column = 0, pady = 5)
tk.Entry(input_frame, textvariable = name, width = 30).grid(row = 0, column = 1, padx = 10, pady = 5)

# ~Department~
tk.Label(input_frame, text = "Department: ", bd = 2, relief = "groove", padx = 5, pady = 5).grid(row = 1, column = 0, pady = 5)
tk.OptionMenu(input_frame, department, "Human Resources", "Finance", "Information Technology", "Marketing",
              "Operations").grid(row = 1, column = 1, pady =5)

# ~Employment Status~
tk.Label(input_frame, text = "Employment Status:", bd = 2, relief = "groove", padx = 5, pady = 5).grid(row = 2, column = 0, pady = 5)

#Checkbox to determine employment status
tk.Checkbutton(input_frame, text = "Full-time", variable = isFulltime).grid(row = 2, column = 1, pady = 5)

# - EMPLOYEE RECORD -
tk.Label(main_window, text = "Employee Record", font = ("Arial", 11, "bold")).pack(pady = (10, 3))

# - LISTBOX AND SCROLLBAR frame -
record_frame = tk.Frame(main_window)
record_frame.pack(padx = 15, pady = 10, fill = "both", expand = True)

# ~SCROLLBAR~
record_scrollbar = tk.Scrollbar(record_frame)
record_scrollbar.pack(side = "right", fill = "y")

# - LISTBOX -
record = tk.Listbox(record_frame, width = 65, height = 10, yscrollcommand = record_scrollbar.set)
record_scrollbar.config(command = record.yview)
record.pack(side = "left", fill = "both", expand = True)

# - ADD NEW EMPLOYEE -
def add_employee():
    if not validate_input():
        return

    if isFulltime.get():
        status = "Full-time"
    else:
        status = "Part-time"

    employee = {
        "name": name.get().strip(),
        "department": department.get(),
        "status": status,
    }
    employees.append(employee)
    show_records()
    clear()

# ~Select Employee~
def emp_sel(event):
    global curr_sel
    select = record.curselection()

    if select:
        curr_sel = select[0]
        employee = employees[curr_sel]
        name.set(employee["name"])
        department.set(employee["department"])

        if employee["status"] == "Full-time":
            isFulltime.set(True)
        else:
            isFulltime.set(False)

record.bind("<<ListboxSelect>>", emp_sel)

# ~Edit employee~
def edit_employee():
    global curr_sel
    if curr_sel is None:
        messagebox.showerror("Selection Error", "Select an employee to edit")
        return
    if not validate_input():
        return

    if isFulltime.get():
        status = "Full-time"
    else:
        status = "Part-time"

    employees[curr_sel] = {
        "name": name.get().strip(),
        "department": department.get(),
        "status": status
    }

    show_records()
    clear()

# ~Display~
def show_records():
    record.delete(0, tk.END)
    for employee in employees:
        record.insert(tk.END, employee["name"] + "~" + employee["department"] + "~" + employee["status"])

# ~Error Handler~
def validate_input():
    if not name.get().strip():
        messagebox.showerror("Input Error", "Please enter the employee's name.")
        return False

    if department.get() == "Select Department":
        messagebox.showerror("Input Error", "Please select a department.")
        return False

    return True

# ~Clear entry widget~
def clear():
    global curr_sel
    name.set("")
    department.set("Select Department")
    isFulltime.set(True)
    curr_sel = None
    record.selection_clear(0, tk.END)

# ~Exit Program~
def quit():
    main_window.destroy()

# - BUTTONS -
button_frame = tk.Frame(main_window)
button_frame.pack(pady = 5)
# ~ADD~
tk.Button(button_frame, text = "ADD Employee", command = add_employee, width = 15).pack(side = "left", padx = 5)
# ~EDIT~
tk.Button(button_frame, text = "EDIT Employee", command = edit_employee, width = 15).pack(side = "left", padx = 5)
# ~QUIT~
tk.Button(main_window, text = "QUIT", command = quit, width = 15).pack(pady = 10)

main_window.mainloop()