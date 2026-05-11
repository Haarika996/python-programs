from tkinter import*
from tkinter import messagebox   
a=Tk()
a.geometry("500x500")
def fun():
         messagebox.showinfo("Hello","Successfully submitted")
b=Button(a,text="login",command=fun)
b.pack(side=LEFT)

