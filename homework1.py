from tkinter import *

root = Tk()
root.geometry('600x600')
root.configure(bg="lightblue")


btn = Button(root,text="Create repl",bd=5).place(x=250,y=300)
label = Label(root,text="Pick a template").place(x=75,y=75)
entry1 = Entry(root,width=50).place(x=175,y=75)
label2 = Label(root,text="Name your project").place(x=60,y=175)
entry2 = Entry(root,width=50).place(x=175,y=175)








root.mainloop()


