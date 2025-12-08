"""
Vista de Eventos
"""
import tkinter as tk
from tkinter import ttk, messagebox
from controllers.evento_controller import EventoController
from utils.helpers import formatear_fecha

class EventosView:
    def __init__(self, parent, color_primary, color_secondary, color_bg):
        self.parent = parent
        self.COLOR_PRIMARY = color_primary
        self.COLOR_SECONDARY = color_secondary
        self.COLOR_BG = color_bg
        
        self.evento_controller = EventoController()
        
        self.crear_interfaz()
        self.cargar_eventos()
    
    def crear_interfaz(self):
        """Crea la interfaz de gestión de eventos"""
        # Título
        titulo = tk.Label(
            self.parent,
            text="Gestión de Eventos",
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
            text="➕ Agregar Evento",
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
            bg="#10b7cd",
            fg="white",
            cursor="hand2",
            command=self.cargar_eventos,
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
            columns=("ID", "Nombre", "Descripción", "Fecha", "Lugar"),
            show="headings",
            yscrollcommand=scroll_y.set,
            xscrollcommand=scroll_x.set
        )
        
        scroll_y.config(command=self.tabla.yview)
        scroll_x.config(command=self.tabla.xview)
        
        # Configurar columnas
        self.tabla.heading("ID", text="ID")
        self.tabla.heading("Nombre", text="Nombre")
        self.tabla.heading("Descripción", text="Descripción")
        self.tabla.heading("Fecha", text="Fecha")
        self.tabla.heading("Lugar", text="Lugar")
        
        self.tabla.column("ID", width=50, anchor="center")
        self.tabla.column("Nombre", width=200, anchor="w")
        self.tabla.column("Descripción", width=300, anchor="w")
        self.tabla.column("Fecha", width=100, anchor="center")
        self.tabla.column("Lugar", width=200, anchor="w")
        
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
            bg="#ef4477",
            fg="white",
            cursor="hand2",
            command=self.eliminar_evento,
            padx=20,
            pady=10
        )
        btn_eliminar.pack()
    
    def cargar_eventos(self):
        """Carga los eventos en la tabla"""
        # Limpiar tabla
        for item in self.tabla.get_children():
            self.tabla.delete(item)
        
        # Obtener eventos
        eventos = self.evento_controller.listar_todos()
        
        # Insertar en tabla
        for evento in eventos:
            self.tabla.insert("", tk.END, values=(
                evento.id,
                evento.nombre,
                evento.descripcion[:50] + "..." if len(evento.descripcion) > 50 else evento.descripcion,
                formatear_fecha(evento.fecha),
                evento.lugar
            ))
    
    def mostrar_formulario_agregar(self):
        """Muestra el formulario para agregar un evento"""
        ventana = tk.Toplevel(self.parent)
        ventana.title("Agregar Evento")
        ventana.geometry("500x500")
        ventana.configure(bg="white")
        
        # Título
        titulo = tk.Label(
            ventana,
            text="Nuevo Evento",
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
            ("Nombre:", "nombre"),
            ("Descripción:", "descripcion"),
            ("Fecha (YYYY-MM-DD):", "fecha"),
            ("Lugar:", "lugar"),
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
        
        # Botón guardar
        def guardar():
            nombre = entries["nombre"].get()
            
            if isinstance(entries["descripcion"], tk.Text):
                descripcion = entries["descripcion"].get("1.0", tk.END).strip()
            else:
                descripcion = entries["descripcion"].get()
            
            fecha = entries["fecha"].get()
            lugar = entries["lugar"].get()
            
            exito, mensaje = self.evento_controller.registrar(
                nombre, descripcion, fecha, lugar
            )
            
            if exito:
                messagebox.showinfo("Éxito", mensaje)
                ventana.destroy()
                self.cargar_eventos()
            else:
                messagebox.showerror("Error", mensaje)
        
        btn_guardar = tk.Button(
            ventana,
            text="💾 Guardar Evento",
            font=("Arial", 12, "bold"),
            bg=self.COLOR_SECONDARY,
            fg="white",
            cursor="hand2",
            command=guardar,
            padx=30,
            pady=10
        )
        btn_guardar.pack(pady=20)
    
    def eliminar_evento(self):
        """Elimina el evento seleccionado"""
        seleccion = self.tabla.selection()
        
        if not seleccion:
            messagebox.showwarning("Advertencia", "Debe seleccionar un evento")
            return
        
        item = self.tabla.item(seleccion[0])
        id_evento = item["values"][0]
        nombre = item["values"][1]
        
        confirmacion = messagebox.askyesno(
            "Confirmar",
            f"¿Está seguro de eliminar el evento '{nombre}'?"
        )
        
        if confirmacion:
            exito, mensaje = self.evento_controller.eliminar(id_evento)
            
            if exito:
                messagebox.showinfo("Éxito", mensaje)
                self.cargar_eventos()
            else:
                messagebox.showerror("Error", mensaje)