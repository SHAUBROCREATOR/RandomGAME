import tkinter
from tkinter import *
import tkinter.messagebox as box
import os
from tkinter import simpledialog
import random
box.showinfo("BTW","BEFORE YOU GO INTO OUR PROGRAM. I WOULD LIKE TO SAY THAT THERE ARE BIG UPDATES COMING IN THIS PROGRAM SO STAY TURNED FOR IT! BYE")
box.showinfo("if","if you want us to add more buttons plz comment in any video in our channel called RandomVideos2015")
window = Tk()
window.title("Random programs")
window.state("zoomed")
print(r"C:\new\test.py")
label=Label(window,text="Subscribe to RandomVideos2015")
label.pack(padx=500,pady=50)
def message():
    bot_1=box.askyesno("QUESTION","Infect your conputer?")
    if bot_1:
        bot_2=box.showwarning("YOU","ARE YOU SURE!YOU WILL NEVER,EVER,TEVER,LEVER,KEVER,VEVER,ZAVER USE WINDOWS 11 EVER AGAIN!")
        if bot_2:
            bot_3=box.showinfo("HUR HUR","HA HA TRICKED YOU.IT WASEN'T GOING TO DESTROY YOUR COMPUTER")
            if bot_3:
                box.askokcancel("BEAR IN MIND","DON'T EVER RUN A MALWARE!")
                for i in range(10):
                    box.showwarning("DON'T","DO IT")

    else:
        box.showinfo("BYE","FINE")
def shutdown():
    answer = box.askyesno("SHUTDOWN?","Are you sure you want to close this program?")
    if answer:
        window.destroy()
    else:
        box.showerror("ERROR!ERROR!ERROR!ERROR!FAILURE","OK/1^-.")
def MathsQuiz():
    Maths_1=box.askquestion("EXECUTE IT?","ARE YOU SURE YOU WANT TO EXCUTE MATHSQUIZPLUS.PY")
    if Maths_1=="yes":
        os.startfile(r"C:\Sandeep\Python programs\Maths.quiz plus.py")
    else:
         box.showinfo("AWWWWW",":(")
def Number():
    Number_1=box.askyesno("SURE?","ARE YOU READY?")
    if Number_1:
        Number_2=simpledialog.askstring("Tell us ","WHAT'S YOUR NAME")
        if Number_2:
            box.showinfo("Welcome","Hi " + Number_2)
            Number_3=box.askquestion("GO FORWARD?","DO YOU WANT TO GO FORWARD")
            if Number_3:
                Number_4=simpledialog.askstring("TEXT","Where do you live")
                if Number_4:
                    Number_5=box.showinfo("GO IT","YOU LIVE IN   " + Number_4)
                    if Number_5:
                        Number_6=simpledialog.askinteger("Number","What's your credit card number")
                        if Number_6:
                            Number_7=simpledialog.askstring("...","LAST QUESTION:Are you scared of DARK?")
                            if Number_7=="yes":
                               box.showwarning("YOU DIDN'T LISTEN TO ME","WHAT DID I TELL YOU ABOUT NOT RUNNING A MALWARE")
                               box.showwarning("GO!","NOW YOU'RE IN FOR IT DUDE")
                               box.askyesno("READ IT","SOLVE 10 QUESTIONS TO GET YOUR PERSONAL INFORMATION")
                               for i in range(10):
                                   a=random.randint(1,10)
                                   b=random.randint(1,10)
                                   Number_8=simpledialog.askinteger(f"{i + 1}",f"What's {a} + {b}")
                                   if Number_8==a+b:
                                       box.showinfo("CORRECT😀 😁 😃 😄 😊 🥳 🤩 🎉",f"WELL DONE! THE ANSWER IS {Number_8}")
                                   else:
                                       box.showerror("WRONG😡","BAD BOY!STUDY HARD!")
                                       box.showwarning("ANSWER😡 🤬 😠 👿 💢",f"The answer is acually {a+b}")




                                       
                            Number_9 = box.askretrycancel("WELL DONE", "CLICK RETRY TO view your computer AND CANCEL TO END")
                            if Number_9:
                               window = Tk()
                               window.title(f"{Number_2} computer")
                               window.geometry("800x500")

                               hi = Label(window, text=f"User name {Number_2}", fg="magenta", bg="yellow")
                               hi.pack(padx=10, pady=10)

                               bye = Label(window, text=f"User Location {Number_4}", fg="purple")
                               bye.pack(padx=10, pady=10)

                               ello = Label(window, text=f"User Creadit card {Number_6}", fg="blue")
                               ello.pack(padx=10, pady=10)

                               kello = Label(window, text="[00:00:01] SYSTEM INITIALIZATION STARTED...[00:0b0:01] SYSTEM INITIALIZATION STARTED...", fg="red")
                               kello.pack(padx=10, pady=10)           








                                           



def FirstMaths():
    Math_1=box.askquestion("GO?","ARE YOU READY?")
    if Math_1=="yes":
        box.showinfo("LETS","GGGG0000")
        Maths=simpledialog.askinteger("THINK!","TYPE A NUMBER BETWEEN 1 TO 10")
        if Maths:
            box.showinfo(f"Great job your number is {Maths}","CLICK OK TO MOVE FORWARD OR YOU WON'T ESCAPE")
            Maths_3=simpledialog.askinteger("ANS","MULTIFLY YOUR NUMBER BY 5")
            if Maths_3:
               box.showinfo("GOOD JOB","YOU ARE DOING IT")
               Math_4=simpledialog.askinteger("ANS","  Add your number by 5")
               if Math_4:
                  Math_5=simpledialog.askinteger("ANS","DOUBLE YOUR NUMBER")
                  if Math_5:
                     box.showwarning("NO CHEATING","NOW GIRLS AND BOYS , IN THIS QUESTION YOU ARE NOT allowed to use calculator")
                     box.showinfo("BUT...","YOU ARE ALLOWED TO USE A PAPER")
                     box.showwarning("GRRR...","ANYONE WHO IS USING A CALCULATOR WILL RECIVE A 15 CENTUARY DETENTION")
                     Math_6=simpledialog.askstring("ANS","Add YOUR NUMBER BY 2345678901 AND THEN multiply IT BY 7812094543")
                     if Math_6=="56561" :
                        box.showinfo("GOOD","GREAT JOP!GENIUS BOY")
                        box.showinfo("view","do you want to view the error window?")
                        box.showerror("HA HA","HA HA! HERE IT IS")
                        window=Tk()
                        window.title("ERROR ERROR ERROR ERROR ERROR ERROR!")
                        window.state("zoomed")
                        window.configure(bg="black")
                        for i in range(100):
                             RED_CODE = Label(window, text="🚨 SYSTEM FAILURE!!! CHEATER.EXE HAS BEEN DETECTED! WARNING! WARNING! WARNING! YOU THINK YOU CAN OUTSMART SIMPLE MATHS?! PATHETIC! YOUR CALCULATOR HAS BETRAYED YOU! YOUR ANSWERS ARE UNDER INVESTIGATION! ERROR 999: MATHEMATICAL INTEGRITY NOT FOUND! INITIATING SHAME.EXE... LOADING DISAPPOINTMENT... 100% COMPLETE! NOW GO BACK AND USE YOUR BRAIN BEFORE THE NUMBERS START LAUGHING AT YOU! 💀", fg="red")
                             RED_CODE.pack(padx=10, pady=10) 
                        
                        
                     else:
                         box.showinfo("EUGH","AL LEAST YOU TRIED")
                         box.showinfo("BUT DON'T YOU WORRY","IT WAS just a  PRANK")
                         Maths_9=box.askquestion("Is?","Anyway,is your first number(the number you chosse at the start) 9?")
                         if Maths_9=="yes":
                             box.showinfo("YAY!","ONE POINT TO MEE!")
                             box.showwarning("BTW","THE SECRET CODE FOR THE IMPOSSIBLE QUESTION WAS 56561")
                         else:
                             Maths_10=box.askquestion("IS?","Is your first number(the number you chosse at the start) 5?")
                             if Maths_10=="yes":
                                 box.showinfo("YAY!","ONE POINT TO MEE!")
                                 box.showwarning("BTW","THE SECRET CODE FOR THE IMPOSSIBLE QUESTION WAS 56561")
                             else:
                                 BOX_1=box.askquestion("IS?","Is your first number(the number you chosse at the start) 3?")
                                 if BOX_1=="yes":
                                     box.showinfo("YAY!","ONE POINT TO MEE!")
                                     box.showwarning("BTW","THE SECRET CODE FOR THE IMPOSSIBLE QUESTION WAS 56561")
                                 else:
                                     box.showinfo("OK","OK THIS TIME I CAN GUESS YOUR FIRST NUMBER")
                                     box.showinfo("IS","IS")
                                     box.showinfo("YOUR","YOUR")
                                     box.showinfo("NUMBER","꧁༺𝕹𝖚𝖒𝖇𝖊𝖗༻꧂")
                                     FAH_7=box.askquestion("???",f"{Maths}")
                                     if FAH_7=="yes":
                                         box.showinfo("YAY!","ONE POINT TO MEE!")
                                         box.showwarning("BTW","THE SECRET CODE FOR THE IMPOSSIBLE QUESTION WAS 56561")
                                     else:
                                         box.showerror("YOU'RE","LYING")
                                         box.showinfo("??","you are just trying to Ragbait me")
                                         box.showinfo("..","it is your number")
def comic():
    comic=box.askquestion("EXECUTE IT","ARE YOU SURE YOU WANT TO SEE THIS COMIC?")
    if comic=="yes":
        box.showinfo("btw","This comic is called SIMPLE MATHS")
        os.startfile(r"C:\Users\neela\Downloads\Designer.pdf")
    else:
        box.showwarning("AWWW","BELIEVE ME ITS A GOOD COMIC")
def helpers():
    window = Tk()
    window.title("Credits")
    window.geometry("800x500")
    window.configure(bg="black")
    trx_1=Label(window,text="Made by SHAURYA MARWHA(BRO98)")
    trx_2=Label(window,text="Directed by Randomvideos2015")
    trx_3=Label(window,text="COMIC MADE BY COPILET(AI)")
    trx_4=Label(window,text="HELPED BY AI")
    trx_5=Label(window,text="CODED BY SHAUBRO")
    trx_6=Label(window,text="CODED IN PHYTHON")
    trx_1.pack(padx=10, pady=10)
    trx_2.pack(padx=10, pady=10)
    trx_3.pack(padx=10, pady=10)
    trx_4.pack(padx=10, pady=10)
    trx_5.pack(padx=10, pady=10)
    trx_6.pack(padx=10, pady=10)
    
    
                 














          
        
    
                                         
                                         
                                         
                                     
                                     
                                     
                                 
                                     
                             
                             
                         
                         
                        
                     










    








































button=Button(window,text="SHUTDOWN",font="10",command=shutdown)
button_2=Button(window,text="OPEN",font="10",command=message)
button_3=Button(window,text="MathsQUIZ",font="10",command=MathsQuiz)
button_4=Button(window,text="SIMPLE MATHS",bg="light blue",font="Arial",command=Number)
button_5=Button(window,text="WHAT'S MY FIRST NUMBER?",bg="snow",fg="#00FF00",command=FirstMaths)
button_6=Button(window,text="CRASH SYSTEM",bg="red",fg="black",font="10",command=exit)
button_7=Button(window,text="COMIC BOOK",bg="lightgreen",fg="blue",font="10",command=comic)
button_8=Button(window,text="Credits",bg="green",fg="purple",font="10",command=helpers)
button.pack(padx=120,pady=50)
button_2.pack(padx=10,pady=10)
button_3.pack(padx=10,pady=10)
button_4.pack(padx=10,pady=10)
button_5.pack(padx=10,pady=10)
button_6.pack(padx=10,pady=10)
button_7.pack(padx=10,pady=10)
button_8.pack(padx=10,pady=10)
window.mainloop()
