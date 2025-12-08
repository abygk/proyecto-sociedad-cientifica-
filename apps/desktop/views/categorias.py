"""
Vista de Categorías
"""
import tkinter as tk
from tkinter import ttk, messagebox
from controllers.categoria_controller import CategoriaController

class CategoriasView:
    def __init__(self, parent, color_primary, color_secondary, color_bg):
        self.parent = parent
        self.COLOR_PRIMARY = color_primary
        self.COLOR_SECONDARY = color_secondary
        self.COLOR_BG = color_bg
        
        self.categoria_controller = CategoriaController()
        
        self.crear_interfaz()
        self.cargar_categorias()
    
    def crear_interfaz(self):
        """Crea la interfaz de gestión de categorías"""
        # Título
        titulo = tk.Label(
            self.parent,
            text="Gestión de Categorías",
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
            text="➕ Agregar Categoría",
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
            bg="#0ba3b7",
            fg="white",
            cursor="hand2",
            command=self.cargar_categorias,
            padx=20,
            pady=10
        )
        btn_actualizar.pack(side=tk.LEFT, padx=5)
        
        # Frame de tabla
        tabla_frame = tk.Frame(self.parent, bg=self.COLOR_BG)
        tabla_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Scrollbar
        scroll_y = ttk.Scrollbar(tabla_frame, orient=tk.VERTICAL)
        
        # Tabla
        self.tabla = ttk.Treeview(
            tabla_frame,
            columns=("ID", "Nombre"),
            show="headings",
            yscrollcommand=scroll_y.set
        )
        
        scroll_y.config(command=self.tabla.yview)
        
        # Configurar columnas
        self.tabla.heading("ID", text="ID")
        self.tabla.heading("Nombre", text="Nombre de Categoría")
        
        self.tabla.column("ID", width=100, anchor="center")
        self.tabla.column("Nombre", width=400, anchor="w")
        
        # Posicionar tabla y scrollbar
        self.tabla.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Frame de acciones
        acciones_frame = tk.Frame(self.parent, bg=self.COLOR_BG)
        acciones_frame.pack(pady=10)
        
        btn_eliminar = tk.Button(
            acciones_frame,
            text="🗑️ Eliminar Seleccionada",
            font=("Arial", 12),
            bg="#ef448b",
            fg="white",
            cursor="hand2",
            command=self.eliminar_categoria,
            padx=20,
            pady=10
        )
        btn_eliminar.pack()
    
    def cargar_categorias(self):
        """Carga las categorías en la tabla"""
        # Limpiar tabla
        for item in self.tabla.get_children():
            self.tabla.delete(item)
        
        # Obtener categorías
        categorias = self.categoria_controller.listar_todos()
        
        # Insertar en tabla
        for cat in categorias:
            self.tabla.insert("", tk.END, values=(cat.id, cat.nombre))
    
    def mostrar_formulario_agregar(self):
        """Muestra el formulario para agregar una categoría"""
        ventana = tk.Toplevel(self.parent)
        ventana.title("Agregar Categoría")
        ventana.geometry("400x250")
        ventana.configure(bg="white")
        
        # Título
        titulo = tk.Label(
            ventana,
            text="Nueva Categoría",
            font=("Arial", 18, "bold"),
            bg="white",
            fg=self.COLOR_PRIMARY
        )
        titulo.pack(pady=30)
        
        # Campo de nombre
        label = tk.Label(
            ventana,
            text="Nombre de la Categoría:",
            font=("Arial", 12, "bold"),
            bg="white",
            fg=self.COLOR_PRIMARY
        )
        label.pack(pady=10)
        
        entry_nombre = tk.Entry(ventana, font=("Arial", 12), width=30)
        entry_nombre.pack(pady=10)
        entry_nombre.focus()
        
        # Botón guardar
        def guardar():
            nombre = entry_nombre.get()
            exito, mensaje = self.categoria_controller.registrar(nombre)
            
            if exito:
                messagebox.showinfo("Éxito", mensaje)
                ventana.destroy()
                self.cargar_categorias()
            else:
                messagebox.showerror("Error", mensaje)
        
        btn_guardar = tk.Button(
            ventana,
            text="💾 Guardar",
            font=("Arial", 12, "bold"),
            bg=self.COLOR_SECONDARY,
            fg="white",
            cursor="hand2",
            command=guardar,
            padx=30,
            pady=10
        )
        btn_guardar.pack(pady=20)
        
        # Permitir guardar con Enter
        entry_nombre.bind("<Return>", lambda e: guardar())
    
    def eliminar_categoria(self):
        """Elimina la categoría seleccionada"""
        seleccion = self.tabla.selection()
        
        if not seleccion:
            messagebox.showwarning("Advertencia", "Debe seleccionar una categoría")
            return
        
        item = self.tabla.item(seleccion[0])
        id_categoria = item["values"][0]
        nombre = item["values"][1]
        
        confirmacion = messagebox.askyesno(
            "Confirmar",
            f"¿Está seguro de eliminar la categoría '{nombre}'?\n\n" +
            "Nota: No se puede eliminar si tiene cursos asociados."
        )
        
        if confirmacion:
            exito, mensaje = self.categoria_controller.eliminar(id_categoria)
            
            if exito:
                messagebox.showinfo("Éxito", mensaje)
                self.cargar_categorias()
            else:
                messagebox.showerror("Error", mensaje)