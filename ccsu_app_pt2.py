# run the following command from the Terminal: pip install pandas pillow
#import
from tkinter import *
from PIL import ImageTk, Image
import pandas as pd
# --------------------
# Window setup
# --------------------
window = Tk()
window.title('CCSU Mobile App')
window.geometry("700x700")
window.resizable(0, 0)
window.configure(bg='light blue')
# --------------------
# Make white in logo transparent and show it
# --------------------
img = Image.open('logo1.PNG')
# Pillow>=10 changed ANTIALIAS; this keeps it compatible
try:
    img = img.resize((100, 100), Image.Resampling.LANCZOS)
except AttributeError:
    img = img.resize((100, 100), Image.ANTIALIAS)

img = img.convert("RGBA")
data = img.getdata()

newData = []
for item in data:
    #if pixel is white, make it transparent; else keep it
    if item[:3] == (255, 255, 255):
        newData.append((255, 255, 255, 0))
    else:
        newData.append(item)

img.putdata(newData)
img.save("transparent.png")

logo = Image.open("transparent.png")
logo = ImageTk.PhotoImage(logo)
logoLabel = Label(window, image=logo, bg='light blue')
logoLabel.place(x=1, y=1)
# --------------------
data = pd.read_csv("CCSU_Fall_2026_Academic_Calendar.csv")

# Label used to display results
lb = Label(window, justify="left", bg="light blue", anchor="w")
lb.place(x=50, y=200)
# --------------------
# button 1: calendar
def calender():
    df = pd.DataFrame(data, columns=['CalendarDate'])
    selected_rows = df[~df['CalendarDate'].isnull()]
    lb.config(text=selected_rows.to_string(index=False))
    lb.place(x=130, y=200)

# button 2: buildings
def building():
    df = pd.DataFrame(data, columns=['Buildings'])
    selected_rows = df[~df['Buildings'].isnull()]
    lb.config(text=selected_rows.to_string(index=False))
    lb.place(x=130, y=200)

# button 3: faculty
def faculty():
    df = pd.DataFrame(data, columns=['FacultyName'])
    selected_rows = df[~df['FacultyName'].isnull()]
    lb.config(text=selected_rows.to_string(index=False))
    lb.place(x=130, y=200)

# Button 4: business
def business():
    df = pd.DataFrame(["-Accounting", "-Finance", "-Management & Organization", "-Marketing",
    "-Management Information Systems (MIS)", "-Business Analytics"], columns = ["School of Business"])
    selected_rows = df[~df["School of Business"].isnull()]
    lb.config(text=selected_rows.to_string(index=False))
    lb.place(x=130, y=200)

# Button 5: MIS
def mis():
    df = pd.DataFrame(["-Intro to MIS, Intro to MIS", "-Databases Management", "-Systems Analysis & Design",
                       "-Business Analytics / Data Visualization", "-Network and Information Security",
                        "-Project Management", "-Python for Business"], columns = ["MIS Department"])
    selected_rows = df[~df["MIS Department"].isnull()]
    lb.config(text=selected_rows.to_string(index=False))
    lb.place(x=130, y=200)

# --------------------
button1 = Button(window, text='Calendar', command=calender, bg = "blue", fg = "white")
button1.place(x=50, y=110)

button2 = Button(window, text='Buildings', command=building, bg = "blue", fg = "white")
button2.place(x=150, y=110)

button3 = Button(window, text='Faculty', command=faculty, bg = "blue", fg = "white")
button3.place(x=250, y=110)

button4 = Button(window, text= "School of Business Departments", command=business, bg = "blue", fg = "white")
button4.place(x=50, y=150)

button5 = Button(window, text= "MIS Department Core Courses", command=mis, bg = "blue", fg = "white")
button5.place(x=250, y=150)

window.mainloop()
