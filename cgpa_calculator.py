from tkinter import *
from tkinter import messagebox
root=Tk(); root.title("CGPA Calculator")
Label(root,text="Course Unit").grid(row=0,column=0)
Label(root,text="Grade").grid(row=1,column=0)
u=Entry(root); g=Entry(root); u.grid(row=0,column=1); g.grid(row=1,column=1)
courses=[]; gp={"A":5,"B":4,"C":3,"D":2,"E":1,"F":0}
def add():
    try:
        courses.append((int(u.get()),g.get().upper())); u.delete(0,END); g.delete(0,END)
    except: messagebox.showerror("Error","Invalid Input")
def calc():
    tp=tu=0
    for cu,gr in courses: tp+=cu*gp[gr]; tu+=cu
    if not tu: return
    c=tp/tu
    cls="First Class" if c>=4.5 else "Second Class Upper" if c>=3.5 else "Second Class Lower" if c>=2.4 else "Third Class" if c>=1.5 else "Pass"
    r.config(text=f"CGPA={c:.2f}\n{cls}")
Button(root,text="Add",command=add).grid(row=2,column=0)
Button(root,text="Calculate",command=calc).grid(row=2,column=1)
r=Label(root); r.grid(row=3,columnspan=2)
root.mainloop()
