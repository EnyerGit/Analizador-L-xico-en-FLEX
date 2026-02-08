import tkinter as tk
from tkinter import scrolledtext, messagebox
import subprocess
import os

class AnalizadorLexicoGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Analizador Lexico - Expresiones Matematicas")
        self.root.geometry("700x600")
        
        bg_color = "#f0f0f0"
        self.root.configure(bg=bg_color)
        
        main_frame = tk.Frame(root, bg=bg_color)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        titulo = tk.Label(main_frame, 
                         text="Analizador Léxico de Expresiones Matematicas",
                         font=("Arial", 16, "bold"),
                         bg=bg_color,
                         fg="#2c3e50")
        titulo.pack(pady=(0, 10))
        
        subtitulo = tk.Label(main_frame,
                            text="Ingresa una expresion matematica y presiona 'Analizar'",
                            font=("Arial", 10),
                            bg=bg_color,
                            fg="#7f8c8d")
        subtitulo.pack(pady=(0, 20))
        
        entrada_frame = tk.LabelFrame(main_frame,
                                      text="  Expresion Matemática  ",
                                      font=("Arial", 11, "bold"),
                                      bg=bg_color,
                                      fg="#34495e",
                                      padx=10,
                                      pady=10)
        entrada_frame.pack(fill=tk.BOTH, pady=(0, 15))
        
        self.entrada = scrolledtext.ScrolledText(entrada_frame,
                                                 height=4,
                                                 width=70,
                                                 font=("Consolas", 12),
                                                 wrap=tk.WORD,
                                                 borderwidth=2,
                                                 relief=tk.GROOVE)
        self.entrada.pack(padx=5, pady=5)
        
        ejemplo = "Ejemplo: (10 + 5) * 3 - 2.5"
        self.entrada.insert("1.0", ejemplo)
        self.entrada.tag_add("ejemplo", "1.0", tk.END)
        self.entrada.tag_config("ejemplo", foreground="gray")
        
        self.entrada.bind("<FocusIn>", self.limpiar_ejemplo)
        self.es_ejemplo = True
        
        botones_frame = tk.Frame(main_frame, bg=bg_color)
        botones_frame.pack(pady=10)
        
        self.btn_analizar = tk.Button(botones_frame,
                                      text="▶ Analizar",
                                      command=self.analizar,
                                      bg="#27ae60",
                                      fg="white",
                                      font=("Arial", 12, "bold"),
                                      width=15,
                                      height=1,
                                      cursor="hand2",
                                      relief=tk.RAISED,
                                      borderwidth=3)
        self.btn_analizar.pack(side=tk.LEFT, padx=5)
        
        btn_limpiar = tk.Button(botones_frame,
                               text="Limpiar",
                               command=self.limpiar,
                               bg="#e74c3c",
                               fg="white",
                               font=("Arial", 12, "bold"),
                               width=15,
                               height=1,
                               cursor="hand2",
                               relief=tk.RAISED,
                               borderwidth=3)
        btn_limpiar.pack(side=tk.LEFT, padx=5)
        
        resultado_frame = tk.LabelFrame(main_frame,
                                        text="  Tokens Identificados  ",
                                        font=("Arial", 11, "bold"),
                                        bg=bg_color,
                                        fg="#34495e",
                                        padx=10,
                                        pady=10)
        resultado_frame.pack(fill=tk.BOTH, expand=True)
        
        self.resultado = scrolledtext.ScrolledText(resultado_frame,
                                                   height=12,
                                                   width=70,
                                                   font=("Consolas", 11),
                                                   wrap=tk.WORD,
                                                   state='disabled',
                                                   borderwidth=2,
                                                   relief=tk.GROOVE,
                                                   bg="#ffffff")
        self.resultado.pack(padx=5, pady=5)
        
        footer = tk.Label(main_frame,
                         text="Powered by Flex | Proyecto de Compiladores",
                         font=("Arial", 8),
                         bg=bg_color,
                         fg="#95a5a6")
        footer.pack(side=tk.BOTTOM, pady=(10, 0))
        
        self.verificar_ejecutable()
    
    def limpiar_ejemplo(self, event):
        if self.es_ejemplo:
            self.entrada.delete("1.0", tk.END)
            self.entrada.tag_remove("ejemplo", "1.0", tk.END)
            self.es_ejemplo = False
    
    def verificar_ejecutable(self):
        if not os.path.exists("analizador.exe"):
            respuesta = messagebox.askyesno(
                "Analizador no encontrado",
                "No se encontro el archivo 'analizador.exe'.\n\n"
                "¿Deseas compilarlo ahora?\n\n"
                "Esto requiere tener Flex y GCC instalados."
            )
            if respuesta:
                self.compilar_analizador()
    
    def compilar_analizador(self):
        try:
            self.mostrar_resultado("Compilando analizador lexico...\n")
            self.root.update()
            
            resultado_flex = subprocess.run(
                ["flex", "analizador.l"],
                capture_output=True,
                text=True,
                timeout=10
            )
            
            if resultado_flex.returncode != 0:
                self.mostrar_resultado(
                    "Error al ejecutar Flex:\n" + resultado_flex.stderr
                )
                return
            
            self.mostrar_resultado("Flex ejecutado correctamente\n")
            self.root.update()
            
            resultado_gcc = subprocess.run(
                ["gcc", "lex.yy.c", "-o", "analizador.exe"],
                capture_output=True,
                text=True,
                timeout=10
            )
            
            if resultado_gcc.returncode != 0:
                self.mostrar_resultado(
                    "Error al compilar con GCC:\n" + resultado_gcc.stderr
                )
                return
            
            self.mostrar_resultado("Compilación exitosa!\n\n"
                                 "Ya puedes usar el analizador.")
            
            messagebox.showinfo("Exito", "El analizador se compilo correctamente")
            
        except FileNotFoundError:
            error_msg = (
                "Error: No se encontro Flex o GCC\n\n"
                "Asegurate de tener instalado:\n"
                "- Flex (para analisis lexico)\n"
                "- GCC (compilador de C)\n\n"
                "Si usas MSYS2, instala con:\n"
                "  pacman -S flex gcc"
            )
            self.mostrar_resultado(error_msg)
            messagebox.showerror("Error de compilación", error_msg)
        except Exception as e:
            self.mostrar_resultado(f"Error inesperado: {str(e)}")
    
    def analizar(self):
        expresion = self.entrada.get("1.0", tk.END).strip()
        
        if not expresion or self.es_ejemplo:
            messagebox.showwarning("Advertencia", 
                                  "Por favor ingresa una expresion matematica")
            return
        
        if not os.path.exists("analizador.exe"):
            messagebox.showerror(
                "Error",
                "No se encontro 'analizador.exe'.\n"
                "Primero debes compilar el analizador."
            )
            self.verificar_ejecutable()
            return
        
        try:
            with open("temp_input.txt", "w") as f:
                f.write(expresion)
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo crear archivo temporal:\n{e}")
            return
        
        try:
            resultado = subprocess.run(
                ["./analizador.exe", "temp_input.txt"],
                capture_output=True,
                text=True,
                timeout=5
            )
            
            salida = resultado.stdout
            if resultado.stderr:
                salida += "\nAdvertencias:\n" + resultado.stderr
            
            if salida.strip():
                self.mostrar_resultado(salida)
            else:
                self.mostrar_resultado("No se genero ninguna salida")
                
        except FileNotFoundError:
            error_msg = (
                "Error: No se encontro 'analizador.exe'\n\n"
                "Asegurate de compilar el analizador primero."
            )
            self.mostrar_resultado(error_msg)
            messagebox.showerror("Error", error_msg)
        except subprocess.TimeoutExpired:
            self.mostrar_resultado("Error: El analisis tardo demasiado tiempo")
        except Exception as e:
            self.mostrar_resultado(f"Error: {str(e)}")
        finally:
            if os.path.exists("temp_input.txt"):
                try:
                    os.remove("temp_input.txt")
                except:
                    pass
    
    def limpiar(self):
        self.entrada.delete("1.0", tk.END)
        self.mostrar_resultado("")
        self.es_ejemplo = False
    
    def mostrar_resultado(self, texto):
        self.resultado.config(state='normal')
        self.resultado.delete("1.0", tk.END)
        self.resultado.insert("1.0", texto)
        self.resultado.config(state='disabled')

def main():
    root = tk.Tk()
    app = AnalizadorLexicoGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()