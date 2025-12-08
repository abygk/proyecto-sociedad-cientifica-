"""
Vista de Proyectos
"""
import tkinter as tk
from tkinter import ttk, messagebox
from controllers.proyecto_controller import ProyectoController
from controllers.usuario_controller import UsuarioController

class ProyectosView:
    def __init__(self, parent, color_primary, color_secondary, color_bg):
        self.parent = parent
        self.COLOR_PRIMARY = color_primary
        self.COLOR_SECONDARY = color_secondary
        self.COLOR_BG = color_bg
        
        self.proyecto_controller = ProyectoController()
        self.usuario_controller = UsuarioController()
        
        self.crear_interfaz()
        self.cargar_proyectos()
    
    def crear_interfaz(self):
        """Crea la interfaz de gestión de proyectos"""
        # Título
        titulo = tk.Label(
            self.parent,
            text="Gestión de Proyectos",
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
            text="➕ Agregar Proyecto",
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
            bg="#0cccda",
            fg="white",
            cursor="hand2",
            command=self.cargar_proyectos,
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
            columns=("ID", "Título", "Estado", "Responsable", "Creador"),
            show="headings",
            yscrollcommand=scroll_y.set,
            xscrollcommand=scroll_x.set
        )
        
        scroll_y.config(command=self.tabla.yview)
        scroll_x.config(command=self.tabla.xview)
        
        # Configurar columnas
        self.tabla.heading("ID", text="ID")
        self.tabla.heading("Título", text="Título")
        self.tabla.heading("Estado", text="Estado")
        self.tabla.heading("Responsable", text="Responsable")
        self.tabla.heading("Creador", text="Creado Por")
        
        self.tabla.column("ID", width=50, anchor="center")
        self.tabla.column("Título", width=250, anchor="w")
        self.tabla.column("Estado", width=120, anchor="center")
        self.tabla.column("Responsable", width=150, anchor="w")
        self.tabla.column("Creador", width=150, anchor="w")
        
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
            bg="#ef4483",
            fg="white",
            cursor="hand2",
            command=self.eliminar_proyecto,
            padx=20,
            pady=10
        )
        btn_eliminar.pack()
    
    def cargar_proyectos(self):
        """Carga los proyectos en la tabla"""
        # Limpiar tabla
        for item in self.tabla.get_children():
            self.tabla.delete(item)
        
        # Obtener proyectos
        proyectos = self.proyecto_controller.listar_todos()
        
        # Insertar en tabla
        for proyecto in proyectos:
            self.tabla.insert("", tk.END, values=(
                proyecto.id,
                proyecto.titulo,
                proyecto.estado.upper(),
                proyecto.responsable,
                proyecto.nombre_creador()
            ))
    
    def mostrar_formulario_agregar(self):
        """Muestra el formulario para agregar un proyecto"""
        ventana = tk.Toplevel(self.parent)
        ventana.title("Agregar Proyecto")
        ventana.geometry("500x550")
        ventana.configure(bg="white")
        
        # Título
        titulo = tk.Label(
            ventana,
            text="Nuevo Proyecto",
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
            ("Responsable:", "responsable"),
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
            
            if key == "descripcion":
                entry = tk.Text(form_frame, font=("Arial", 11), width=30, height=4)
            else:
                entry = tk.Entry(form_frame, font=("Arial", 11), width=30)
            
            entry.grid(row=i, column=1, pady=10, padx=10)
            entries[key] = entry
        
        # Combobox de estado
        label_estado = tk.Label(
            form_frame,
            text="Estado:",
            font=("Arial", 11, "bold"),
            bg="white",
            fg=self.COLOR_PRIMARY
        )
        label_estado.grid(row=len(campos), column=0, sticky="w", pady=10)
        
        combo_estado = ttk.Combobox(
            form_frame,
            values=["activo", "inactivo", "completado", "en pausa"],
            font=("Arial", 11),
            width=28,
            state="readonly"
        )
        combo_estado.grid(row=len(campos), column=1, pady=10, padx=10)
        combo_estado.current(0)
        
        # Combobox de usuarios
        label_usuario = tk.Label(
            form_frame,
            text="Creado Por:",
            font=("Arial", 11, "bold"),
            bg="white",
            fg=self.COLOR_PRIMARY
        )
        label_usuario.grid(row=len(campos)+1, column=0, sticky="w", pady=10)
        
        usuarios = self.usuario_controller.listar_todos()
        usuario_nombres = [f"{u.id} - {u.nombre_completo()}" for u in usuarios]
        
        combo_usuario = ttk.Combobox(
            form_frame,
            values=usuario_nombres,
            font=("Arial", 11),
            width=28,
            state="readonly"
        )
        combo_usuario.grid(row=len(campos)+1, column=1, pady=10, padx=10)
        if usuario_nombres:
            combo_usuario.current(0)
        
        # Botón guardar
        def guardar():
            titulo = entries["titulo"].get()
            
            if isinstance(entries["descripcion"], tk.Text):
                descripcion = entries["descripcion"].get("1.0", tk.END).strip()
            else:
                descripcion = entries["descripcion"].get()
            
            responsable = entries["responsable"].get()
            estado = combo_estado.get()
            
            # Obtener ID de usuario
            usuario_sel = combo_usuario.get()
            if usuario_sel:
                usuario_id = int(usuario_sel.split(" - ")[0])
            else:
                messagebox.showerror("Error", "Debe seleccionar un usuario")
                return
            
            exito, mensaje = self.proyecto_controller.registrar(
                titulo, descripcion, estado, responsable, usuario_id
            )
            
            if exito:
                messagebox.showinfo("Éxito", mensaje)
                ventana.destroy()
                self.cargar_proyectos()
            else:
                messagebox.showerror("Error", mensaje)
        
        btn_guardar = tk.Button(
            ventana,
            text="💾 Guardar Proyecto",
            font=("Arial", 12, "bold"),
            bg=self.COLOR_SECONDARY,
            fg="white",
            cursor="hand2",
            command=guardar,
            padx=30,
            pady=10
        )
        btn_guardar.pack(pady=20)
    
    def eliminar_proyecto(self):
        """Elimina el proyecto seleccionado"""
        seleccion = self.tabla.selection()
        
        if not seleccion:
            messagebox.showwarning("Advertencia", "Debe seleccionar un proyecto")
            return
        
        item = self.tabla.item(seleccion[0])
        id_proyecto = item["values"][0]
        titulo = item["values"][1]
        
        confirmacion = messagebox.askyesno(
            "Confirmar",
            f"¿Está seguro de eliminar el proyecto '{titulo}'?"
        )
        
        if confirmacion:
            exito, mensaje = self.proyecto_controller.eliminar(id_proyecto)
            
            if exito:
                messagebox.showinfo("Éxito", mensaje)
                self.cargar_proyectos()
            else:
                messagebox.showerror("Error", mensaje)