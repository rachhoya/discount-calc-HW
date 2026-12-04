from tkinter import *
window=Tk()
window.config(background="steelblue1")
window.title("discount app")
window.geometry("400x350")


def calculate():
    og=float(entry1.get())
    discount=float(entry2.get())
    save=float(og*(discount/100))
    finish=float(og-save)

    t1.delete("1.0",END)
    t1.insert(END,save)

    t2.delete("1.0",END)
    t2.insert(END,finish)

original=Label(window,text="original price:",bg="papayawhip",font=("Arial",13))
original.place(x=30,y=40)

entry1=Entry(window,width=15,bg="papayawhip",font=("Arial",13))
entry1.place(x=150,y=40)

discount_per=Label(window,text="discount percentage:",bg="papayawhip",font=("Arial",13))
discount_per.place(x=30,y=90)

entry2=Entry(window,width=15,bg="papayawhip",font=("Arial",13))
entry2.place(x=200,y=90)

button=Button(window,text="calculate",bg="papayawhip",relief="raised",command=calculate)
button.place(x=170,y=140)

saved=Label(window,text="amount saved:",bg="papayawhip",font=("Arial",13))
saved.place(x=30,y=190)

final=Label(window,text="final price:",bg="papayawhip",font=("Arial",13))
final.place(x=30,y=230)

t1=Text(window,height=1,bg="papayawhip",width=15,font=("Arial",13))
t1.place(x=155,y=190)

t2=Text(window,height=1,bg="papayawhip",width=15,font=("Arial",13))
t2.place(x=125,y=230)


window.mainloop()