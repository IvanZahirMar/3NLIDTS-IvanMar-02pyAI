import tkinter as tk
from tkinter import ttk, messagebox

# Función para registrar
def registrar():
    nombre = entry_nombre.get().strip()
    grado = combo_grado.get()
    grupo = combo_grupo.get()
    password = entry_pass.get()

    # Validaciones
    if not nombre:
        messagebox.showwarning("Falta informacion", "Por favor, ingresa el nombre.")
        return
    if not grado:
        messagebox.showwarning("Falta informacion", "Selecciona el grado.")
        return
    if not grupo:
        messagebox.showwarning("Falta informacion", "Selecciona el grupo.")
        return
    if password != "12345":
        messagebox.showerror("Acceso denegado", "Contrasena incorrecta.")
        return

    # Éxito
    messagebox.showinfo("Exito", f"Registro exitoso:\n\nNombre: {nombre}\nGrado: {grado}\nGrupo: {grupo}")
    limpiar()

# Función para limpiar
def limpiar():
    entry_nombre.delete(0, tk.END)
    combo_grado.set("")
    combo_grupo.set("")
    entry_pass.delete(0, tk.END)

# Ventana principal
root = tk.Tk()
root.title("Registro Escolar")
root.geometry("400x280")
root.resizable(False, False)

# Etiquetas y entradas
tk.Label(root, text="Registro de Alumno", font=("Segoe UI", 14, "bold")).pack(pady=10)

frame = tk.Frame(root)
frame.pack(pady=5)

tk.Label(frame, text="Nombre:", anchor="w", width=10).grid(row=0, column=0, padx=5, pady=5)
entry_nombre = tk.Entry(frame, width=25)
entry_nombre.grid(row=0, column=1)

tk.Label(frame, text="Grado:", anchor="w", width=10).grid(row=1, column=0, padx=5, pady=5)
combo_grado = ttk.Combobox(frame, values=["1", "2", "3", "4", "5", "6","7","8","9"], state="readonly", width=22)
combo_grado.grid(row=1, column=1)

tk.Label(frame, text="Grupo:", anchor="w", width=10).grid(row=2, column=0, padx=5, pady=5)
combo_grupo = ttk.Combobox(frame, values=["M", "N", "O"], state="readonly", width=22)
combo_grupo.grid(row=2, column=1)

tk.Label(frame, text="Contrasena:", anchor="w", width=10).grid(row=3, column=0, padx=5, pady=5)
entry_pass = tk.Entry(frame, show="*", width=25)
entry_pass.grid(row=3, column=1)

# Botones
btn_frame = tk.Frame(root)
btn_frame.pack(pady=15)

btn_registrar = tk.Button(btn_frame, text="Registrar", width=12, command=registrar)
btn_registrar.grid(row=0, column=0, padx=10)

btn_limpiar = tk.Button(btn_frame, text="Limpiar", width=12, command=limpiar)
btn_limpiar.grid(row=0, column=1, padx=10)

root.mainloop()

