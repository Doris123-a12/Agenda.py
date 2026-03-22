import tkinter as tk
from tkinter import ttk, messagebox

# ------------------ FUNCIONES ------------------

def agregar_evento():
    fecha = entry_fecha.get()
    hora = entry_hora.get()
    descripcion = entry_descripcion.get()

    if fecha == "" or hora == "" or descripcion == "":
        messagebox.showwarning("Error", "Todos los campos son obligatorios")
        return

    tree.insert("", "end", values=(fecha, hora, descripcion))

    # Limpiar campos
    entry_fecha.delete(0, tk.END)
    entry_hora.delete(0, tk.END)
    entry_descripcion.delete(0, tk.END)


def eliminar_evento():
    seleccion = tree.selection()

    if not seleccion:
        messagebox.showwarning("Error", "Seleccione un evento")
        return

    confirmar = messagebox.askyesno("Confirmar", "¿Eliminar evento seleccionado?")

    if confirmar:
        for item in seleccion:
            tree.delete(item)


def salir():
    ventana.quit()


# ------------------ VENTANA PRINCIPAL ------------------

ventana = tk.Tk()
ventana.title("Agenda Personal")
ventana.geometry("600x400")

# ------------------ FRAME LISTA ------------------

frame_lista = tk.Frame(ventana)
frame_lista.pack(pady=10)

tree = ttk.Treeview(frame_lista, columns=("Fecha", "Hora", "Descripción"), show="headings")

tree.heading("Fecha", text="Fecha")
tree.heading("Hora", text="Hora")
tree.heading("Descripción", text="Descripción")

tree.pack()

# ------------------ FRAME ENTRADA ------------------

frame_entrada = tk.Frame(ventana)
frame_entrada.pack(pady=10)

tk.Label(frame_entrada, text="Fecha (dd/mm/aaaa):").grid(row=0, column=0)
entry_fecha = tk.Entry(frame_entrada)
entry_fecha.grid(row=0, column=1)

tk.Label(frame_entrada, text="Hora (hh:mm):").grid(row=1, column=0)
entry_hora = tk.Entry(frame_entrada)
entry_hora.grid(row=1, column=1)

tk.Label(frame_entrada, text="Descripción:").grid(row=2, column=0)
entry_descripcion = tk.Entry(frame_entrada)
entry_descripcion.grid(row=2, column=1)

# ------------------ FRAME BOTONES ------------------

frame_botones = tk.Frame(ventana)
frame_botones.pack(pady=10)

btn_agregar = tk.Button(frame_botones, text="Agregar Evento", command=agregar_evento)
btn_agregar.grid(row=0, column=0, padx=5)

btn_eliminar = tk.Button(frame_botones, text="Eliminar Evento", command=eliminar_evento)
btn_eliminar.grid(row=0, column=1, padx=5)

btn_salir = tk.Button(frame_botones, text="Salir", command=salir)
btn_salir.grid(row=0, column=2, padx=5)

# ------------------ EJECUTAR ------------------

ventana.mainloop()

