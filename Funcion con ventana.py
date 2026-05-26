from tkinter import *

def calcular_area():
    base = float(entrada_base.get())
    altura = float(entrada_altura.get())
    area = (base * altura) / 2
    resultado.config(text="area: " + str(area))

contenedor = Tk()
contenedor.title("area de un triangulo")
contenedor.geometry("400x600")

Label(contenedor, text="base del triangulo").pack(pady=5)
entrada_base = Entry(contenedor)
entrada_base.pack()

Label(contenedor, text="alturatriangulo").pack(pady=5)
entrada_altura = Entry(contenedor)
entrada_altura.pack()

Button(contenedor, text="calcular area", command=calcular_area).pack(pady=15)

resultado = Label(contenedor, text="area= ")
resultado.pack()

contenedor.mainloop()