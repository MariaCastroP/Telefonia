import tkinter as tk
from tkinter import messagebox
from datetime import datetime

COSTO_MINUTO = 0.65

def calcular_y_guardar():
    compania = entry_compania.get()
    telefono = entry_telefono.get()
    monto = entry_monto.get()

    # Validaciones
    if not compania or not telefono or not monto:
        messagebox.showerror("Error", "Todos los campos son obligatorios")
        return

    if not telefono.isdigit() or len(telefono) != 10:
        messagebox.showerror("Error", "El número debe tener 10 dígitos")
        return

    try:
        monto = float(monto)
    except ValueError:
        messagebox.showerror("Error", "Monto inválido")
        return

    minutos = monto / COSTO_MINUTO
    fecha_hora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    label_minutos.config(text=f"Minutos Recargados: {minutos:.2f}")

    # Guardar en archivo .dat
    with open("recargas.dat", "a") as archivo:
        archivo.write(
            f"{fecha_hora}|{compania}|{telefono}|{monto:.2f}|{minutos:.2f}\n"
        )

    messagebox.showinfo("Éxito", "Recarga guardada correctamente")
    limpiar_campos()

def limpiar_campos():
    entry_compania.delete(0, tk.END)
    entry_telefono.delete(0, tk.END)
    entry_monto.delete(0, tk.END)

# Ventana principal
ventana = tk.Tk()
ventana.title("Recarga de Crédito")
ventana.geometry("400x350")

# Instrucciones
tk.Label(
    ventana,
    text="Formulario de Recarga de Crédito\nCosto por minuto: $0.65",
    font=("Arial", 11),
    fg="blue"
).pack(pady=10)

# Compañía
tk.Label(ventana, text="Compañía:").pack()
entry_compania = tk.Entry(ventana, width=30)
entry_compania.pack()

# Teléfono
tk.Label(ventana, text="Número Telefónico (10 dígitos):").pack()
entry_telefono = tk.Entry(ventana, width=30)
entry_telefono.pack()

# Monto
tk.Label(ventana, text="Monto a Recargar ($):").pack()
entry_monto = tk.Entry(ventana, width=30)
entry_monto.pack()

# Botón
tk.Button(
    ventana,
    text="Calcular y Guardar",
    command=calcular_y_guardar,
    bg="green",
    fg="white"
).pack(pady=15)

# Minutos recargados
label_minutos = tk.Label(
    ventana,
    text="Minutos Recargados: 0.00",
    font=("Arial", 12)
)
label_minutos.pack()

ventana.mainloop()
