import customtkinter as ctk
from tkinter import filedialog, messagebox
import os
import shutil
<<<<<<< HEAD
=======
import json
>>>>>>> 2b24a9a7684f1b39059427ddbaa976530c6e032c
import matplotlib.pyplot as plt
from io import BytesIO
from PIL import Image

<<<<<<< HEAD
class FormularioIngesta(ctk.CTkScrollableFrame):
    """
    Componente de formulario basado en ScrollableFrame para asegurar visibilidad.
    Incluye previsualización LaTeX y gestión de imágenes.
=======
class FormularioIngesta(ctk.CTkFrame):
    """
    Componente de formulario para la entrada de datos de preguntas.
    Ahora incluye previsualización LaTeX para el enunciado y cada una de las opciones.
>>>>>>> 2b24a9a7684f1b39059427ddbaa976530c6e032c
    """
    def __init__(self, master, db_manager, **kwargs):
        super().__init__(master, **kwargs)
        self.db_manager = db_manager
        
<<<<<<< HEAD
        # Configuración de estilo
        self.fuente_contenido = ("Times New Roman", 12)
        self.mapa_asigs = {} 
        self.mapa_objs = {}  
        
        # Estado de archivos
=======
        # Configuración de fuente y mapas de referencia
        self.fuente_contenido = ("Times New Roman", 12)
        self.mapa_asigs = {} # Nombre -> ID
        self.mapa_objs = {}  # Nombre -> ID
        
        # Rutas de imágenes seleccionadas
>>>>>>> 2b24a9a7684f1b39059427ddbaa976530c6e032c
        self.ruta_img_enunciado = None
        self.rutas_img_opciones = {"A": None, "B": None, "C": None, "D": None}
        
        self.grid_columnconfigure(1, weight=1)
        self._crear_widgets()
<<<<<<< HEAD
        
        # Forzar actualización de layout
        self.update_idletasks()
        
        # Carga de datos diferida
        self.after(200, self.actualizar_combos_desde_db)

    def _crear_widgets(self):
        # Título principal
        self.label_titulo = ctk.CTkLabel(self, text="Ingesta de Nueva Pregunta", 
                                         font=ctk.CTkFont(size=22, weight="bold"))
        self.label_titulo.grid(row=0, column=0, columnspan=3, padx=20, pady=(10, 20), sticky="ew")

        # Fila 1: Asignatura
        ctk.CTkLabel(self, text="Asignatura:").grid(row=1, column=0, padx=20, pady=5, sticky="e")
        self.asig_var = ctk.StringVar()
        self.combo_asig = ctk.CTkComboBox(self, values=[], variable=self.asig_var, command=self._actualizar_objetivos)
        self.combo_asig.grid(row=1, column=1, padx=20, pady=5, sticky="ew")

        # Fila 2: Parcial
        ctk.CTkLabel(self, text="Parcial:").grid(row=2, column=0, padx=20, pady=5, sticky="e")
        self.combo_parcial = ctk.CTkComboBox(self, values=["1er Parcial", "2do Parcial"])
        self.combo_parcial.grid(row=2, column=1, padx=20, pady=5, sticky="ew")

        # Fila 3: Objetivo
        ctk.CTkLabel(self, text="Objetivo:").grid(row=3, column=0, padx=20, pady=5, sticky="e")
        self.obj_var = ctk.StringVar()
        self.combo_obj = ctk.CTkComboBox(self, values=["Cargando..."], variable=self.obj_var)
        self.combo_obj.grid(row=3, column=1, padx=20, pady=5, sticky="ew")

        # Fila 4: Tipo de Pregunta
        ctk.CTkLabel(self, text="Tipo:").grid(row=4, column=0, padx=20, pady=5, sticky="e")
=======

    def _crear_widgets(self):
        # Título
        self.label_titulo = ctk.CTkLabel(self, text="Ingesta de Nueva Pregunta", font=ctk.CTkFont(size=20, weight="bold"))
        self.label_titulo.grid(row=0, column=0, columnspan=4, padx=20, pady=20)

        # Selección/Escritura de Asignatura
        self.label_asig = ctk.CTkLabel(self, text="Asignatura:")
        self.label_asig.grid(row=1, column=0, padx=20, pady=5, sticky="e")
        
        nombres_asig = self._cargar_asignaturas()
        self.combo_asig = ctk.CTkComboBox(self, values=nombres_asig, command=self._actualizar_objetivos)
        self.combo_asig.grid(row=1, column=1, padx=20, pady=5, sticky="ew")

        # Selección de Parcial
        self.label_parcial = ctk.CTkLabel(self, text="Parcial:")
        self.label_parcial.grid(row=2, column=0, padx=20, pady=5, sticky="e")
        self.combo_parcial = ctk.CTkComboBox(self, values=["1er Parcial", "2do Parcial"])
        self.combo_parcial.grid(row=2, column=1, padx=20, pady=5, sticky="ew")

        # Selección/Escritura de Objetivo
        self.label_obj = ctk.CTkLabel(self, text="Objetivo:")
        self.label_obj.grid(row=3, column=0, padx=20, pady=5, sticky="e")
        self.combo_obj = ctk.CTkComboBox(self, values=["Escriba o seleccione"])
        self.combo_obj.grid(row=3, column=1, padx=20, pady=5, sticky="ew")

        # Tipo de Pregunta
        self.label_tipo = ctk.CTkLabel(self, text="Tipo:")
        self.label_tipo.grid(row=4, column=0, padx=20, pady=5, sticky="e")
>>>>>>> 2b24a9a7684f1b39059427ddbaa976530c6e032c
        self.radio_var = ctk.StringVar(value="Opción Múltiple")
        self.frame_radio = ctk.CTkFrame(self, fg_color="transparent")
        self.frame_radio.grid(row=4, column=1, padx=20, pady=5, sticky="w")
        
<<<<<<< HEAD
        ctk.CTkRadioButton(self.frame_radio, text="Opción Múltiple", variable=self.radio_var, 
                           value="Opción Múltiple", command=self._gestionar_tipo_pregunta).pack(side="left", padx=10)
        ctk.CTkRadioButton(self.frame_radio, text="Desarrollo", variable=self.radio_var, 
                           value="Desarrollo", command=self._gestionar_tipo_pregunta).pack(side="left", padx=10)

        # Fila 5: Enunciado
        ctk.CTkLabel(self, text="Enunciado:").grid(row=5, column=0, padx=20, pady=5, sticky="ne")
        self.txt_enunciado = ctk.CTkTextbox(self, height=100, font=self.fuente_contenido, border_width=2)
        self.txt_enunciado.grid(row=5, column=1, padx=20, pady=5, sticky="ew")
        
        # Botones Enunciado
=======
        self.rb1 = ctk.CTkRadioButton(self.frame_radio, text="Opción Múltiple", variable=self.radio_var, 
                                      value="Opción Múltiple", command=self._gestionar_tipo_pregunta)
        self.rb1.pack(side="left", padx=10)
        self.rb2 = ctk.CTkRadioButton(self.frame_radio, text="Desarrollo", variable=self.radio_var, 
                                      value="Desarrollo", command=self._gestionar_tipo_pregunta)
        self.rb2.pack(side="left", padx=10)

        # Enunciado
        self.label_enun = ctk.CTkLabel(self, text="Enunciado (LaTeX $...$):")
        self.label_enun.grid(row=5, column=0, padx=20, pady=5, sticky="ne")
        self.txt_enunciado = ctk.CTkTextbox(self, height=80, font=self.fuente_contenido)
        self.txt_enunciado.grid(row=5, column=1, padx=20, pady=5, sticky="ew")
        
        # Botones de imagen y preview para Enunciado
>>>>>>> 2b24a9a7684f1b39059427ddbaa976530c6e032c
        self.frame_enun_btns = ctk.CTkFrame(self, fg_color="transparent")
        self.frame_enun_btns.grid(row=5, column=2, padx=10, pady=5, sticky="n")
        self.btn_img_enun = ctk.CTkButton(self.frame_enun_btns, text="🖼️", width=40, command=self._seleccionar_img_enunciado)
        self.btn_img_enun.pack(pady=2)
<<<<<<< HEAD
        ctk.CTkButton(self.frame_enun_btns, text="👁️", width=40, fg_color="gray", 
                      command=self._previsualizar_enunciado_latex).pack(pady=2)

        # Sección de Opciones
        self.frame_opciones = ctk.CTkFrame(self, border_width=1, border_color="gray")
        self.frame_opciones.grid(row=6, column=0, columnspan=3, padx=20, pady=15, sticky="ew")
=======
        self.btn_prev_enun = ctk.CTkButton(self.frame_enun_btns, text="👁️", width=40, fg_color="gray", command=self._previsualizar_enunciado_latex)
        self.btn_prev_enun.pack(pady=2)

        # Frame para Opciones (A, B, C, D)
        self.frame_opciones = ctk.CTkFrame(self)
        self.frame_opciones.grid(row=6, column=0, columnspan=3, padx=20, pady=10, sticky="ew")
>>>>>>> 2b24a9a7684f1b39059427ddbaa976530c6e032c
        self.frame_opciones.grid_columnconfigure(1, weight=1)

        self.entradas_opciones = {}
        self.botones_img_opciones = {}
<<<<<<< HEAD

        for i, letra in enumerate(["A", "B", "C", "D"]):
            ctk.CTkLabel(self.frame_opciones, text=f"Opción {letra}:").grid(row=i, column=0, padx=10, pady=5, sticky="e")
            entry = ctk.CTkEntry(self.frame_opciones, font=self.fuente_contenido)
            entry.grid(row=i, column=1, padx=10, pady=5, sticky="ew")
            
=======
        self.botones_prev_opciones = {}

        for i, letra in enumerate(["A", "B", "C", "D"]):
            label = ctk.CTkLabel(self.frame_opciones, text=f"Opción {letra}:")
            label.grid(row=i, column=0, padx=10, pady=5, sticky="e")
            
            entry = ctk.CTkEntry(self.frame_opciones, font=self.fuente_contenido)
            entry.grid(row=i, column=1, padx=10, pady=5, sticky="ew")
            
            # Botón de Previsualización (Ojo)
>>>>>>> 2b24a9a7684f1b39059427ddbaa976530c6e032c
            btn_prev = ctk.CTkButton(self.frame_opciones, text="👁️", width=35, fg_color="gray",
                                     command=lambda l=letra: self._previsualizar_opcion_latex(l))
            btn_prev.grid(row=i, column=2, padx=2, pady=5)
            
<<<<<<< HEAD
=======
            # Botón de Imagen (Cuadro)
>>>>>>> 2b24a9a7684f1b39059427ddbaa976530c6e032c
            btn_img = ctk.CTkButton(self.frame_opciones, text="🖼️", width=35, 
                                    command=lambda l=letra: self._seleccionar_img_opcion(l))
            btn_img.grid(row=i, column=3, padx=5, pady=5)
            
            self.entradas_opciones[letra] = entry
            self.botones_img_opciones[letra] = btn_img
<<<<<<< HEAD

        # Fila 7: Respuesta Correcta
        ctk.CTkLabel(self, text="Correcta:").grid(row=7, column=0, padx=20, pady=5, sticky="e")
        self.combo_correcta = ctk.CTkComboBox(self, values=["A", "B", "C", "D"], width=100)
        self.combo_correcta.grid(row=7, column=1, padx=20, pady=5, sticky="w")

        # Botones Finales
        self.frame_acciones = ctk.CTkFrame(self, fg_color="transparent")
        self.frame_acciones.grid(row=8, column=0, columnspan=3, pady=25)

        self.btn_guardar = ctk.CTkButton(self.frame_acciones, text="Guardar Pregunta", 
                                         command=self._guardar_accion, height=45, width=200,
                                         font=ctk.CTkFont(weight="bold"))
        self.btn_guardar.pack(side="left", padx=10)
        
        ctk.CTkButton(self.frame_acciones, text="Limpiar", fg_color="#555555", 
                      command=self._limpiar_formulario_completo).pack(side="left", padx=10)

    def actualizar_combos_desde_db(self):
        try:
            res = self.db_manager.obtener_asignaturas()
            if res:
                self.mapa_asigs = {str(r[1]): r[0] for r in res}
                nombres = list(self.mapa_asigs.keys())
                self.combo_asig.configure(values=nombres)
                if nombres:
                    self.combo_asig.set(nombres[0])
                    self._actualizar_objetivos(nombres[0])
            else:
                self.combo_asig.configure(values=["Matemáticas"])
                self.combo_asig.set("Matemáticas")
        except Exception as e:
            print(f"Error en refresh UI: {e}")
=======
            self.botones_prev_opciones[letra] = btn_prev

        # Botones de Acción Final
        self.frame_acciones = ctk.CTkFrame(self, fg_color="transparent")
        self.frame_acciones.grid(row=7, column=0, columnspan=4, pady=20)

        self.btn_guardar = ctk.CTkButton(self.frame_acciones, text="Guardar Pregunta", command=self._guardar_accion, height=40, font=ctk.CTkFont(weight="bold"))
        self.btn_guardar.pack(side="left", padx=10)

    def _previsualizar_enunciado_latex(self):
        """Previsualiza el LaTeX del cuadro de texto principal."""
        texto = self.txt_enunciado.get("1.0", "end-1c").strip()
        self._mostrar_popup_latex(texto)

    def _previsualizar_opcion_latex(self, letra):
        """Previsualiza el LaTeX del campo de entrada de la opción seleccionada."""
        texto = self.entradas_opciones[letra].get().strip()
        self._mostrar_popup_latex(texto)

    def _mostrar_popup_latex(self, texto):
        """Función base para renderizar y mostrar LaTeX."""
        if not texto:
            messagebox.showwarning("Aviso", "El campo está vacío.")
            return
        try:
            plt.figure(figsize=(4, 1), dpi=150)
            # Reemplazamos saltos de línea para evitar errores en renderizado simple de text()
            plt.text(0.5, 0.5, f"{texto}", size=14, ha='center', va='center')
            plt.axis('off')
            buf = BytesIO()
            plt.savefig(buf, format='png', bbox_inches='tight', pad_inches=0.1)
            plt.close()
            buf.seek(0)
            
            v = ctk.CTkToplevel(self)
            v.title("Vista Previa Matemática")
            v.attributes("-topmost", True)
            img = ctk.CTkImage(light_image=Image.open(buf), size=(350, 80))
            ctk.CTkLabel(v, image=img, text="").pack(padx=20, pady=20)
        except Exception as e:
            messagebox.showerror("Error LaTeX", f"No se pudo renderizar:\n{e}")

    # --- LÓGICA DE PERSISTENCIA Y CARGA (SIN CAMBIOS) ---

    def _cargar_asignaturas(self):
        try:
            res = self.db_manager.obtener_asignaturas()
            self.mapa_asigs = {r[1]: r[0] for r in res}
            return list(self.mapa_asigs.keys())
        except: return []
>>>>>>> 2b24a9a7684f1b39059427ddbaa976530c6e032c

    def _actualizar_objetivos(self, choice):
        asig_id = self.mapa_asigs.get(choice)
        if asig_id:
            objs = self.db_manager.obtener_objetivos_por_asignatura(asig_id)
<<<<<<< HEAD
            if objs:
                self.mapa_objs = {str(o[2]): o[0] for o in objs}
                nombres_objs = list(self.mapa_objs.keys())
                self.combo_obj.configure(values=nombres_objs)
                self.combo_obj.set(nombres_objs[0])
            else:
                self.combo_obj.configure(values=["Nuevo Objetivo"])
                self.combo_obj.set("Nuevo Objetivo")

    def _previsualizar_enunciado_latex(self):
        texto = self.txt_enunciado.get("1.0", "end-1c").strip()
        self._mostrar_popup_latex(texto)

    def _previsualizar_opcion_latex(self, letra):
        texto = self.entradas_opciones[letra].get().strip()
        self._mostrar_popup_latex(texto)

    def _mostrar_popup_latex(self, texto):
        if not texto: return
        try:
            plt.figure(figsize=(4, 1), dpi=120)
            plt.text(0.5, 0.5, f"${texto}$" if "$" not in texto else texto, 
                     size=14, ha='center', va='center')
            plt.axis('off')
            buf = BytesIO()
            plt.savefig(buf, format='png', bbox_inches='tight')
            plt.close()
            buf.seek(0)
            
            v = ctk.CTkToplevel(self)
            v.title("Vista Previa")
            v.attributes("-topmost", True)
            img = ctk.CTkImage(light_image=Image.open(buf), size=(300, 70))
            ctk.CTkLabel(v, image=img, text="").pack(padx=20, pady=20)
        except:
            messagebox.showwarning("Error", "Error al renderizar LaTeX.")
=======
            self.mapa_objs = {o[2]: o[0] for o in objs}
            nombres_objs = list(self.mapa_objs.keys())
            self.combo_obj.configure(values=nombres_objs)
            if nombres_objs: self.combo_obj.set(nombres_objs[0])
        else:
            self.combo_obj.configure(values=[])
            self.combo_obj.set("")
>>>>>>> 2b24a9a7684f1b39059427ddbaa976530c6e032c

    def _mover_archivo_a_local(self, ruta_origen):
        if not ruta_origen or not os.path.exists(ruta_origen): return None
        dest = "imagenes"
        if not os.path.exists(dest): os.makedirs(dest)
        ruta_dest = os.path.join(dest, os.path.basename(ruta_origen))
        try:
            shutil.copy2(ruta_origen, ruta_dest)
            return ruta_dest
        except: return ruta_origen

    def _guardar_accion(self):
<<<<<<< HEAD
        """Implementación real de guardado en la base de datos."""
        try:
            nombre_asig = self.asig_var.get().strip()
            nombre_obj = self.obj_var.get().strip()
            
            if not nombre_asig or not nombre_obj or nombre_obj == "Nuevo Objetivo":
                messagebox.showerror("Error", "Debe especificar Asignatura y Objetivo.")
                return

            # 1. Obtener o crear Asignatura
=======
        try:
            nombre_asig = self.combo_asig.get().strip()
            nombre_obj = self.combo_obj.get().strip()
            if not nombre_asig or not nombre_obj:
                messagebox.showerror("Error", "Asignatura y Objetivo son obligatorios.")
                return

>>>>>>> 2b24a9a7684f1b39059427ddbaa976530c6e032c
            asig_id = self.mapa_asigs.get(nombre_asig)
            if not asig_id:
                asig_id = self.db_manager.agregar_asignatura(nombre_asig)
                self.mapa_asigs[nombre_asig] = asig_id

<<<<<<< HEAD
            # 2. Obtener o crear Objetivo
            objs_actuales = self.db_manager.obtener_objetivos_por_asignatura(asig_id)
            mapa_obj_temp = {str(o[2]): o[0] for o in objs_actuales}
            obj_id = mapa_obj_temp.get(nombre_obj)
            
            if not obj_id:
                obj_id = self.db_manager.agregar_objetivo(asig_id, nombre_obj)

            # 3. Preparar Opciones (si es opción múltiple)
            opciones = {}
            resp_correcta = None
            if self.radio_var.get() == "Opción Múltiple":
                resp_correcta = self.combo_correcta.get()
=======
            objetivos_en_db = self.db_manager.obtener_objetivos_por_asignatura(asig_id)
            mapa_obj_temp = {o[2]: o[0] for o in objetivos_en_db}
            obj_id = mapa_obj_temp.get(nombre_obj)
            if not obj_id:
                obj_id = self.db_manager.agregar_objetivo(asig_id, nombre_obj)

            opciones = {}
            if self.radio_var.get() == "Opción Múltiple":
>>>>>>> 2b24a9a7684f1b39059427ddbaa976530c6e032c
                for letra in ["A", "B", "C", "D"]:
                    opciones[letra] = {
                        "texto": self.entradas_opciones[letra].get().strip(),
                        "imagen": self._mover_archivo_a_local(self.rutas_img_opciones[letra])
                    }

<<<<<<< HEAD
            # 4. Guardar Pregunta
=======
            path_img = self._mover_archivo_a_local(self.ruta_img_enunciado)
>>>>>>> 2b24a9a7684f1b39059427ddbaa976530c6e032c
            nuevo_id = self.db_manager.agregar_pregunta(
                objetivo_id=obj_id,
                parcial=self.combo_parcial.get(),
                tipo=self.radio_var.get(),
                enunciado=self.txt_enunciado.get("1.0", "end-1c").strip(),
<<<<<<< HEAD
                img_enunciado=self._mover_archivo_a_local(self.ruta_img_enunciado),
                opciones=opciones,
                respuesta_correcta=resp_correcta
            )

            if nuevo_id:
                # El recuadro de la respuesta final debe ser rojo (Personalización aplicada)
                v_exito = ctk.CTkToplevel(self)
                v_exito.title("Guardado")
                v_exito.attributes("-topmost", True)
                v_exito.geometry("300x150")
                
                frame_rojo = ctk.CTkFrame(v_exito, border_width=4, border_color="red")
                frame_rojo.pack(padx=10, pady=10, fill="both", expand=True)
                
                ctk.CTkLabel(frame_rojo, text="¡Éxito!", font=("Arial", 20, "bold"), text_color="red").pack(pady=10)
                ctk.CTkLabel(frame_rojo, text=f"Pregunta ID {nuevo_id} guardada.").pack(pady=5)
                
                self._limpiar_formulario_completo()
                self.actualizar_combos_desde_db()
                
        except Exception as e:
            messagebox.showerror("Error de Base de Datos", f"No se pudo guardar:\n{e}")

    def _limpiar_formulario_completo(self):
        self.txt_enunciado.delete("1.0", "end")
        for e in self.entradas_opciones.values(): e.delete(0, 'end')
        self.ruta_img_enunciado = None
        self.btn_img_enun.configure(fg_color=["#3B8ED0", "#1F6AA5"])
        for b in self.botones_img_opciones.values(): b.configure(fg_color=["#3B8ED0", "#1F6AA5"])
        for l in self.rutas_img_opciones: self.rutas_img_opciones[l] = None

    def _seleccionar_img_enunciado(self):
        f = filedialog.askopenfilename()
        if f: 
=======
                img_enunciado=path_img,
                opciones=opciones
            )

            if nuevo_id:
                messagebox.showinfo("Éxito", f"Pregunta guardada.\nID: {nuevo_id}")
                self.combo_asig.configure(values=self._cargar_asignaturas())
                self._limpiar_formulario()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def _limpiar_formulario(self):
        self.txt_enunciado.delete("1.0", "end")
        self.ruta_img_enunciado = None
        self.btn_img_enun.configure(fg_color=ctk.ThemeManager.theme["CTkButton"]["fg_color"])
        for letra in ["A", "B", "C", "D"]:
            self.entradas_opciones[letra].delete(0, 'end')
            self.rutas_img_opciones[letra] = None
            self.botones_img_opciones[letra].configure(fg_color=ctk.ThemeManager.theme["CTkButton"]["fg_color"])

    def _seleccionar_img_enunciado(self):
        f = filedialog.askopenfilename(filetypes=[("Imágenes", "*.png *.jpg *.jpeg")])
        if f:
>>>>>>> 2b24a9a7684f1b39059427ddbaa976530c6e032c
            self.ruta_img_enunciado = f
            self.btn_img_enun.configure(fg_color="green")

    def _seleccionar_img_opcion(self, letra):
<<<<<<< HEAD
        f = filedialog.askopenfilename()
        if f: 
=======
        f = filedialog.askopenfilename(filetypes=[("Imágenes", "*.png *.jpg *.jpeg")])
        if f:
>>>>>>> 2b24a9a7684f1b39059427ddbaa976530c6e032c
            self.rutas_img_opciones[letra] = f
            self.botones_img_opciones[letra].configure(fg_color="green")

    def _gestionar_tipo_pregunta(self):
<<<<<<< HEAD
        multiple = (self.radio_var.get() == "Opción Múltiple")
        state = "normal" if multiple else "disabled"
        for e in self.entradas_opciones.values(): e.configure(state=state)
        self.combo_correcta.configure(state=state)

if __name__ == "__main__":
    from database_manager import DatabaseManager
    root = ctk.CTk()
    root.geometry("800x800")
    db = DatabaseManager("banco.db")
    form = FormularioIngesta(root, db)
    form.pack(fill="both", expand=True, padx=10, pady=10)
    root.mainloop()
=======
        s = "normal" if self.radio_var.get() == "Opción Múltiple" else "disabled"
        for e in self.entradas_opciones.values(): e.configure(state=s)
        for b in self.botones_img_opciones.values(): b.configure(state=s)
        for p in self.botones_prev_opciones.values(): p.configure(state=s)

class App(ctk.CTk):
    def __init__(self, db_manager):
        super().__init__()
        self.title("Banco de Matemáticas - Ingesta Profesional")
        self.geometry("1000x850")
        self.db_manager = db_manager
        self.formulario = FormularioIngesta(self, db_manager)
        self.formulario.pack(padx=20, pady=20, fill="both", expand=True)

if __name__ == "__main__":
    from database_manager import DatabaseManager
    db = DatabaseManager("banco.db")
    app = App(db)
    app.mainloop()
>>>>>>> 2b24a9a7684f1b39059427ddbaa976530c6e032c
