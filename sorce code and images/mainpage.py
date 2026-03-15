from tkinter import *
from tkinter import messagebox
from PIL import Image
from PIL import ImageTk
import ast 
from tkinter.ttk import Combobox
import tkinter as tk
from tkinter import messagebox
import pathlib
import mysql.connector as ms

mainpg=Tk()
mainpg.title("User Selection")
mainpg.geometry('925x500+300+200')
mainpg.configure(bg='#fff')
mainpg.resizable(False,False)

image1= Image.open('customerval (1).jpg')
image1 = image1.resize((500, 400))
image1= ImageTk.PhotoImage(image1)
Label(mainpg,image=image1,border=1,bg='white').place(x=30,y=30)

frame=Frame(mainpg,width=300,height=300,bg='#fff')
frame.place(x=600,y=50)

heading=Label(frame,text="Explore By Categories",fg="#57a1f8",bg="white",font=('Microsoft Yahei UI Light',20,'bold'))
heading.place(x=7,y=10) 
###################################################################################################
def ures_command():
    root1=Toplevel(mainpg)
    root1.title("Data Entry")
    root1.geometry('700x400+300+200')
    root1.resizable(False, False)
    root1.configure(bg="#326273")

    mydb=ms.connect(host='localhost',user='root',passwd='Seshu@2005')
    mycur=mydb.cursor()
    mycur.execute("create database if not exists project")
    mycur.execute("use project")
    mycur.execute("create table if not exists userres(name char(20) , contact int(12), gmail varchar(20) , address varchar(40))")

        
    def submit():
        name=nameValue.get()
        contact=contactValue.get()
        gmail=GmailValue.get()
        address=addressEntry.get(1.0,END)

        query="Insert into userres values('{0}','{1}','{2}','{3}')".format(name,contact,gmail,address)
        mycur.execute(query)
        mydb.commit()
        

        messagebox.showinfo('info','detail added!')

        nameValue.set('')
        contactValue.set('')
        GmailValue.set('')
        addressEntry.delete(1.0,END) 

    def clear():
        nameValue.set('')
        contactValue.set('')
        GmailValue.set('')
        addressEntry.delete(1.0,END) 




    #icon
    icon_image=PhotoImage(file='man.png')
    root1.iconphoto(False,icon_image)

    #heading
    Label(root1,text="PLEASE FILL THIS ENTRY FORM:", font="arial 13", bg="#326273",fg="#fff").place(x=20,y=20)

    #label
    Label(root1,text='Name', font=23, bg="#326273", fg="#fff").place(x=50,y=100)
    Label(root1,text='Contact No.', font=23, bg="#326273", fg="#fff").place(x=50,y=150)
    Label(root1,text='Gmail', font=23, bg="#326273", fg="#fff").place(x=50,y=200)
    Label(root1,text='Address', font=23, bg="#326273", fg="#fff").place(x=50,y=250)

    #ENTRY
    nameValue = StringVar()
    contactValue = StringVar()
    GmailValue = StringVar()

    nameEntry= Entry(root1,textvariable=nameValue,width=45,bd=2,font=20)
    contactEntry = Entry(root1,textvariable=contactValue, width=45, bd=2, font=20)
    gmailEntry = Entry(root1,textvariable=GmailValue,width=15,bd=2,font=20)




    addressEntry = Text(root1,width=50, height=4, bd=4)

    nameEntry.place(x=200,y=100)
    contactEntry.place(x=200,y=150)
    gmailEntry.place(x=200,y=200)
    addressEntry.place(x=200,y=250)

    Button(root1,text="Submit",bg="#326273",fg="white",width=15,height=2,command=submit).place(x=200,y=350)
    Button(root1,text="Clear",bg="#326273",fg="white",width=15,height=2,command=clear).place(x=340,y=350)
    Button(root1,text="Exit",bg="#326273",fg="white",width=15,height=2,command=lambda:root1.destroy()).place(x=480,y=350)

    root1.mainloop()


###################################################################################################    





User_info=Button(frame,width=38,text='User Regestration',border=2,bg='white',cursor='hand2',fg='#57a1f8',font=("Microsoft Yahei UI Light",9),command=ures_command)
User_info.place(x=17,y=70)

###############################################################################################################################################################################
def sres_command():
    root2=Toplevel(mainpg)
    root2.title("Data Entry")
    root2.geometry('700x400+300+200')
    root2.resizable(False, False)
    root2.configure(bg="#326273")


    mydb=ms.connect(host='localhost',user='root',passwd='Seshu@2005')
    mycur=mydb.cursor()
    mycur.execute("create database if not exists project")
    mycur.execute("use project")
    mycur.execute("create table if not exists sellerres(name char(20) , contact int(12), Field_of_service char(20) , address_of_shop varchar(40))")

        
    def submit():
        name=nameValue.get()
        contact=contactValue.get()
        Field_of_service=Service_combobox.get()
        address_of_shop=addressEntry.get(1.0,END)

        query="Insert into sellerres values('{0}','{1}','{2}','{3}')".format(name,contact,Field_of_service,address_of_shop)
        mycur.execute(query)
        mydb.commit()

        messagebox.showinfo('info','detail added!')

        nameValue.set('')
        contactValue.set('')
        addressEntry.delete(1.0,END) 




    def clear():
        nameValue.set('')
        contactValue.set('')
        addressEntry.delete(1.0,END) 




    #icon
    icon_image=PhotoImage(file='man.png')
    root2.iconphoto(False,icon_image)

    #heading
    Label(root2,text="PLEASE FILL THIS ENTRY FORM:", font="arial 13", bg="#326273",fg="#fff").place(x=20,y=20)

    #label
    Label(root2,text='Shop Name', font=23, bg="#326273", fg="#fff").place(x=50,y=100)
    Label(root2,text='Contact No.', font=23, bg="#326273", fg="#fff").place(x=50,y=150)
    Label(root2,text='Field of service', font=23, bg="#326273", fg="#fff").place(x=50,y=200)
    Label(root2,text='Address of shop', font=23, bg="#326273", fg="#fff").place(x=50,y=250)

    #ENTRY
    nameValue = StringVar()
    contactValue = StringVar()
    nameEntry= Entry(root2,textvariable=nameValue,width=45,bd=2,font=20)
    contactEntry = Entry(root2,textvariable=contactValue, width=45, bd=2, font=20)



    #Role
    Service_combobox = Combobox(root2,values=['Mechanic','Fuel','Tow truck'],font='arial 14',state='r',width=14)
    Service_combobox.place(x=200,y=200)
    Service_combobox.set('Fuel')

    addressEntry = Text(root2,width=50, height=4, bd=4)

    nameEntry.place(x=200,y=100)
    contactEntry.place(x=200,y=150)
    addressEntry.place(x=200,y=250)

    Button(root2,text="Submit",bg="#326273",fg="white",width=15,height=2,command=submit).place(x=200,y=350)
    Button(root2,text="Clear",bg="#326273",fg="white",width=15,height=2,command=clear).place(x=340,y=350)
    Button(root2,text="Exit",bg="#326273",fg="white",width=15,height=2,command=lambda:root2.destroy()).place(x=480,y=350)

    root2.mainloop()

################################################################################################################################################################################

User_info=Button(frame,width=38,text='Seller Regestration',border=2,bg='white',cursor='hand2',fg='#57a1f8',font=("Microsoft Yahei UI Light",9),command=sres_command)
User_info.place(x=17,y=180)

mainpg.mainloop()