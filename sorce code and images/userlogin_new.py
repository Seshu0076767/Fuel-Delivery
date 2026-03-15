from tkinter import *
from tkinter import messagebox
import ast
import mysql.connector as ms


window=Tk()
window.title("Signup")
window.geometry('925x500+300+200')
window.configure(bg='#fff')
window.resizable(False,False)

mydb=ms.connect(host='localhost',user='root',passwd='Seshu@2005')
mycur=mydb.cursor()
mycur.execute("create database if not exists project")
mycur.execute("use project")
mycur.execute("create table if not exists userlogindata(username char(20) , password char(20) ,name varchar(102) ,contact int(30), gmail varchar(80) , address varchar(80))")

def DB1():
    username=user.get()
    password=code.get()
    name1=name_1.get()
    contact1=contact.get()
    gmail1=gmail.get()
    address1=address.get()

    query="Insert into userlogindata values('{0}','{1}','{2}','{3}','{4}','{5}')".format(username,password,name1,contact1,gmail1,address1)
    mycur.execute(query)
    mydb.commit()
    

    messagebox.showinfo('info','detail added!')


def signup():
    username=user.get()
    password=code.get()
    confirm_password=conform_code.get()

    if password==confirm_password:
        try:    #if file is available then it will read file and enter data
            file=open("datasheet.txt",'r+')
            d=file.read()
            r=ast.literal_eval(d)

            dict2={username:password}
            r.update(dict2)
            file.truncate(0) #resizes the file to the given number of bytes. If the size is not specified, the current position will be used.
            file.close()

            file=open('datasheet.txt','w')
            w=file.write(str(r))

            messagebox.showinfo('Signup','Sucessfully sign up')
        
        except:       #if file is not available then it will create file
            file=open('datasheet.txt','w')
            pp=str({'Username':'password'})
            file.write(pp)
            file.close()
    else:
        messagebox.showerror('Invalid',"both password should match")

def sign():
    window.destroy()

img=PhotoImage(file='login.png.png')
Label(window,image=img,border=0,bg="white").place(x=50,y=90)

frame=Frame(window,width=350,height=460,bg="#fff")
frame.place(x=480,y=10)

heading=Label(frame,text="Sign up",fg="#57a1f8",bg="white",font=('Microsoft Yahei UI Light',23,'bold'))
heading.place(x=100,y=10) #To place sign up text
###########################################################################################


######----------------------------------
def on_enter(e):
    user.delete(0,'end')
def on_leave(e):
    if user.get=='':
        user.insert(0,'Username')

user = Entry(frame,width=25,fg="black",border=0,bg='white',font=('Microsoft Yahei UI Light',11))
user.place(x=30,y=60)
user.insert(0, 'Username')
user.bind("<FocusIn>",on_enter)
user.bind("<FocusOut>", on_leave)

Frame(frame,width=295,height=2,bg='black').place(x=25,y=90)

######----------------------------------
def on_enter(e):
    code.delete(0,'end')
def on_leave(e):
    if code.get=="":
        code.insert(0,'Username')

code= Entry(frame,width=25,fg="black",border=0,bg='white',font=('Microsoft Yahei UI Light',11))
code.place(x=30,y=100)
code.insert(0, 'Password')
code.bind("<FocusIn>",on_enter)
code.bind("<FocusOut>", on_leave)

Frame(frame,width=295,height=2,bg='black').place(x=25,y=130)

######----------------------------------
def on_enter(e):
    conform_code.delete(0,'end')
def on_leave(e):
    if conform_code.get=="":
        conform_code.insert(0,'conform_code')

conform_code= Entry(frame,width=25,fg="black",border=0,bg='white',font=('Microsoft Yahei UI Light',11))
conform_code.place(x=30,y=140)
conform_code.insert(0, 'Confirm Password')
conform_code.bind("<FocusIn>",on_enter)
conform_code.bind("<FocusOut>", on_leave)

Frame(frame,width=295,height=2,bg='black').place(x=25,y=168)

######----------------------------------
def on_enter(e):
    gmail.delete(0,'end')
def on_leave(e):
    if gmail.get=="":
        gmail.insert(0,'gmail')

gmail= Entry(frame,width=30,fg="black",border=0,bg='white',font=('Microsoft Yahei UI Light',11))
gmail.place(x=30,y=220)
gmail.insert(0, 'Enter Gmail')
gmail.bind("<FocusIn>",on_enter)
gmail.bind("<FocusOut>", on_leave)

Frame(frame,width=295,height=2,bg='black').place(x=25,y=250)

######----------------------------------
def on_enter(e):
    name_1.delete(0,'end')
def on_leave(e):
    if name_1.get=="":
        name_1.insert(0,'name_1')

name_1= Entry(frame,width=25,fg="black",border=0,bg='white',font=('Microsoft Yahei UI Light',11))
name_1.place(x=30,y=180)
name_1.insert(0, 'Enter Name')
name_1.bind("<FocusIn>",on_enter)
name_1.bind("<FocusOut>", on_leave)

Frame(frame,width=295,height=2,bg='black').place(x=25,y=209)

######----------------------------------
def on_enter(e):
    contact.delete(0,'end')
def on_leave(e):
    if contact.get=="":
        contact.insert(0,'name_1')

contact= Entry(frame,width=25,fg="black",border=0,bg='white',font=('Microsoft Yahei UI Light',11))
contact.place(x=30,y=265)
contact.insert(0, 'Contact Number')
contact.bind("<FocusIn>",on_enter)
contact.bind("<FocusOut>", on_leave)

Frame(frame,width=295,height=2,bg='black').place(x=25,y=292)

######----------------------------------
def on_enter(e):
    contact.delete(0,'end')
def on_leave(e):
    if contact.get=="":
        contact.insert(0,'name_1')

contact= Entry(frame,width=25,fg="black",border=0,bg='white',font=('Microsoft Yahei UI Light',11))
contact.place(x=30,y=265)
contact.insert(0, 'Contact Number')
contact.bind("<FocusIn>",on_enter)
contact.bind("<FocusOut>", on_leave)

Frame(frame,width=295,height=2,bg='black').place(x=25,y=292)

######----------------------------------
def on_enter(e):
    address.delete(0,'end')
def on_leave(e):
    if address.get=="":
        address.insert(0,'address')

address= Entry(frame,width=25,fg="black",border=0,bg='white',font=('Microsoft Yahei UI Light',11))
address.place(x=30,y=310)
address.insert(0, 'Adresss')
address.bind("<FocusIn>",on_enter)
address.bind("<FocusOut>", on_leave)

Frame(frame,width=295,height=2,bg='black').place(x=25,y=337)
#---------------------------------

Button(frame,width=39,pady=7,text='signup',bg='#57a1f8',fg='white',border=0,command=lambda:[signup(),DB1()]).place(x=35,y=360)
label=Label(frame,text='I have an account?',fg='black',bg='white',font=("Microsoft Yahei UI Light",9))
label.place(x=90,y=400)
signin=Button(frame,width=6,text='sign in',border=0,bg='white',cursor='hand2',fg='#57a1f8')
signin.place(x=200,y=400)

window.mainloop()
