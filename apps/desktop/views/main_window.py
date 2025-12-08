import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import os
from controllers.usuario_controller import UsuarioController
from views.cursos import CursosView
from views.eventos import EventosView
from views.categorias import CategoriasView
from views.proyectos import ProyectosView
from views.usuarios import UsuariosView

class MainWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Club Oruro Mecatrónica - Desktop App")
        self.root.geometry("1200x700")
        self.root.resizable(True, True)

        # Configurar icono personalizado
        self.configurar_icono()
        
        # colores del tema
        self.COLOR_PRIMARY = "#3A0A67"      
        self.COLOR_SECONDARY = "#ab07ba"    
        self.COLOR_BG = "#ddd2e2"           # Fondo 
        self.COLOR_ACCENT = "#ef44b6"       # botones importantes
        
        # Controladores
        self.usuario_controller = UsuarioController()
        
        self.setup_ui()
    
    def configurar_icono(self):
        """Configurar el icono de la ventana"""
        try:
            # Construir la ruta al logo
            base_path = os.path.dirname(os.path.dirname(__file__))
            icon_path = os.path.join(base_path, 'assets', 'images', 'logo.png')
            
            # Cargar y configurar el icono
            if os.path.exists(icon_path):
                icon_image = Image.open(icon_path)
                icon_photo = ImageTk.PhotoImage(icon_image)
                self.root.iconphoto(False, icon_photo)
                print(f"✓ Icono cargado desde: {icon_path}")
            else:
                print(f"⚠ No se encontró el logo en: {icon_path}")
                try:
                    self.root.iconbitmap('')
                except:
                    pass
        except Exception as e:
            print(f"⚠ Error al cargar icono: {e}")
            # Quitar icono de pluma por defecto
            try:
                self.root.iconbitmap('')
            except:
                pass
        
    def setup_ui(self):
        """Configurar interfaz de usuario"""
        # Header con logo y título
        self.crear_header()
        
        # Frame principal con navegación lateral
        self.crear_navegacion()
        
        # Área de contenido
        self.crear_area_contenido()
        
        # Mostrar pantalla de inicio por defecto
        self.mostrar_inicio()
        
    def crear_header(self):
        """Crear header superior"""
        header = tk.Frame(self.root, bg=self.COLOR_PRIMARY, height=80)
        header.pack(side=tk.TOP, fill=tk.X)
        header.pack_propagate(False)
        
        # Título
        title_label = tk.Label(
            header,
            text="CLUB ORURO MECATRÓNICA",
            font=("Arial", 24, "bold"),
            bg=self.COLOR_PRIMARY,
            fg="white"
        )
        title_label.pack(side=tk.LEFT, padx=30, pady=20)
        
        # Subtítulo
        subtitle = tk.Label(
            header,
            text="Sociedad Científica | Desktop App",
            font=("Arial", 12),
            bg=self.COLOR_PRIMARY,
            fg="#de8cf2"
        )
        subtitle.pack(side=tk.LEFT, padx=10)
        
    def crear_navegacion(self):
        """Crear panel de navegación lateral"""
        nav_frame = tk.Frame(self.root, bg=self.COLOR_SECONDARY, width=250)
        nav_frame.pack(side=tk.LEFT, fill=tk.Y)
        nav_frame.pack_propagate(False)
        
        # Título de navegación
        nav_title = tk.Label(
            nav_frame,
            text="MENÚ PRINCIPAL",
            font=("Arial", 14, "bold"),
            bg=self.COLOR_SECONDARY,
            fg="white",
            pady=20
        )
        nav_title.pack(fill=tk.X)
        
        # Botones de navegación
        botones = [
            ("🏠 Inicio", self.mostrar_inicio),
            ("📝 Inscribirse", self.mostrar_inscripcion),
            ("📚 Cursos", self.mostrar_cursos),
            ("📅 Eventos", self.mostrar_eventos),
            ("🏷️ Categorías", self.mostrar_categorias),
            ("🔬 Proyectos", self.mostrar_proyectos),
            ("👥 Usuarios", self.mostrar_usuarios),
        ]
        
        for texto, comando in botones:
            btn = tk.Button(
                nav_frame,
                text=texto,
                font=("Arial", 12),
                bg=self.COLOR_SECONDARY,
                fg="white",
                activebackground="#b025eb",
                activeforeground="white",
                relief=tk.FLAT,
                cursor="hand2",
                command=comando,
                anchor="w",
                padx=20,
                pady=15
            )
            btn.pack(fill=tk.X, padx=5, pady=2)
            
            # Efecto hover
            btn.bind("<Enter>", lambda e, b=btn: b.config(bg="#eb258b"))
            btn.bind("<Leave>", lambda e, b=btn: b.config(bg=self.COLOR_SECONDARY))
        
        # Botón de salir al final
        separator = tk.Frame(nav_frame, bg="white", height=2)
        separator.pack(fill=tk.X, padx=20, pady=20)
        
        btn_salir = tk.Button(
            nav_frame,
            text="❌ Salir",
            font=("Arial", 12, "bold"),
            bg=self.COLOR_ACCENT,
            fg="white",
            activebackground="#dc2672",
            activeforeground="white",
            relief=tk.FLAT,
            cursor="hand2",
            command=self.salir_aplicacion,
            padx=20,
            pady=15
        )
        btn_salir.pack(side=tk.BOTTOM, fill=tk.X, padx=5, pady=10)
        
    def crear_area_contenido(self):
        """Crear área donde se mostrarán las diferentes pantallas"""
        self.contenido_frame = tk.Frame(self.root, bg=self.COLOR_BG)
        self.contenido_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
    def limpiar_contenido(self):
        """Limpiar el área de contenido"""
        for widget in self.contenido_frame.winfo_children():
            widget.destroy()
            
    # ===== PANTALLAS =====
    
    def mostrar_inicio(self):
        """Pantalla de inicio - Quiénes somos"""
        self.limpiar_contenido()
        
        # Container principal
        container = tk.Frame(self.contenido_frame, bg=self.COLOR_BG)
        container.pack(fill=tk.BOTH, expand=True, padx=40, pady=40)
        
        # Título
        titulo = tk.Label(
            container,
            text="¡Bienvenido al Club Oruro Mecatrónica!",
            font=("Arial", 28, "bold"),
            bg=self.COLOR_BG,
            fg=self.COLOR_PRIMARY
        )
        titulo.pack(pady=(0, 30))
        
        # Card de información
        card = tk.Frame(container, bg="white", relief=tk.RAISED, borderwidth=2)
        card.pack(fill=tk.BOTH, expand=True, padx=20)
        
        # Contenido de la card
        info_text = """



        🔬 QUIÉNES SOMOS
        El Club Oruro Mecatrónica es una sociedad científica estudiantil parte de las 
        carreras de Mecánica, Electromecánica y Mecatrónica de la Universidad.

        🎯 NUESTRA MISIÓN
        Fomentar la investigación, el desarrollo tecnológico y la innovación en el campo 
        de la mecatrónica, promoviendo el aprendizaje colaborativo y el intercambio de 
        conocimientos entre estudiantes y profesionales.
        
        🌟 QUÉ OFRECEMOS
        • Cursos especializados en robótica, automatización y control
        • Eventos técnicos y académicos
        • Desarrollo de proyectos de investigación
        • Certificaciones y capacitaciones
        
        📍 UBICACIÓN
        Facultad de Ingeniería - Universidad de Oruro
        Oruro, Bolivia
        
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
        ¿Interesado en unirte? Ve a la sección "Inscribirse" para formar parte 
        de nuestra comunidad científica.
        """
        
        info_label = tk.Label(
            card,
            text=info_text,
            font=("Arial", 12),
            bg="white",
            fg="#2B2335",
            justify=tk.LEFT,
            anchor="w"
        )
        info_label.pack(padx=40, pady=40, fill=tk.BOTH, expand=True)
        
    def mostrar_inscripcion(self):
        """Pantalla de inscripción al club"""
        self.limpiar_contenido()
        
        # Container principal
        container = tk.Frame(self.contenido_frame, bg=self.COLOR_BG)
        container.pack(fill=tk.BOTH, expand=True)
        
        # Título
        titulo = tk.Label(
            container,
            text="Inscripción al Club",
            font=("Arial", 24, "bold"),
            bg=self.COLOR_BG,
            fg=self.COLOR_PRIMARY
        )
        titulo.pack(pady=30)
        
        # Formulario
        form_frame = tk.Frame(container, bg="white", relief=tk.RAISED, borderwidth=2)
        form_frame.pack(padx=100, pady=20, fill=tk.BOTH)
        
        # Campos del formulario
        campos = [
            ("Nombre:", "nombre"),
            ("Apellido:", "apellido"),
            ("Email:", "email"),
            ("Password:", "password"),
        ]
        
        self.entries_inscripcion = {}
        
        for i, (label_text, key) in enumerate(campos):
            # Label
            label = tk.Label(
                form_frame,
                text=label_text,
                font=("Arial", 12, "bold"),
                bg="white",
                fg=self.COLOR_PRIMARY
            )
            label.grid(row=i, column=0, padx=40, pady=15, sticky="e")
            
            # Entry
            if key == "password":
                entry = tk.Entry(form_frame, font=("Arial", 12), width=30, show="*")
            else:
                entry = tk.Entry(form_frame, font=("Arial", 12), width=30)
            entry.grid(row=i, column=1, padx=40, pady=15, sticky="w")
            self.entries_inscripcion[key] = entry
        
        # Botón de registro
        btn_registrar = tk.Button(
            form_frame,
            text="✅ Registrarse",
            font=("Arial", 14, "bold"),
            bg=self.COLOR_SECONDARY,
            fg="white",
            activebackground="#a225eb",
            cursor="hand2",
            command=self.registrar_usuario,
            padx=30,
            pady=10
        )
        btn_registrar.grid(row=len(campos), column=0, columnspan=2, pady=30)
        
    def mostrar_cursos(self):
        """Pantalla de gestión de cursos"""
        self.limpiar_contenido()
        CursosView(self.contenido_frame, self.COLOR_PRIMARY, self.COLOR_SECONDARY, self.COLOR_BG)
        
    def mostrar_eventos(self):
        """Pantalla de gestión de eventos"""
        self.limpiar_contenido()
        EventosView(self.contenido_frame, self.COLOR_PRIMARY, self.COLOR_SECONDARY, self.COLOR_BG)
        
    def mostrar_categorias(self):
        """Pantalla de gestión de categorías"""
        self.limpiar_contenido()
        CategoriasView(self.contenido_frame, self.COLOR_PRIMARY, self.COLOR_SECONDARY, self.COLOR_BG)
        
    def mostrar_proyectos(self):
        """Pantalla de gestión de proyectos"""
        self.limpiar_contenido()
        ProyectosView(self.contenido_frame, self.COLOR_PRIMARY, self.COLOR_SECONDARY, self.COLOR_BG)
        
    def mostrar_usuarios(self):
        """Pantalla de gestión de usuarios"""
        self.limpiar_contenido()
        UsuariosView(self.contenido_frame, self.COLOR_PRIMARY, self.COLOR_SECONDARY, self.COLOR_BG)
        
    
    
    def registrar_usuario(self):
        """Registrar nuevo usuario"""
        nombre = self.entries_inscripcion["nombre"].get()
        apellido = self.entries_inscripcion["apellido"].get()
        email = self.entries_inscripcion["email"].get()
        password = self.entries_inscripcion["password"].get()
        
        exito, mensaje = self.usuario_controller.registrar(nombre, apellido, email, password)
        
        if exito:
            messagebox.showinfo("Éxito", mensaje)
            # Limpiar campos
            for entry in self.entries_inscripcion.values():
                entry.delete(0, tk.END)
        else:
            messagebox.showerror("Error", mensaje)
        
    def salir_aplicacion(self):
        """Cerrar la aplicación"""
        if messagebox.askokcancel("Salir", "¿Deseas salir del sistema?"):
            self.root.quit()


# ===== EJECUCIÓN =====
if __name__ == "__main__":
    root = tk.Tk()
    app = MainWindow(root)
    root.mainloop()