from tkinter import *

root=Tk()
root.geometry("1000x500")
root.title("bill mangement ")
root.resizable(False, False)


def Reset():
    entry_PizzaPeperoni.delete(0,END)
    entry_PizzaChess.delete(0,END)
    entry_PizzaTomato.delete(0,END)
    entry_wings.delete(0,END)
    entry_GreenSalad.delete(0,END)
    entry_Soup.delete(0,END)
    entry_ColdDrink.delete(0,END)





def Total():
    try:
        a1=int(PizzaPeperoni.get())
    except:
        a1=0
    try:
        a2=int(PizzaChess.get())
    except:
        a2=0
    try:
        a3=int(PizzaTomato.get())
    except:
        a3=0
    try:
        a4=int(wings.get())
    except:
        a4=0
    try:
        a5=int(Soup.get())
    except:
        a5=0
    try:
        a6=int(GreenSalad.get())
    except:
        a6=0
    try:
        a7=int(ColdDrink.get())
    except:
        a7=0

    #define cost of rach item per quantity
    c1=a1*20
    c2=a2*13
    c3=a3*15
    c4=a4*30
    c5=a5*10
    c6=a6*8
    c7=a7*3

    lbl_total=Label(f2,font=("aria",20,"bold"),text="Total", width=16,fg="lightyellow",bg="black")
    lbl_total.place(x=0,y=50)

    entry_total=Entry(f2,font=("aria",20,"bold"),textvariable=Total_bill,bd=6,width=15,bg="lightgreen")
    entry_total.place(x=20,y=100)

    totalcost=c1+c2+c3+c4+c5+c6+c7
    string_bill="CA.",str('%.2f'%totalcost)
    Total_bill.set(string_bill)




Label(text="BILL MANGEMENT FOR RESTURANT",bg="black",fg="white", font=("time new roman",33),width="300",height="2").pack()

#menu
f=Frame(root,bg="darkblue",highlightbackground="black",highlightthickness=1,width=300,height=370)
f.place(x=10,y=118)
Label(f,text="Menu",font=("Gabriola",40,"bold"),fg="white",bg="darkblue").place(x=80,y=0)
Label(f,font=("Lucida Calligraphy",13, "bold"),text="Pizza Peperoni....$20/16inch",fg="white",bg="darkblue").place(x=10,y=80)
Label(f,font=("Lucida Calligraphy",13, "bold"),text="Pizza Chess...........$13/16inch",fg="white",bg="darkblue").place(x=10,y=110)
Label(f,font=("Lucida Calligraphy",13, "bold"),text="Pizza Tomato.......$15/16inch",fg="white",bg="darkblue").place(x=10,y=140)
Label(f,font=("Lucida Calligraphy",13, "bold"),text="Wings ................$30/25pieces",fg="white",bg="darkblue").place(x=10,y=170)
Label(f,font=("Lucida Calligraphy",13, "bold"),text="Soup................$10/each bowl ",fg="white",bg="darkblue").place(x=10,y=200)
Label(f,font=("Lucida Calligraphy",13, "bold"),text="Green Salad......$8/each bowl",fg="white",bg="darkblue").place(x=10,y=230)
Label(f,font=("Lucida Calligraphy",13, "bold"),text="Cold Drink........................$3",fg="white",bg="darkblue").place(x=10,y=260)

#BILL
f2=Frame(root,bg="lightyellow",highlightbackground="black",highlightthickness=1,width=300,height=370)
f2.place(x=690,y=118)

Bill=Label(f2,text="Bill",font=("calibri",20),bg="lightyellow")
Bill.place(x=120,y=10)

#Entry work
f1=Frame(root,bd=5,width=300,height=370,relief=RAISED)
f1.pack()

PizzaPeperoni=StringVar()
PizzaChess=StringVar()
PizzaTomato=StringVar()
wings=StringVar()
Soup=StringVar()
GreenSalad=StringVar()
ColdDrink=StringVar()
Total_bill=StringVar()


# LABEL
labl_PizzaPeperoni=Label(f1,font=("aria",20,"bold"),text="PizzaPeperoni",width=12,fg="blue4")
labl_PizzaChess=Label(f1,font=("aria",20,"bold"),text="PizzaChess",width=12,fg="blue4")
labl_PizzaTomato=Label(f1,font=("aria",20,"bold"),text="PizzaTomato",width=12,fg="blue4")
labl_wings=Label(f1,font=("aria",20,"bold"),text="wings",width=12,fg="blue4")
labl_Soup=Label(f1,font=("aria",20,"bold"),text="Soup",width=12,fg="blue4")
labl_GreenSalad=Label(f1,font=("aria",20,"bold"),text="GreenSalad",width=12,fg="blue4")
labl_ColdDrink=Label(f1,font=("aria",20,"bold"),text="ColdDrink",width=12,fg="blue4")
labl_PizzaPeperoni.grid(row=1,column=0)
labl_PizzaChess.grid(row=2,column=0)
labl_PizzaTomato.grid(row=3,column=0)
labl_wings.grid(row=4,column=0)
labl_Soup.grid(row=5,column=0)
labl_GreenSalad.grid(row=6,column=0)
labl_ColdDrink.grid(row=7,column=0)


#Entry
entry_PizzaPeperoni=Entry(f1,font=("aria",20,"bold"),textvariable=PizzaPeperoni,bd=6,width=8,bg="lightgreen")
entry_PizzaChess=Entry(f1,font=("aria",20,"bold"),textvariable=PizzaChess,bd=6,width=8,bg="lightgreen")
entry_PizzaTomato=Entry(f1,font=("aria",20,"bold"),textvariable=PizzaTomato,bd=6,width=8,bg="lightgreen")
entry_wings=Entry(f1,font=("aria",20,"bold"),textvariable=wings,bd=6,width=8,bg="lightgreen")
entry_Soup=Entry(f1,font=("aria",20,"bold"),textvariable=Soup,bd=6,width=8,bg="lightgreen")
entry_GreenSalad=Entry(f1,font=("aria",20,"bold"),textvariable=GreenSalad,bd=6,width=8,bg="lightgreen")
entry_ColdDrink=Entry(f1,font=("aria",20,"bold"),textvariable=ColdDrink,bd=6,width=8,bg="lightgreen")
entry_PizzaPeperoni.grid(row=1,column=1)
entry_PizzaChess.grid(row=2,column=1)
entry_PizzaTomato.grid(row=3,column=1)
entry_wings.grid(row=4,column=1)
entry_Soup.grid(row=5,column=1)
entry_GreenSalad.grid(row=6,column=1)
entry_ColdDrink.grid(row=7,column=1)

#buttons
btn_rest=Button(f1,bd=5,fg="black",bg="lightblue",font=("arial",16,"bold"),width=10,text="Reset",command=Reset)
btn_rest.grid(row=8,column=0)
btn_total=Button(f1,bd=5,fg="black",bg="lightblue",font=("arial",16,"bold"),width=10,text="Total",command=Total)
btn_total.grid(row=8,column=1)

root.mainloop()