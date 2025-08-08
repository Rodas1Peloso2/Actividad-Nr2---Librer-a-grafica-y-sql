from tkinter import *
from tkinter import messagebox

import sqlite3

conn=sqlite3.connect("martes5de8.db")
cursor= conn.cursor()

ventana = Tk()
ventana.title = ("Ejercicio completo con tkinter| Alumnas : Maca, Lu, Tiz ")
ventana.geometry("400x400")
ventana.config(bd=25)
numero1 = StringVar()
numero2 = StringVar()
numero3 = StringVar()
resultado = StringVar()
numero1.set("")
numero2.set("")
numero3.set("")

def guardar_en_base():    
    try:        
        cursor.execute("INSERT INTO operaciones (resultado) VALUES (?)",(resultado.get(),))        
        conn.commit()    
    except:        
        messagebox.showerror ("Error", "No se pudo guardar el resultado en la base de datos.")
        

def sumar():
    try:
        resultado.set(float(numero1.get()) + float(numero2.get()) + float(numero3.get()))
        guardar_en_base()
        mostrarResultado()
    except:
        messagebox.showerror("Error", "Introduce bien los datos")
        numero1.set("")
        numero2.set("")
        numero3.set("")


def restar():
    try:
       resultado.set(float(numero1.get()) - float(numero2.get()) - float(numero3.get()))
       guardar_en_base()
       mostrarResultado()
    except:
        messagebox.showerror("Error", "Introduce bien los datos")
numero1.set("")
numero2.set("")
numero3.set("")

def multiplicar():
    try:
        resultado.set(float(numero1.get()) * float(numero2.get()) * float(numero3.get()))
        guardar_en_base()
        mostrarResultado()
    except:
        messagebox.showerror("Error", "Introduce bien los datos")
numero1.set("")
numero2.set("")
numero3.set("")

def dividir():
    try:
        resultado.set(float(numero1.get()) / float(numero2.get()) / float(numero3.get()))
        guardar_en_base()
        mostrarResultado()
    except:
        messagebox.showerror("Error", "Introduce bien los datos")
numero1.set("")
numero2.set("")
numero3.set("")

def mostrarResultado():
    messagebox.showinfo("Resultado", f"El resultado de la operación es:{resultado.get()}")


marco = Frame(ventana, width=250, height=200)
marco.config(
padx=15,
pady=15,
bd=5,
relief=SOLID
)
marco.pack(side=TOP, anchor=CENTER)
marco.pack_propagate(False)


Label(marco, text="Primer número: ").pack()
Entry(marco, textvariable=numero1, justify="center").pack()
Label(marco, text="Segundo número: ").pack()
Entry(marco, textvariable=numero2,justify="center").pack()
Label(marco, text="Tercer número: ").pack()
Entry(marco, textvariable=numero3,justify="center").pack()
Label(marco, text="").pack()

Button(marco, text="Sumar", command=sumar).pack(side="left", fill=X, expand=YES)
Button(marco, text="Restar", command=restar).pack(side="left", fill=X, expand=YES)
Button(marco, text="Multiplicar", command=multiplicar).pack(side="left", fill=X, expand=YES)
Button(marco, text="Dividir", command=dividir).pack(side="left", fill=X, expand=YES)
Label(marco, text="").pack()

ventana.mainloop()

conn.close()