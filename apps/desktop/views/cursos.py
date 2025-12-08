"""
Vista de Cursos
"""
import tkinter as tk
from tkinter import ttk, messagebox
from controllers.curso_controller import CursoController
from controllers.categoria_controller import CategoriaController
from utils.helpers import formatear_fecha

class CursosView:
    def __init__(self, parent, color_primary, color_secondary, color_bg):
        self.parent = parent
        self.COLOR_PRIMARY = color_primary
        self.COLOR_SECONDARY = color_secondary
        self.COLOR_BG = color_bg
        
        self.curso_controller = CursoController()
        self.categoria_controller = CategoriaController()
        
        self.crear_interfaz()
        self.cargar_cursos()
    
    def crear_interfaz(self):
        """Crea la interfaz de gestión de cursos"""
        # Título
        titulo = tk.Label(
            self.parent,
            text="Gestión de Cursos",
            font=("Arial", 24, "bold"),
            bg=self.COLOR_BG,
            fg=self.COLOR_PRIMARY
        )
        titulo.pack(pady=20)
        
        # Frame de botones
        btn_frame = tk.Frame(self.parent, bg=self.COLOR_BG)
        btn_frame.pack(pady=10)
        
        btn_agregar = tk.Button(
            btn_frame,
            text="➕ Agregar Curso",
            font=("Arial", 12),
            bg=self.COLOR_SECONDARY,
            fg="white",
            cursor="hand2",
            command=self.mostrar_formulario_agregar,
            padx=20,
            pady=10
        )
        btn_agregar.pack(side=tk.LEFT, padx=5)
        
        btn_actualizar = tk.Button(
            btn_frame,
            text="🔄 Actualizar",
            font=("Arial", 12),
            bg="#10abb9",
            fg="white",
            cursor="hand2",
            command=self.cargar_cursos,
            padx=20,
            pady=10
        )
        btn_actualizar.pack(side=tk.LEFT, padx=5)
        
        # Frame de tabla
        tabla_frame = tk.Frame(self.parent, bg=self.COLOR_BG)
        tabla_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Scrollbars
        scroll_y = ttk.Scrollbar(tabla_frame, orient=tk.VERTICAL)
        scroll_x = ttk.Scrollbar(tabla_frame, orient=tk.HORIZONTAL)
        
        # Tabla
        self.tabla = ttk.Treeview(
            tabla_frame,
            columns=("ID", "Título", "Categoría", "Fecha Inicio", "Fecha Fin", "Instructor"),
            show="headings",
            yscrollcommand=scroll_y.set,
            xscrollcommand=scroll_x.set
        )
        
        scroll_y.config(command=self.tabla.yview)
        scroll_x.config(command=self.tabla.xview)
        
        # Configurar columnas
        self.tabla.heading("ID", text="ID")
        self.tabla.heading("Título", text="Título")
        self.tabla.heading("Categoría", text="Categoría")
        self.tabla.heading("Fecha Inicio", text="Fecha Inicio")
        self.tabla.heading("Fecha Fin", text="Fecha Fin")
        self.tabla.heading("Instructor", text="Instructor")
        
        self.tabla.column("ID", width=50, anchor="center")
        self.tabla.column("Título", width=200, anchor="w")
        self.tabla.column("Categoría", width=150, anchor="w")
        self.tabla.column("Fecha Inicio", width=100, anchor="center")
        self.tabla.column("Fecha Fin", width=100, anchor="center")
        self.tabla.column("Instructor", width=150, anchor="w")
        
        # Posicionar tabla y scrollbars
        self.tabla.grid(row=0, column=0, sticky="nsew")
        scroll_y.grid(row=0, column=1, sticky="ns")
        scroll_x.grid(row=1, column=0, sticky="ew")
        
        tabla_frame.grid_rowconfigure(0, weight=1)
        tabla_frame.grid_columnconfigure(0, weight=1)
        
        # Frame de acciones
        acciones_frame = tk.Frame(self.parent, bg=self.COLOR_BG)
        acciones_frame.pack(pady=10)
        
        btn_eliminar = tk.Button(
            acciones_frame,
            text="🗑️ Eliminar Seleccionado",
            font=("Arial", 12),
            bg="#ef4475",
            fg="white",
            cursor="hand2",
            command=self.eliminar_curso,
            padx=20,
            pady=10
        )
        btn_eliminar.pack()
    
    def cargar_cursos(self):
        """Carga los cursos en la tabla"""
        # Limpiar tabla
        for item in self.tabla.get_children():
            self.tabla.delete(item)
        
        # Obtener cursos
        cursos = self.curso_controller.listar_todos()
        
        # Insertar en tabla
        for curso in cursos:
            self.tabla.insert("", tk.END, values=(
                curso.id,
                curso.titulo,
                curso.categoria_nombre if curso.categoria_nombre else "Sin categoría",
                formatear_fecha(curso.fecha_inicio),
                formatear_fecha(curso.fecha_fin),
                curso.instructor
            ))
    
    def mostrar_formulario_agregar(self):
        """Muestra el formulario para agregar un curso"""
        ventana = tk.Toplevel(self.parent)
        ventana.title("Agregar Curso")
        ventana.geometry("500x600")
        ventana.configure(bg="white")
        
        # Título
        titulo = tk.Label(
            ventana,
            text="Nuevo Curso",
            font=("Arial", 18, "bold"),
            bg="white",
            fg=self.COLOR_PRIMARY
        )
        titulo.pack(pady=20)
        
        # Frame del formulario
        form_frame = tk.Frame(ventana, bg="white")
        form_frame.pack(padx=40, pady=10, fill=tk.BOTH, expand=True)
        
        # Campos
        campos = [
            ("Título:", "titulo"),
            ("Descripción:", "descripcion"),
            ("Fecha Inicio (YYYY-MM-DD):", "fecha_inicio"),
            ("Fecha Fin (YYYY-MM-DD):", "fecha_fin"),
            ("Instructor:", "instructor"),
        ]
        
        entries = {}
        
        for i, (label_text, key) in enumerate(campos):
            label = tk.Label(
                form_frame,
                text=label_text,
                font=("Arial", 11, "bold"),
                bg="white",
                fg=self.COLOR_PRIMARY
            )
            label.grid(row=i, column=0, sticky="w", pady=10)
            
            entry = tk.Entry(form_frame, font=("Arial", 11), width=30)
            entry.grid(row=i, column=1, pady=10, padx=10)
            entries[key] = entry
        
        # Combobox de categorías
        label_cat = tk.Label(
            form_frame,
            text="Categoría:",
            font=("Arial", 11, "bold"),
            bg="white",
            fg=self.COLOR_PRIMARY
        )
        label_cat.grid(row=len(campos), column=0, sticky="w", pady=10)
        
        # Obtener categorías
        categorias = self.categoria_controller.listar_todos()
        cat_nombres = [f"{cat.id} - {cat.nombre}" for cat in categorias]
        
        combo_categoria = ttk.Combobox(
            form_frame,
            values=cat_nombres,
            font=("Arial", 11),
            width=28,
            state="readonly"
        )
        combo_categoria.grid(row=len(campos), column=1, pady=10, padx=10)
        if cat_nombres:
            combo_categoria.current(0)
        
        # Botón guardar
        def guardar():
            titulo = entries["titulo"].get()
            descripcion = entries["descripcion"].get()
            fecha_inicio = entries["fecha_inicio"].get()
            fecha_fin = entries["fecha_fin"].get()
            instructor = entries["instructor"].get()
            
            # Obtener ID de categoría
            cat_seleccionada = combo_categoria.get()
            if cat_seleccionada:
                categoria_id = int(cat_seleccionada.split(" - ")[0])
            else:
                messagebox.showerror("Error", "Debe seleccionar una categoría")
                return
            
            exito, mensaje = self.curso_controller.registrar(
                titulo, descripcion, categoria_id, fecha_inicio, fecha_fin, instructor
            )
            
            if exito:
                messagebox.showinfo("Éxito", mensaje)
                ventana.destroy()
                self.cargar_cursos()
            else:
                messagebox.showerror("Error", mensaje)
        
        btn_guardar = tk.Button(
            ventana,
            text="💾 Guardar Curso",
            font=("Arial", 12, "bold"),
            bg=self.COLOR_SECONDARY,
            fg="white",
            cursor="hand2",
            command=guardar,
            padx=30,
            pady=10
        )
        btn_guardar.pack(pady=20)
    
    def eliminar_curso(self):
        """Elimina el curso seleccionado"""
        seleccion = self.tabla.selection()
        
        if not seleccion:
            messagebox.showwarning("Advertencia", "Debe seleccionar un curso")
            return
        
        item = self.tabla.item(seleccion[0])
        id_curso = item["values"][0]
        titulo = item["values"][1]
        
        confirmacion = messagebox.askyesno(
            "Confirmar",
            f"¿Está seguro de eliminar el curso '{titulo}'?"
        )
        
        if confirmacion:
            exito, mensaje = self.curso_controller.eliminar(id_curso)
            
            if exito:
                messagebox.showinfo("Éxito", mensaje)
                self.cargar_cursos()
            else:
                messagebox.showerror("Error", mensaje)