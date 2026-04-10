#pip install tk
#pip install customtkinter
#pip install cryptography
#pip install auto-py-to-exe

import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from cryptography.fernet import Fernet
import os 
import sys

def resource_path(relative_path):
  
    try:
        #PyInstaller creates a temp folder and stores path in _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

def pulsar_boton():
         
        if var3.get()==1:
            
                    provider="OPENAI"
                    model=combo.get()
                    api_openai=textin_apikey.get()
        
                    if model.strip()=="":
                            messagebox.showwarning("Campo vacio", "Por favor ingrese el dato de 'Modelo'.")
                    elif api_openai.strip()=="":
                            messagebox.showwarning("Campo vacio", "Por favor ingrese el dato de 'APIKEY'.")
                    else:
                    
                    
                            clave = Fernet.generate_key()
                            fernet = Fernet(clave)
                            api_openai_enc=fernet.encrypt(api_openai.encode()).decode()
                            clavetexto = clave.decode()
                            
                        
                            variables = {
                            "API_KEY":api_openai_enc,
                            "TKN":clavetexto,
                            "PROVIDER":provider,
                            "MODEL":model
                                        }
                            
                            with open('.env', 'w') as f:
                                for key, value in variables.items():
                                    f.write(f"{key}={value}\n")
                            
                            messagebox.showinfo("Proceso Exitoso", "¡Todos los datos de conexión ingresados con exito!")

        elif var4.get()==1:
                    provider="GROQ"
                    model=combo.get()
                    api_openai=textin_apikey.get()
        
                    if model.strip()=="":
                            messagebox.showwarning("Campo vacio", "Por favor ingrese el dato de 'Modelo'.")
                    elif api_openai.strip()=="":
                            messagebox.showwarning("Campo vacio", "Por favor ingrese el dato de 'APIKEY'.")
                    else:
                    
                    
                            clave = Fernet.generate_key()
                            fernet = Fernet(clave)
                            
                        
                            api_openai_enc=fernet.encrypt(api_openai.encode()).decode()
                            clavetexto = clave.decode()
                            
                        
                            variables = {
                            "API_KEY":api_openai_enc,
                            "TKN":clavetexto,
                            "PROVIDER":provider,
                            "MODEL":model
                                        }
                            
                            with open('.env', 'w') as f:
                                for key, value in variables.items():
                                    f.write(f"{key}={value}\n")
                            
                            messagebox.showinfo("Proceso Exitoso", "¡Todos los datos de conexión ingresados con exito!")
        elif var3.get()==0 and var4.get()==0:
                    messagebox.showwarning("No ha seleccionado su proveedor de IA", "Por favor seleccione el proveedor de IA (OpenAI o Groq).")

def print_selection():
    if var3.get()==0 and  var4.get() == 0:
        textin_apikey.delete(0, tk.END)
        combo.delete(0, tk.END)
        textin_apikey.config(state=tk.DISABLED)
        combo.configure(state="disabled")

    if var3.get()==1:
          c4.config(state=tk.DISABLED)
          button_gen.config(state=tk.NORMAL)
          textin_apikey.config(state=tk.NORMAL)
          combo.configure(state="enable")
          combo['values'] = ['gpt-4o','gpt-4-turbo','gpt-4','gpt-3.5-turbo-0125']
    else:
          c4.config(state=tk.NORMAL)
    
    if var4.get()==1:
          c3.config(state=tk.DISABLED)
          button_gen.config(state=tk.NORMAL)
          textin_apikey.config(state=tk.NORMAL)
          combo.configure(state="enable")
          combo['values'] = ['llama-3.3-70b-versatile','llama-3.1-8b-instant','gemma2-9b-it']
    else:
          c3.config(state=tk.NORMAL)
          

    
def on_mouse_enter(event):
    button_gen.config(bg='Black', fg='gold')

def on_mouse_leave(event):
    button_gen.config(bg='gold', fg='navy')



#Crea una nueva ventana principal utilizando la clase CTk() de CustomTkinter. 
window  =  tk.Tk ()



"""Establece la geometría de la ventana con un ancho de 1100 píxeles, una altura de 660 píxeles y la posición 
en la pantalla con un desplazamiento de 100 píxeles desde el borde izquierdo y 20 píxeles desde el borde superior."""

window.geometry('925x400+100+20')

#Establece el titulo de la ventana
window.title ('Kactusiavars')

#configura el color de fondo de la ventana principal en blanco
window.config(bg ='White')

"""Configura la ventana para que no sea redimensionable en ninguna dirección (ni en ancho ni en altura). Esto significa que
 el usuario no podrá cambiar el tamaño de la ventana"""

window.resizable(width=False, height=False)

path_img_openai=resource_path('openai.png')
path_img_dw=resource_path('dw2.png')
path_img_groq=resource_path('groq.png')


#img_sqlserver  = tk.PhotoImage(file='imgsqlserver.png' )
#img_ora = tk.PhotoImage(file ='imgoracle.png' )
#img_openai = tk.PhotoImage(file ='openai.png' )
#img_dw = tk.PhotoImage(file ='dw1.png' )

img_openai = tk.PhotoImage(file =path_img_openai )
img_dw = tk.PhotoImage(file =path_img_dw )
img_groq = tk.PhotoImage(file =path_img_groq )

#logica checkbox
var1=tk.IntVar(value=0)
var2=tk.IntVar(value=0)
var3=tk.IntVar(value=0)
var4=tk.IntVar(value=0)

#imagen de fondo
background_label = tk.Label(window, image=img_dw)
background_label.place(x=0, y=0, relwidth=1, relheight=1) 

c3 = tk.Checkbutton(window, text='Open AI',variable=var3, onvalue=1, offvalue=0, command=print_selection,font=('Italic' , 14),width=16)
c3.place(x=97,y=120)

c4 = tk.Checkbutton(window, text='Groq',variable=var4, onvalue=1, offvalue=0, command=print_selection,font=('Italic' , 14),width=10)
c4.place(x=650,y=120)

combo = ttk.Combobox( state="readonly")
combo.configure(state="disabled")
combo.place(x=410, y=230)

lbl_img_openai = tk.Label(window, image=img_openai, bg="White",)
lbl_img_openai.place(x=99,y=150)

lbl_img_groq = tk.Label(window, image=img_groq, bg="White",)
lbl_img_groq.place(x=650,y=150)

lmodel = tk.Label(window, text="Modelo:", font=('Italic' , 11), fg='Black', bg='White')
lmodel.place(x=450,y=200)

#seccion openai
textin_apikey =  tk.Entry(window,show="•",width=59,state=tk.DISABLED)
textin_apikey.place(x=320,y=280)

ltextapikey = tk.Label(window, text="APIKEY:", font=('Italic' , 11), fg='Black', bg='White')
ltextapikey.place(x=252,y=280)

#boton de generacion 

button_gen  = tk.Button( window, image=None,compound ='left', text='GENERAR .ENV', font=('italic', 12,'bold'), fg='navy', bg = 'gold' , command=pulsar_boton, width=20,
                           height=2, relief='flat', borderwidth=0, state=tk.DISABLED)
button_gen.place(x=362,y=320)

button_gen.bind("<Enter>",on_mouse_enter)
button_gen.bind("<Leave>", on_mouse_leave)
window.mainloop()