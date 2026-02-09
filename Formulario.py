import tkinter as tk

def mostrar_resultado():
    print("su maquina no se encuentra en el sistema")

ventana = tk.Tk()
ventana.title("formulario maquinas")
ventana.geometry("300x200")

etiqueta = tk.Label(ventana, text="caodigo de la maquina")
etiqueta.pack()

codigo_maquina = tk.Entry(ventana)
codigo_maquina.pack()


etiqueta = tk.Label(ventana, text="nombre maquina")
etiqueta.pack()

codigo_maquina = tk.Entry(ventana)
codigo_maquina.pack()


etiqueta = tk.Label(ventana, text="estado maquina")
etiqueta.pack()

codigo_maquina = tk.Entry(ventana)
codigo_maquina.pack()

boton = tk.Button(ventana, text="enviar formulario", command=mostrar_resultado)
boton.pack()
ventana.mainloop()