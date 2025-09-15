import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
import contador  

# ------------------ FUNCIONES ------------------

def ejecutar():
    directorio = filedialog.askdirectory()
    if not directorio:
        messagebox.showerror("Error", "No seleccionaste ningún directorio")
        return

    # Extensiones
    extensiones = [e.strip() for e in entry_ext.get().split(",") if e.strip().startswith(".")]

    # Comentarios de una línea
    single_comments = [c.strip() for c in entry_single.get().split(",") if c.strip()]

    # Comentarios multilínea
    multi_comments = []
    for pair in entry_multi.get().split(";"):
        parts = [p.strip() for p in pair.split(",")]
        if len(parts) == 2:
            multi_comments.append((parts[0], parts[1]))

    # Directorios a ignorar
    ignore_dirs = [d.strip() for d in entry_ignore.get().split(",") if d.strip()]

    if not extensiones:
        messagebox.showerror("Error", "Debes ingresar al menos una extensión válida")
        return

    # Llamada al módulo de conteo
    contador.COMENTARIOS = single_comments
    contador.COMENTARIOS_MULTILINEA = multi_comments
    contador.EXTENSIONES = extensiones
    contador.IGNORAR_DIRECTORIOS = ignore_dirs

    # Suponiendo que tu función contador_lineas_directorio acepte ignore_dirs como parámetro opcional
    codigo, comentarios, vacias = contador.contador_lineas_directorio(directorio)
    total = codigo + comentarios + vacias

    # Mostrar resultados
    text_result.config(state="normal")
    text_result.delete(1.0, tk.END)
    text_result.insert(tk.END, f"📊 RESULTADOS\n")
    text_result.insert(tk.END, f"Código: {codigo}\n")
    text_result.insert(tk.END, f"Comentarios: {comentarios}\n")
    text_result.insert(tk.END, f"Vacías: {vacias}\n")
    text_result.insert(tk.END, f"Total: {total}\n")
    text_result.config(state="disabled")

# ------------------ INTERFAZ ------------------

root = tk.Tk()
root.title("Programa contador de líneas para proyectos de Software")
root.resizable(False, False)
root.configure(bg="#eaeaea")

# ----------------- Panel blanco -----------------
panel = tk.Frame(root, bg="white", padx=20, pady=20)
panel.pack(padx=30, pady=20, fill="x")

# Fuentes
font_title = ("Segoe UI", 14, "bold")
font_institute = ("Segoe UI", 9)
font_author = ("Segoe UI", 11, "bold")

# Título del programa
tk.Label(panel, text="Contador de líneas para proyectos de Software", font=font_title, bg="white").grid(row=0, column=0, columnspan=2, pady=(0,10))

# Datos del instituto y curso
institute_info = [
    "Instituto Tecnológico Superior Progreso",
    "Ingeniería en Sistemas Computacionales",
    "Séptimo semestre - Curso 2025B"
]
for i, text in enumerate(institute_info):
    tk.Label(panel, text=text, font=font_institute, bg="white", fg="gray").grid(row=1+i, column=0, columnspan=2, sticky="w")

# Autores
authors = [
    "Eduardo Escalante Pacheco",
    "Carlos Eduardo Bojórquez Ruiz"
]
for i, author in enumerate(authors):
    tk.Label(panel, text=author, font=font_author, bg="white").grid(row=4+i, column=0, columnspan=2, sticky="w")

current_row = 4 + len(authors)

# ----------------- Campos (afuera del panel) -----------------
frame_inputs = tk.Frame(root, padx=20, pady=10, bg="#eaeaea")
frame_inputs.pack(fill="both", expand=True)

font_label = ("Segoe UI", 11)
font_entry = ("Segoe UI", 11)
font_note = ("Segoe UI", 9)
font_result = ("Consolas", 12)

# Extensiones
tk.Label(frame_inputs, text="Extensiones (.py,.c,.cpp):", font=font_label, bg="#eaeaea").grid(row=0, column=0, sticky="w")
entry_ext = tk.Entry(frame_inputs, font=font_entry, width=30, relief="solid", bd=1)
entry_ext.grid(row=0, column=1, pady=2)
entry_ext.insert(0, ".py,.html,.css,.cs,.js")
tk.Label(frame_inputs, text="Sepáralas con coma y usa el punto", font=font_note, fg="#ff0000", bg="#eaeaea").grid(row=1, column=1, sticky="w")

# Comentarios de una línea
tk.Label(frame_inputs, text="Comentarios una línea (#,//):", font=font_label, bg="#eaeaea").grid(row=2, column=0, sticky="w")
entry_single = tk.Entry(frame_inputs, font=font_entry, width=30, relief="solid", bd=1)
entry_single.grid(row=2, column=1, pady=2)
entry_single.insert(0, "//,#")
tk.Label(frame_inputs, text="Separados por coma: # para Python, // para C/Java", font=font_note, fg="#ff0000", bg="#eaeaea").grid(row=3, column=1, sticky="w")

# Comentarios multilínea
tk.Label(frame_inputs, text='Comentarios multilínea (/*,*/; """ ,"""):', font=font_label, bg="#eaeaea").grid(row=4, column=0, sticky="w")
entry_multi = tk.Entry(frame_inputs, font=font_entry, width=30, relief="solid", bd=1)
entry_multi.grid(row=4, column=1, pady=2)
entry_multi.insert(0, "/*,*/")
tk.Label(frame_inputs, text="Pares inicio,fin; separados por ; para distintos tipos", font=font_note, fg="#ff0000", bg="#eaeaea").grid(row=5, column=1, sticky="w")

# Directorios a ignorar
tk.Label(frame_inputs, text="Directorios a ignorar:", font=font_label, bg="#eaeaea").grid(row=6, column=0, sticky="w")
entry_ignore = tk.Entry(frame_inputs, font=font_entry, width=30, relief="solid", bd=1)
entry_ignore.grid(row=6, column=1, pady=2)
entry_ignore.insert(0, "venv,__pycache__,.git,.venv,.env,env,_build,logs,respaldos")
tk.Label(frame_inputs, text="Separados por coma, p.ej. venv,__pycache__", font=font_note, fg="#ff0000", bg="#eaeaea").grid(row=7, column=1, sticky="w")

# ----------------- Botón -----------------
def on_enter(e):
    btn.config(bg="#45a049")
def on_leave(e):
    btn.config(bg="#4CAF50")

btn = tk.Button(frame_inputs, text="Iniciar conteo", font=("Segoe UI", 12, "bold"),
                bg="#4CAF50", fg="white", relief="flat", padx=12, pady=6,
                activebackground="#45a049", activeforeground="white",
                cursor="hand2", command=ejecutar)
btn.grid(row=8, column=0, columnspan=2, pady=12, sticky="we")
btn.bind("<Enter>", on_enter)
btn.bind("<Leave>", on_leave)

# ----------------- Resultados -----------------
text_result = scrolledtext.ScrolledText(frame_inputs, width=50, height=5, font=font_result, relief="solid", bd=1)
text_result.grid(row=9, column=0, columnspan=2, pady=5)
text_result.config(state="disabled")

root.mainloop()
