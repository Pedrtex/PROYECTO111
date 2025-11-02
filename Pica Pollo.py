from tkinter import *

ventanaP = Tk()
ventanaP.title("PICA POLLO")
ventanaP.minsize(width=300, height=400)
ventanaP.configure(padx=35, pady=35)

# Etiqueta principal
etiqueta = Label(text="TU PICA POLLO EN LA CASA", font=("Times New Roman", 18))
etiqueta.grid(column=0, row=0)

# Etiqueta y campo de texto para "Escribe tu pica pollo"
etiqueta = Label(text="Escribe tu pica pollo", font=("Times New Roman", 14))
etiqueta.grid(column=0, row=1)

espacio_texto1 = Entry(width=20, font=("Times New Roman", 14))
espacio_texto1.grid(column=0, row=2)

# Etiqueta y campo de texto para "Escribe tu id pariguayo"
etiqueta = Label(text="Escribe tu id pariguayo", font=("Times New Roman", 14))
etiqueta.grid(column=0, row=3)

espacio_texto2 = Entry(width=20, font=("Times New Roman", 14))
espacio_texto2.grid(column=0, row=4)

# Función que se ejecuta al hacer clic en el botón
def button_click():
    print("¡Has sido hackeado!")

# Crear el botón
boton = Button(ventanaP, text="LISTO", command=button_click, font=("Times New Roman", 14))
boton.grid(column=0, row=8)

# Mantener la ventana abierta
ventanaP.mainloop()