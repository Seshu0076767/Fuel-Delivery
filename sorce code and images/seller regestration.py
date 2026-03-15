from tkinter import *
from tkinter.ttk import Combobox
import tkinter as tk
from tkinter import messagebox
import openpyxl ,xlrd
from openpyxl import Workbook
import pathlib
import mysql.connector as ms


root2=Tk()
root2.title("Data Entry")
root2.geometry('700x400+300+200')
root2.resizable(False, False)
root2.configure(bg="#326273")


file=pathlib.Path('sres.xlsx')
if file.exists():
    pass
else:
    file=Workbook()
    sheet=file.active
    sheet['A1']='Shop Name'
    sheet['B1']='PhoneNumber'
    sheet['C1']='Field of service'
    sheet['D1']='Address of shop'

    file.save('sres.xlsx')

    
def submit():
    name=nameValue.get()
    contact=contactValue.get()
    Field_of_service=Service_combobox.get()
    address_of_shop=addressEntry.get(1.0,END)

    file=openpyxl.load_workbook("sres.xlsx")
    sheet=file.active
    sheet.cell(column=1, row=sheet.max_row+1,value=name)
    sheet.cell(column=2, row=sheet.max_row,value=contact)
    sheet.cell(column=3, row=sheet.max_row,value=Field_of_service)
    sheet.cell(column=4, row=sheet.max_row,value=address_of_shop)

    file.save('sres.xlsx')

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



#fos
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






























