import tkinter as tk

root=tk.Tk()
root.geometry("450x250")
root.config(bg="lightblue")
root.title("MY FIRST PROJECT")
lbl=tk.Label(root,text="Electricity Bill Calculator".upper(),font=("Arial",15,"bold"),bg="lightblue")
lbl.grid(row=0,column=0,columnspan=2,padx=25,pady=15)

lbl_p = tk.Label(root,text="Enter previous consumed units : ",font=("Verdana",11),bg="lightblue")
lbl_p.grid(row=1,column=0,padx=10,pady=5)

entry_p=tk.Entry(root,bg="lightgrey")
entry_p.grid(row=1,column=1,padx=5,pady=5)

lbl_t=tk.Label(root,text="Enter total consumed units : ",font=("Verdana",11),bg="lightblue")
lbl_t.grid(row=2,column=0,padx=5,pady=5)

entry_t=tk.Entry(root,bg="lightgrey")
entry_t.grid(row=2,column=1,padx=5,pady=5)

lbl_r=tk.Label(root,text="",font=("Arial",11,"bold"),bg="lightblue")
lbl_r.grid(row=4,column=0,columnspan=2,pady=10)

def calc_units_cons(prev,tot):
    if(prev>tot):
        lbl_r.config(text="INVALID METER READING",fg="red")
        return
    curr_units_cons=tot-prev
    bill=calc_eb(curr_units_cons)
    lbl_r.config(text=f"UNITS CONSUMED : {curr_units_cons}  |  BILL : Rs.{bill:.2f}",fg="green")

def calc_eb(x):
    if(x <= 100):
        return 0
    elif(x<=200):
        return (x-100)*2.25 +50
    elif(x<=400):
        return (100*2.25)+((x-200)*4.50) +100
    elif(x<=500):
        return (100*2.25)+(200*4.50)+((x-400)*6.00) +100
    elif(x<=600):
        return (100*2.25)+(200*4.50)+(100*6.00)+((x-500)*8.00) +150
    elif(x<=800):
        return (100*2.25)+(200*4.50)+(100*6.00)+(100*8.00)+((x-600)*9.00) +150
    elif(x<=1000):
        return (100*2.25)+(200*4.50)+(100*6.00)+(100*8.00)+(200*9.00)+((x-800)*10.00) +150
    else:
        return (100*2.25)+(200*4.50)+(100*6.00)+(100*8.00)+(200*9.00)+(200*10.00)+((x-1000)*11.00) +150



def get_input():
    try:
        prev = int(entry_p.get())
        tot=int(entry_t.get())
        calc_units_cons(prev,tot)
    except ValueError:
        lbl_r.config(text="invalid input".upper(),fg="red")
        
btn=tk.Button(root,text="CALCULATE",command=get_input,bg="lightpink",fg="black",activebackground="deeppink",activeforeground="white",relief="flat")
btn.grid(row=3,column=1,pady=15)

root.mainloop()

