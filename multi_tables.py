import tkinter
from tkinter import *
from tkinter.ttk import Combobox

def tabgen():
    fetch_num = int(ddmenu.get())
    fetch_rad = rad_sre.get()
    text = ''
    for i in range(1, fetch_rad+1):
        text+=f"{fetch_num}*{i} = {fetch_num*i}\n"
    result.config(text = text)
    result.grid(row=3,column=1)
        
        
window = Tk()
window.geometry("500x500")
window.title("Maths Document")

main_heading = Label(window, text = "Mutiplication Table Gen")
main_heading.pack(side = "top")

frm_1 = Frame(window)
frm_1.pack(side = "top", pady= 10)

num_rng = Label(frm_1, text = "Number & Range")
num_rng.grid(row=1, column=1)


opts = list(range(1,11))
ddmenu = Combobox(frm_1, values=opts, width=10)
ddmenu.grid(row=1, column=2)

table_gen = Button(frm_1, text = "Generate", command = tabgen)
table_gen.grid(row=1,column=3)

result = Label(frm_1, font = ("Aptos", 10, "bold"), bg = "Orange", fg = "Cyan")
result.grid(row=5, column=2)

rad_sre = IntVar()
rad_btn = Radiobutton(frm_1, text = "10", value=10, variable=rad_sre)
rad_btn2 = Radiobutton(frm_1, text = "20", value=20, variable=rad_sre)
rad_btn3 = Radiobutton(frm_1, text = "30", value=30, variable=rad_sre)

rad_btn.grid(row=2,column=1)
rad_btn2.grid(row=2,column=2)
rad_btn3.grid(row=2,column=3)



window.mainloop()