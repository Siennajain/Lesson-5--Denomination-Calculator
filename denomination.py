from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

root=Tk()
root.title("DENOMINATION CACULATOR")
root.configure(bg="yellow")
root.geometry("650x400")

upload = Image.open("cashtally.png")
upload = upload.resize((300,300))
image=ImageTk.PhotoImage(upload)

lbl=Label(root,image=image,bg="orange")
lbl.place(x=180,y=20)

lbl1=Label(root,text="Welcome to Denomination Calculator!!",bg="orange")
lbl1.place(relx=0.5,y=340,anchor=CENTER)

def msg():
    msgbox=messagebox.showinfo(
        "alert","Do you want to calculate the denomination amount?"
    )
    if msgbox=='ok':
        topwin()

btn1=Button(root,text="START",command=msg,bg="orange",fg="black")

btn1.place(x=260,y=360)

def topwin():
    top=Toplevel()
    top.title("DENOMINATION CACULATOR")
    top.configure(bg="yellow")
    top.geometry("600x600")

    lbl=Label(top,text="Enter total amount",bg="orange")
    entry = Entry(top)

    lbl1=Label(top,text="Here are the number of notes for each denomination!",bg="orange")

    l1=Label(top,text="500",bg="orange")
    l2=Label(top,text="100",bg="orange")
    l3=Label(top,text="50",bg="orange")
    l4=Label(top,text="10",bg="orange")
    l5=Label(top,text="5",bg="orange")
    l6=Label(top,text="1",bg="orange")

    t1=Entry(top)
    t2=Entry(top)
    t3=Entry(top)
    t4=Entry(top)
    t5=Entry(top)
    t6=Entry(top)

    def calculate():
        try:
            amount = int(entry.get())

            n500=amount//500
            amount%=500

            n100=amount//100
            amount%=100

            n50=amount//50
            amount%=50

            n10=amount//10
            amount%=10

            n5=amount//5
            amount%=5

            n1=amount//1

            t1.delete(0,END)
            t2.delete(0,END)
            t3.delete(0,END)
            t4.delete(0,END)
            t5.delete(0,END)
            t6.delete(0,END)

            t1.insert(END,str(n500))
            t2.insert(END,str(n100))
            t3.insert(END,str(n50))
            t4.insert(END,str(n10))
            t5.insert(END,str(n5))
            t6.insert(END,str(n1))

        except ValueError:
            messagebox.showerror("error","Plese eneter a valid numeber")

    btn = Button(
        top,text='Calculate',
        command=calculate,
        bg="orange",
        fg="black")

        
    lbl.place(x=230, y=50) 
    entry.place(x=200, y=80) 
    btn.place(x=240, y=120)
        
    lbl1.place(x=140, y=170)

    l1.place(x=180, y=200)
    l2.place(x=180, y=230)
    l3.place(x=180, y=260)
    l4.place(x=180, y=290)
    l5.place(x=180, y=320)
    l6.place(x=180, y=350)

    t1.place(x=270, y=200)
    t2.place(x=270, y=230)
    t3.place(x=270, y=260)
    t4.place(x=270, y=290)
    t5.place(x=270, y=320)
    t6.place(x=270, y=350)

    top.mainloop()

root.mainloop()
