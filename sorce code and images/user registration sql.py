from tkinter import *
from tkinter.ttk import Combobox
import tkinter as tk
from tkinter import messagebox
import openpyxl ,xlrd
from openpyxl import Workbook
import pathlib
import mysql.connector as ms


root1=Tk()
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






























