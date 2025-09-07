import tkinter as tk
from tkinter import messagebox

# QUE PUTA MADRE PASA CON LOS DEF

def limpiar_campos():
    tbName.delete(0,tk.END)
    tbApellidos.delete(0,tk.END)
    tbAge.delete(0,tk.END)
    tbEsta.delete(0,tk.END)
    tbTel.delete(0,tk.END)
    var_gen.set(0)

def borrar_fun():
    limpiar_campos()

def guardar_val():
    name = tbName.get()
    apellido = tbApellidos.get()
    age = tbAge.get()
    estatura = tbEsta.get()
    tele = tbTel.get()
    gen =""

    if var_gen.get()==1:
        gen = "Hombre"
    elif var_gen.get()==2:
        gen = "Mujer"
    datos = "Nombre: " + name + "\n"+ "Apellido: "+apellido+"\n"+"Edad: "+age+"Anos\n" + "Estatura: " + estatura + "\n"+"Telefono: " + tele
    with open("C:\\Users\\Lesci\\Downloads\\040925Datos.txt", "a") as archivo:
        archivo.write(datos+"\n\n")
    messagebox.showinfo("Informacion", "Datos guardados con exito: \n\n" + datos)
    limpiar_campos()

ventana = tk.Tk()
ventana.geometry("520x500")
ventana.title("Formulario de registro")
var_gen = tk.IntVar()

lbName = tk.Label(ventana, text="Nombre: ")
lbName.pack()
tbName = tk.Entry()
tbName.pack()

lbApellidos = tk.Label(ventana, text = "Apellidos: ")
lbApellidos.pack()
tbApellidos = tk.Entry()
tbApellidos.pack()

lbTel = tk.Label(ventana, text = "Telefono: ")
lbTel.pack()
tbTel = tk.Entry()
tbTel.pack()

lbAge = tk.Label(ventana, text="Edad: ")
lbAge.pack()
tbAge = tk.Entry()
tbAge.pack()

lbEsta = tk.Label(ventana, text = "Estatura: ")
lbEsta.pack()
tbEsta = tk.Entry()
tbEsta.pack()
lbGen = tk.Label(ventana, text="Sexo")
lbGen.pack
rbMan = tk.Radiobutton(ventana, text = "Hombre", variable=var_gen, value=1)
rbMan.pack()
rbWom = tk.Radiobutton(ventana, text = "Mujer", variable=var_gen, value=2)
rbWom.pack()

btnErase = tk.Button(ventana, text="Borrar", command=borrar_fun)
btnErase.pack()
btnSave = tk.Button(ventana, text="guardar", command=guardar_val)
btnSave.pack()

ventana.mainloop()