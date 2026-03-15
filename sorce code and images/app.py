from tkinter import *
from tkinter import messagebox
import ast
from tkinter.ttk import Combobox
import tkinter as tk
from tkinter import messagebox
import pathlib
from PIL import Image
from PIL import ImageTk
import mysql.connector as ms

root = Tk()
root.title("Login")
root.geometry('925x500+300+200')
root.configure(bg='#fff')
root.resizable(False, False)


def signin():
    global username
    username = user.get()
    password = code.get()

    file = open('datasheet.txt', 'r')
    d = file.read()
    r = ast.literal_eval(d)
    file.close()

# print(r.keys())
# print(r.values())

    # it will find username in file and corresponding password
    if username in r.keys() and password == r[username]:
        mainpg=Toplevel(root)
        mainpg.title("User Selection")
        mainpg.geometry('925x500')
        mainpg.configure(bg='#fff')
        mainpg.resizable(False,False)

        image1= Image.open('customerval (1).png')
        image1 = image1.resize((500, 400))
        image1= ImageTk.PhotoImage(image1)
        Label(mainpg,image=image1,border=1,bg='white').place(x=30,y=30)

        frame=Frame(mainpg,width=300,height=300,bg='#fff')
        frame.place(x=600,y=50)

        heading=Label(frame,text="Explore By Categories",fg="#57a1f8",bg="white",font=('Microsoft Yahei UI Light',20,'bold'))
        heading.place(x=7,y=0) 

        #####################################################################################################################################################################

        def DB3():
            mydb=ms.connect(host='localhost',user='root',passwd='Seshu@2005')
            mycur=mydb.cursor()
            mycur.execute("create database if not exists project")
            mycur.execute("use project")
            mycur.execute("create table if not exists Petrol_final1(username varchar(50), Petrol_bunk varchar(20) , Type_of_fuel varchar(30), Quantity int(20) , location varchar(40),Final_price varchar(20))")

            quantity1=QuantityValue.get()
            petrol1=Petrol_combobox.get()
            Type1=Type_combobox.get()
            address1=addressEntry.get(1.0,END)    
            
        
            query="Insert into Petrol_final1 values('{0}','{1}','{2}','{3}','{4}','{5}')".format(username,Type1,petrol1,quantity1,address1,total)
            mycur.execute(query)
            mydb.commit() 
            messagebox.showinfo('info','order sucessfully placed')   

        ######################################################################################################################################################################### 

        #############################CHECK out page##########################################################################################################################

        def chkout1():
            root3=Toplevel(root1)
            root3.title("Data Entry")
            root3.geometry('700x400')
            root3.resizable(False, False)
            root3.configure(bg="#326273")

            #heading
            Label(root3,text="CHECK-OUT", font=("Microsoft Yahei UI Light",25), bg="#326273",fg="#fff").place(x=250,y=20)


            #label
            Label(root3,text='Price:', bg="#326273", fg="#fff",font=("Microsoft Yahei UI Light",12)).place(x=50,y=100)
            Label(root3,text='Tax:', bg="#326273", fg="#fff",font=("Microsoft Yahei UI Light",12)).place(x=50,y=130)
            Label(root3,text='Discount:', bg="#326273", fg="#fff",font=("Microsoft Yahei UI Light",12)).place(x=50,y=160)
            Label(root3,text='------------------------------------', font=23, bg="#326273", fg="#fff").place(x=50,y=190)
            Label(root3,text='Final Price:', bg="#326273", fg="#fff",font=("Microsoft Yahei UI Light",12)).place(x=50,y=210)
            Label(root3,text='------------------------------------', font=23, bg="#326273", fg="#fff").place(x=50,y=230)    
            Label(root3,text='Only cash on delivery available', bg="#326273", fg="black",font=("Microsoft Yahei UI Light",12)).place(x=50,y=280)   

            #calculation
            price=int(quantity)*84
            tax=price/3
            discount=0.2*price
            global total
            total=price+tax-discount


            Label(root3,text=price, font=23, bg="#326273", fg="#fff").place(x=100,y=100)
            Label(root3,text=tax, font=23, bg="#326273", fg="#fff").place(x=100,y=130)    
            Label(root3,text=discount, font=23, bg="#326273", fg="#fff").place(x=150,y=160)
            Label(root3,text=total, font=23, bg="#326273", fg="#fff").place(x=150,y=210)

            Button(root3,text="Place order",bg="#326273",fg="white",width=15,height=2,command=lambda:[DB3()]).place(x=290,y=350)


            root3.mainloop()


        #####################################################################################################################################################################



        def DB1():
            mydb=ms.connect(host='localhost',user='root',passwd='Seshu@2005')
            mycur=mydb.cursor()
            mycur.execute("create database if not exists project")
            mycur.execute("use project")
            mycur.execute("create table if not exists Petrol(Petrol_bunk char(20) , Type_of_fuel char(30), Quantity int(20) , location varchar(40))")


            global quantity
            
            quantity=QuantityValue.get()
            petrol=Petrol_combobox.get()
            Type=Type_combobox.get()
            address=addressEntry.get(1.0,END)    

        
            query="Insert into Petrol values('{0}','{1}','{2}','{3}')".format(Type,petrol,quantity,address)
            mycur.execute(query)
            mydb.commit()    

        #########################################################################################################################################################################         


        def fun1():
            global root1
            root1=Toplevel(mainpg)
            root1.title("Data Entry")
            root1.geometry('700x400')
            root1.resizable(False, False)
            root1.configure(bg="#326273")

            #icon
            icon_image=PhotoImage(file='man.png')
            root1.iconphoto(False,icon_image)

            #heading
            Label(root1,text="PLEASE FILL THIS ENTRY FORM:", font="arial 13", bg="#326273",fg="#fff").place(x=20,y=20)

            #label
            Label(root1,text='Petrol bunk', font=23, bg="#326273", fg="#fff").place(x=50,y=100)
            Label(root1,text='Type of fuel', font=23, bg="#326273", fg="#fff").place(x=50,y=150)
            Label(root1,text='Quantity in liters', font=23, bg="#326273", fg="#fff").place(x=50,y=200)
            Label(root1,text='Curret location', font=23, bg="#326273", fg="#fff").place(x=50,y=250)

            #ENTRY
            global QuantityValue
            QuantityValue = StringVar()
            QuantityEntry= Entry(root1,textvariable=QuantityValue,width=45,bd=2,font=20)
        
            #Role
            global Petrol_combobox   
            Petrol_combobox = Combobox(root1,values=['Shell','Chevron','ExxonMobil','TotalEnergies','Bharat petroleum'],font='arial 14',state='r',width=14)
            Petrol_combobox.place(x=200,y=100)
            Petrol_combobox.set('Shell')

            global Type_combobox
            Type_combobox = Combobox(root1,values=['Diesel','Gasoline','Petrol'],font='arial 14',state='r',width=14)
            Type_combobox.place(x=200,y=150)
            Type_combobox.set('Petrol')

            global addressEntry

            addressEntry = Text(root1,width=50, height=4, bd=4)

            QuantityEntry.place(x=200,y=200)
            addressEntry.place(x=200,y=250)

            Button(root1,text="Submit",bg="#326273",fg="white",width=15,height=2,command=lambda:[DB1(),chkout1()]).place(x=290,y=350)
                
            root1.mainloop()

        ##############################################################################################################################################################################    

        User_info=Button(frame,width=38,text='Buy Fuel',border=2,bg='white',cursor='hand2',fg='#57a1f8',font=("Microsoft Yahei UI Light",9),command=fun1)
        User_info.place(x=17,y=100)

        ###############################################################################################################################################################################

        def DB2():
            mydb=ms.connect(host='localhost',user='root',passwd='Seshu@2005')
            mycur=mydb.cursor()
            mycur.execute("create database if not exists project")
            mycur.execute("use project")
            mycur.execute("create table if not exists Mech_Truck(Choice char(20) , wheeler varchar(30), Current_location varchar(100) , problem varchar(80))")

            a=abc_combobox.get()
            b=Type_combobox.get()
            c=LocValue.get()
            d=ProbValue.get()    
        
            query="Insert into Mech_Truck values('{0}','{1}','{2}','{3}')".format(a,b,c,d)
            mycur.execute(query)
            mydb.commit()     

        #################################################################################################################################################################################

        def fun2():
            root2=Toplevel(mainpg)
            root2.title("Data Entry")
            root2.geometry('700x400+300+200')
            root2.resizable(False, False)
            root2.configure(bg="#326273")

            #icon
            icon_image=PhotoImage(file='man.png')
            root2.iconphoto(False,icon_image)

            #heading
            Label(root2,text="PLEASE FILL THIS ENTRY FORM:", font="arial 13", bg="#326273",fg="#fff").place(x=20,y=20)

            #label
            Label(root2,text='Select Choice', font=23, bg="#326273", fg="#fff").place(x=50,y=100)
            Label(root2,text='2 or 4 wheeler', font=23, bg="#326273", fg="#fff").place(x=50,y=150)
            Label(root2,text='Current location', font=23, bg="#326273", fg="#fff").place(x=50,y=200)
            Label(root2,text='Describe your problem', font=23, bg="#326273", fg="#fff").place(x=50,y=250)

            #Entry
            global ProbValue
            global LocValue
            ProbValue=StringVar()
            LocValue=StringVar()
            ProbEntry= Entry(root2,textvariable=ProbValue,width=45,bd=4,font=20)
            LocEntry = Entry(root2,textvariable=LocValue, width=45, bd=2, font=20)

            ProbEntry.place(x=250,y=250)
            LocEntry.place(x=250,y=200)

            global Type_combobox
            global abc_combobox
            Type_combobox= Combobox(root2,values=['2 wheeler','4 wheeler','truck or bus'],font='arial 14',state='r',width=14)
            Type_combobox.place(x=250,y=150)
            Type_combobox.set('4 wheeler')

            abc_combobox= Combobox(root2,values=['Mechanic','Tow truck'],font='arial 14',state='r',width=14)
            abc_combobox.place(x=250,y=100)
            abc_combobox.set('')

            Button(root2,text="Submit",bg="#326273",fg="white",width=15,height=2,command=DB2).place(x=290,y=300)
            
            root2.mainloop()

        ################################################################################################################################################################################

        User_info=Button(frame,width=38,text='Request Mechanic/Tow truck',border=2,bg='white',cursor='hand2',fg='#57a1f8',font=("Microsoft Yahei UI Light",9),command=fun2)
        User_info.place(x=17,y=180)

        ###############################################################################################################################################################################

        mainpg.mainloop()       
       



    else:
        messagebox.showerror('Invalid', 'invalid usernname or password')
###################################################3##########################################################################################################


def signup_command():
    window = Toplevel(root)
    # window=Tk()
    window.title("Signup")
    window.geometry('925x500+300+200')
    window.configure(bg='#fff')
    window.resizable(False,False)

    mydb=ms.connect(host='localhost',user='root',passwd='Seshu@2005')
    mycur=mydb.cursor()
    mycur.execute("create database if not exists project")
    mycur.execute("use project")
    mycur.execute("create table if not exists userlogindata(username char(20) , password char(20) ,name char(20) ,contact int(20), gmail varchar(20) , address varchar(40))")

    def DB1():
        username=user.get()
        password=code.get()
        global name1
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
        if user.get=="":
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

    gmail= Entry(frame,width=25,fg="black",border=0,bg='white',font=('Microsoft Yahei UI Light',11))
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


############################################################################################################################################################################

img = PhotoImage(file='login(2).png')
Label(root, image=img, border=0, bg='white').place(x=50, y=90)

frame = Frame(root, width=350, height=350, bg='#fff')
frame.place(x=480, y=70)

heading = Label(frame, text="Sign in", fg="#57a1f8", bg="white",
                font=('Microsoft Yahei UI Light', 23, 'bold'))
heading.place(x=100, y=5)
# =====================


def on_enter(e):
    user.delete(0, 'end')


def on_leave(e):
    if user.get == "":
        user.insert(0, 'Username')


user = Entry(frame, width=25, fg="black", border=0,
             bg='white', font=('Microsoft Yahei UI Light', 11))
user.place(x=30, y=80)
user.insert(0, 'Username')
user.bind('<FocusIn>', on_enter)
user.bind('<FocusOut>', on_leave)


Frame(frame, width=295, height=2, bg='black').place(x=25, y=107)

# ----------------------


def on_enter(e):
    code.delete(0, 'end')


def on_leave(e):
    if code.get == "":
        code.insert(0, 'Password')


code = Entry(frame, width=25, fg="black", border=0,
             bg='white', font=('Microsoft Yahei UI Light', 11))
code.place(x=30, y=150)
code.insert(0, 'Password')
code.bind("<FocusIn>", on_enter)
code.bind("<FocusOut>", on_leave)

Frame(frame, width=295, height=2, bg='black').place(x=25, y=177)

##############################################

Button(frame, width=39, pady=7, text='sign in', bg='#57a1f8',
       fg='white', border=0, command=signin).place(x=35, y=204)
label = Label(frame, text='Dont have an account?', fg='black',
              bg='white', font=("Microsoft Yahei UI Light", 9))
label.place(x=75, y=270)

sign_up = Button(frame, width=6, text='Sign up', border=0, bg='white',
                 cursor='hand2', fg='#57a1f8', command=signup_command)
sign_up.place(x=215, y=270)


root.mainloop()