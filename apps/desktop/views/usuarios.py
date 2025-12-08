"""
Vista de Usuarios
"""
import tkinter as tk
from tkinter import ttk, messagebox
from controllers.usuario_controller import UsuarioController

class UsuariosView:
    def __init__(self, parent, color_primary, color_secondary, color_bg):
        self.parent = parent
        self.COLOR_PRIMARY = color_primary
        self.COLOR_SECONDARY = color_secondary
        self.COLOR_BG = color_bg
        
        self.usuario_controller = UsuarioController()
        
        self.crear_interfaz()
        self.cargar_usuarios()
    
    def crear_interfaz(self):
        """Crea la interfaz de gestión de usuarios"""
        # Título
        titulo = tk.Label(
            self.parent,
            text="Gestión de Usuarios",
            font=("Arial", 24, "bold"),
            bg=self.COLOR_BG,
            fg=self.COLOR_PRIMARY
        )
        titulo.pack(pady=20)
        
        # Frame de botones
        btn_frame = tk.Frame(self.parent, bg=self.COLOR_BG)
        btn_frame.pack(pady=10)
        
        btn_actualizar = tk.Button(
            btn_frame,
            text="🔄 Actualizar",
            font=("Arial", 12),
            bg="#10b9b6",
            fg="white",
            cursor="hand2",
            command=self.cargar_usuarios,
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
            columns=("ID", "Nombre", "Apellido", "Email"),
            show="headings",
            yscrollcommand=scroll_y.set,
            xscrollcommand=scroll_x.set
        )
        
        scroll_y.config(command=self.tabla.yview)
        scroll_x.config(command=self.tabla.xview)
        
        # Configurar columnas
        self.tabla.heading("ID", text="ID")
        self.tabla.heading("Nombre", text="Nombre")
        self.tabla.heading("Apellido", text="Apellido")
        self.tabla.heading("Email", text="Email")
        
        self.tabla.column("ID", width=80, anchor="center")
        self.tabla.column("Nombre", width=200, anchor="w")
        self.tabla.column("Apellido", width=200, anchor="w")
        self.tabla.column("Email", width=300, anchor="w")
        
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
            bg="#ef447a",
            fg="white",
            cursor="hand2",
            command=self.eliminar_usuario,
            padx=20,
            pady=10
        )
        btn_eliminar.pack()
    
    def cargar_usuarios(self):
        """Carga los usuarios en la tabla"""
        # Limpiar tabla
        for item in self.tabla.get_children():
            self.tabla.delete(item)
        
        # Obtener usuarios
        usuarios = self.usuario_controller.listar_todos()
        
        # Insertar en tabla
        for usuario in usuarios:
            self.tabla.insert("", tk.END, values=(
                usuario.id,
                usuario.nombre,
                usuario.apellido,
                usuario.email
            ))
    
    def eliminar_usuario(self):
        """Elimina el usuario seleccionado"""
        seleccion = self.tabla.selection()
        
        if not seleccion:
            messagebox.showwarning("Advertencia", "Debe seleccionar un usuario")
            return
        
        item = self.tabla.item(seleccion[0])
        id_usuario = item["values"][0]
        nombre = f"{item['values'][1]} {item['values'][2]}"
        
        confirmacion = messagebox.askyesno(
            "Confirmar",
            f"¿Está seguro de eliminar el usuario '{nombre}'?\n\n" +
            "Nota: Esto puede afectar proyectos asociados."
        )
        
        if confirmacion:
            exito, mensaje = self.usuario_controller.eliminar(id_usuario)
            
            if exito:
                messagebox.showinfo("Éxito", mensaje)
                self.cargar_usuarios()
            else:
                messagebox.showerror("Error", mensaje)