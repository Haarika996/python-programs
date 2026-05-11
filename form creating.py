from tkinter import*
a=Tk()
a.geometry("500x500")
l1=Label(a,text="Name")
l1.grid(row=0,column=0)
e1=Entry(a)
e1.grid(row=0,column=1)
l2=Label(a,text="Rollno")
l2.grid(row=1,column=0)
e2=Entry(a)
e2.grid(row=1,column=1)
l3=Label(a,text="Branch")
l3.grid(row=2,column=0)
c1=Checkbutton(a,text="CSE")
c1.grid(row=3,column=0)
c2=Checkbutton(a,text="AIML")
c2.grid(row=4,column=0)
l4=Label(a,text="Gender")
l4.grid(row=5,column=0)
R1=Radiobutton(a,text="Male")
R1.grid(row=6,column=0)
R2=Radiobutton(a,text="Female")
R2.grid(row=7,column=0)
l5=Label(a,text="Programming language")
l5.grid(row=8,column=2)
Lb=Listbox(a,height=3)
Lb.insert(1,"python")
Lb.insert(2,"c")
Lb.insert(3,"java")
Lb.grid(row=9,column=3)
b=Button(a,text="submit")
b.grid(row=10,column=3)
a.mainloop()









