import tkinter as tk

# Crear la ventana principal
ventana = tk.Tk()
ventana.title("Conversion System")
ventana.geometry("450x250")  # Tamaño ideal para el texto

# Configurar el fondo de la ventana en rosa bebé
ventana.config(bg="#FFD1DC")

# Crear el texto con tamaño mediano (fuente tamaño 16)
etiqueta = tk.Label(
    ventana, 
    text="Conversion metric system to labubus!", 
    font=("Arial", 16, "bold"), 
    bg="#FFD1DC",              # Fondo rosa para que no se vea un recuadro blanco
    fg="#4A4A4A"               # Color de letra gris oscuro para buen contraste
)

# Centrar el texto en la ventana dejando espacio arriba y abajo
etiqueta.pack(expand=True, pady=20)

# Mantener la ventana abierta
ventana.mainloop()
