
from tkinter import *
def aa():
    global c
    c.delete(0,END)
    c.insert(0,"hello, this app is to write important text and reminders. This app is made by Amir Abas.")
def ab():
    global f
    w=f.get()
    print(w)
    f.delete(0,END)
    n=input()
    f.insert(0,n)
root=Tk()
root.geometry("300x1000")
root.title("my notebook")
a=Text(root,font=("Arial",20),height=5)
b=Button(root,text="about me",width=7,height=5,font=12,command=aa)
c=Entry(root,font=("Arial",20),width=100)
d=Label(root,text="Please enter your text:",font=("Arial",15))
e=Button(root,text="Comments",width=8,height=5,font=12,command=ab)
f=Entry(root,font=("Arial",20),width=100)
g=Button(root,text="exit",width=8,height=5,font=12,command=root.destroy)

b.grid(row=0,column=0)
a.grid(row=1,column=1)
d.grid(row=1,column=0)
c.grid(row=0,column=1)
e.grid(row=3,column=0)
f.grid(row=3,column=1)
g.grid(row=4,column=0)

root.mainloop()
