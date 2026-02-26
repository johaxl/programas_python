import tkinter as tk
#Ventana 
ventana = tk.Tk()
ventana.title("configure method")
ventana.geometry('300x200')

ventana.configure(bg ='#49A')
ventana.title("Gotitas del Saber")
#etiquetas widgets del formulario
tk.Label(ventana, text = "Gotitas de Saber").grid(row = 0, column = 1)
tema = tk.Entry(ventana)
tk.Label(ventana, text = "Nombre:").grid(row = 1, column = 0)
nombre = tk.Entry(ventana)
nombre.grid(row = 1, column = 1)
tk.Label(ventana, text = "Edad:").grid(row = 2, column = 0)
edad = tk.Entry(ventana)
edad.grid(row = 2, column = 1)
tk.Label(ventana, text = "correo:").grid(row = 4, column = 0)
correo = tk.Entry(ventana)
correo.grid(row = 4, column = 1)
#funcion para el boton
def enviar1 ():
    print("\n\tNombre:",nombre.get())
    print("\n\tEdad:",edad.get())
    print("\n\tCorreo:",correo.get())


#boton
enviar = tk.Button(ventana, text = "Enviar", command = enviar1)
enviar.grid(row = 6, column = 0, columnspan = 2)
#mostrar todas las ventans
ventana.mainloop()

