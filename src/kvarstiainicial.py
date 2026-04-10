#pip install tk
#pip install customtkinter
#pip install cryptography
#pip install auto-py-to-exe

import tkinter as tk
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
    if var1.get()==1:
        motor="SQL"
        driver="SQL Server"
        server=textin_server.get()
        database=textin_database.get()
        uid=textin_uid.get()
        pwd=textin_pwd.get()
        api_openai=textin_apikey.get()

        if server.strip() == "":
                messagebox.showwarning("Campo vacio", "Por favor ingrese el dato de 'Servidor de Base de Datos'.")
        elif database.strip()=="":
                messagebox.showwarning("Campo vacio", "Por favor ingrese el dato de 'Nombre Base de Datos'.")
        elif uid.strip()=="":
                messagebox.showwarning("Campo vacio", "Por favor ingrese el dato de 'Usuario Conexión'.")
        elif pwd.strip()=="":
                messagebox.showwarning("Campo vacio", "Por favor ingrese el dato de 'Clave Conexión'.")
        elif api_openai.strip()=="":
                messagebox.showwarning("Campo vacio", "Por favor ingrese el dato de 'APIKEY'.")
        else:
                messagebox.showinfo("Confirmación", "¡Todos los datos de conexión a Base de Datos SQL Server ingresados con éxito!")
                
                clave = Fernet.generate_key()
                fernet = Fernet(clave)
                
             
                uid_enc=fernet.encrypt(uid.encode()).decode()
                pwd_enc=fernet.encrypt(pwd.encode()).decode()
                api_openai_enc=fernet.encrypt(api_openai.encode()).decode()
                clavetexto = clave.decode()
                
                
                variables = {
                "API_OPENAI":api_openai_enc,
                "MOTOR":motor ,
                "DRIVER":driver,
                "SERVER":server,
                "DATABASE":database ,
                "UID":uid_enc,
                "PWD":pwd_enc,
                "TKN":clavetexto
                            }
                
                with open('.env', 'w') as f:
                    for key, value in variables.items():
                        f.write(f"{key}={value}\n")

    if var2.get()==1:
        motor="ORA"
        uid=textin_uid.get()
        pwd=textin_pwd.get()
        hostname=textin_hostname.get()
        port=textin_port.get()
        servicename=textin_servicename.get()
        api_openai=textin_apikey.get()

        if servicename.strip() == "":
                messagebox.showwarning("Campo vacio", "Por favor ingrese el dato de 'Nombre del Servicio'.")
        elif port.strip()=="":
                messagebox.showwarning("Campo vacio", "Por favor ingrese el dato de 'Puerto'.")
        elif hostname.strip()=="":
                messagebox.showwarning("Campo vacio", "Por favor ingrese el dato de 'Nombre del Host'.")
        elif uid.strip()=="":
                messagebox.showwarning("Campo vacio", "Por favor ingrese el dato de 'Usuario Conexión'.")
        elif pwd.strip()=="":
                messagebox.showwarning("Campo vacio", "Por favor ingrese el dato de 'Clave Conexión'.")
        elif api_openai.strip()=="":
                messagebox.showwarning("Campo vacio", "Por favor ingrese el dato de 'APIKEY'.")
       
        else:

                messagebox.showinfo("Confirmación", "¡Todos los datos de conexión a Base de Datos ORACLE ingresados con éxito!")

                clave = Fernet.generate_key()
                fernet = Fernet(clave)

                uid_enc=fernet.encrypt(uid.encode()).decode()
                pwd_enc=fernet.encrypt(pwd.encode()).decode()
                api_openai_enc=fernet.encrypt(api_openai.encode()).decode()
                hostname_enc=fernet.encrypt(hostname.encode()).decode()
                clavetexto = clave.decode()

                variables = {
                    "API_OPENAI":api_openai_enc,
                    "MOTOR":motor,
                    "UID":uid_enc,
                    "PWD":pwd_enc,
                    "HOSTNAME":hostname_enc,
                    "PORT":port ,
                    "SERVICENAME":servicename,
                    "TKN":clavetexto
                            }

                with open('.env', 'w') as f:
                    for key, value in variables.items():
                        f.write(f"{key}={value}\n")
        



        


def print_selection():
    if var2.get()==0 and  var1.get() == 0:
        button_gen.config(state=tk.DISABLED)
        textin_apikey.config(state=tk.DISABLED)
        textin_uid.config(state=tk.DISABLED)
        textin_pwd.config(state=tk.DISABLED)

    if var2.get()==1:
        textin_servicename.config(state=tk.NORMAL)
        textin_port.config(state=tk.NORMAL)
        textin_hostname.config(state=tk.NORMAL)
        textin_uid.config(state=tk.NORMAL)
        textin_pwd.config(state=tk.NORMAL)
        c1.config(state=tk.DISABLED)
        button_gen.config(state=tk.NORMAL)
        textin_apikey.config(state=tk.NORMAL)
    
    if var2.get()==0:
        textin_servicename.config(state=tk.DISABLED)
        textin_port.config(state=tk.DISABLED)
        textin_hostname.config(state=tk.DISABLED)
        c1.config(state=tk.NORMAL)    
    

    if var1.get() == 1:
        #textin_servicename.config(state=tk.NORMAL)
        #textin_port.config(state=tk.NORMAL)
        #textin_hostname.config(state=tk.NORMAL)
        #textin_uidora.config(state=tk.NORMAL)
        #textin_pwdora.config(state=tk.NORMAL)
        #c2.config(state=tk.NORMAL)
        #textin_servicename.config(state=tk.DISABLED)
        #textin_port.config(state=tk.DISABLED)
        #textin_hostname.config(state=tk.DISABLED)
        #textin_uidora.config(state=tk.DISABLED)
        #textin_pwdora.config(state=tk.DISABLED)
        textin_server.config(state=tk.NORMAL)
        textin_database.config(state=tk.NORMAL)
        textin_uid.config(state=tk.NORMAL)
        textin_pwd.config(state=tk.NORMAL)
        c2.config(state=tk.DISABLED)
        button_gen.config(state=tk.NORMAL)
        textin_apikey.config(state=tk.NORMAL)

    if var1.get() == 0:
        #textin_servicename.config(state=tk.NORMAL)
        #textin_port.config(state=tk.NORMAL)
        #textin_hostname.config(state=tk.NORMAL)
        #textin_uidora.config(state=tk.NORMAL)
        #textin_pwdora.config(state=tk.NORMAL)
        #c2.config(state=tk.NORMAL)
        #textin_servicename.config(state=tk.DISABLED)
        #textin_port.config(state=tk.DISABLED)
        #textin_hostname.config(state=tk.DISABLED)
        #textin_uidora.config(state=tk.DISABLED)
        #textin_pwdora.config(state=tk.DISABLED)
        textin_server.config(state=tk.DISABLED)
        textin_database.config(state=tk.DISABLED)
        c2.config(state=tk.NORMAL)

def on_mouse_enter(event):
    button_gen.config(bg='Black', fg='gold')

def on_mouse_leave(event):
    button_gen.config(bg='gold', fg='navy')



#Crea una nueva ventana principal utilizando la clase CTk() de CustomTkinter. 
window  =  tk.Tk ()



"""Establece la geometría de la ventana con un ancho de 1100 píxeles, una altura de 660 píxeles y la posición 
en la pantalla con un desplazamiento de 100 píxeles desde el borde izquierdo y 20 píxeles desde el borde superior."""

window.geometry('925x700+100+20')

#Establece el titulo de la ventana
window.title ('Kvarstia')

#configura el color de fondo de la ventana principal en blanco
window.config(bg ='White')

"""Configura la ventana para que no sea redimensionable en ninguna dirección (ni en ancho ni en altura). Esto significa que
 el usuario no podrá cambiar el tamaño de la ventana"""

window.resizable(width=False, height=False)

path_img_sqlserver=resource_path('imgsqlserver.png')
path_img_ora=resource_path('imgoracle.png')
path_img_openai=resource_path('openai.png')
path_img_dw=resource_path('dw1.png')


#img_sqlserver  = tk.PhotoImage(file='imgsqlserver.png' )
#img_ora = tk.PhotoImage(file ='imgoracle.png' )
#img_openai = tk.PhotoImage(file ='openai.png' )
#img_dw = tk.PhotoImage(file ='dw1.png' )

img_sqlserver  = tk.PhotoImage(file=path_img_sqlserver )
img_ora = tk.PhotoImage(file =path_img_ora )
img_openai = tk.PhotoImage(file =path_img_openai )
img_dw = tk.PhotoImage(file =path_img_dw )

#logica checkbox
var1=tk.IntVar(value=0)
var2=tk.IntVar(value=0)

#imagen de fondo
background_label = tk.Label(window, image=img_dw)
background_label.place(x=0, y=0, relwidth=1, relheight=1) 

c1 = tk.Checkbutton(window, text='SQL Server',variable=var1, onvalue=1, offvalue=0, command=print_selection,font=('Italic' , 14),width=16)
c1.place(x=95,y=69)

c2 = tk.Checkbutton(window, text='Oracle',variable=var2, onvalue=1, offvalue=0, command=print_selection,font=('Italic' , 14),width=16)
c2.place(x=588,y=69)

#Texto motor BD
#L1 = tk.Label(window, text="MOTOR BD:", font=('Italic' , 14,'bold'), fg='Black', bg='White')
#L1.place(x=330,y=10)

#imagenes ora y sql
lbl_img_sqlserver = tk.Label(window, image=img_sqlserver, bg="White",)
lbl_img_sqlserver.place(x=97,y=100)

lbl_img_ora = tk.Label(window, image=img_ora, bg="White",height=78)
lbl_img_ora.place(x=590,y=103)

lbl_img_openai = tk.Label(window, image=img_openai, bg="White",)
lbl_img_openai.place(x=362,y=440)

#********seccion usuario y contraseña general********


textin_uid  =  tk.Entry(window,show="•",state=tk.DISABLED,width=33)
textin_uid.place(x=430,y=334)


textin_pwd  = tk.Entry(window,show="•",state=tk.DISABLED,width=35)
textin_pwd.place(x=416,y=374)

ltextuid = tk.Label(window, text="Usuario Conexión:", font=('Italic' , 11), fg='Black', bg='White')
ltextuid.place(x=300,y=334)

ltextpwd = tk.Label(window, text="Clave Conexión:", font=('Italic' , 11), fg='Black', bg='White')
ltextpwd.place(x=300,y=374)

#****************seccion sql*******************++
textin_server  =  tk.Entry(window,state=tk.DISABLED,width=30)
textin_server.place(x=230,y=218)

textin_database  = tk.Entry(window,state=tk.DISABLED,width=30)
textin_database.place(x=228,y=258)



ltextserver = tk.Label(window, text="Servidor Base de Datos:", font=('Italic' , 11), fg='Black', bg='White')
ltextserver.place(x=60,y=216)

ltextdatabase = tk.Label(window, text="Nombre Base de Datos:", font=('Italic' , 11), fg='Black', bg='White')
ltextdatabase.place(x=60,y=256)



#****************seccion ora******************++

textin_servicename =  tk.Entry(window,state=tk.DISABLED,width=24)
textin_servicename.place(x=695,y=215)

textin_port  = tk.Entry(window,state=tk.DISABLED,width=39)
textin_port.place(x=606,y=256)


textin_hostname  =  tk.Entry(window,show="•",state=tk.DISABLED,width=28)
textin_hostname.place(x=671,y=294)


ltextservicename = tk.Label(window, text="Nombre del Servicio:", font=('Italic' , 11), fg='Black', bg='White')
ltextservicename.place(x=550,y=213)

ltextport = tk.Label(window, text="Puerto:", font=('Italic' , 11), fg='Black', bg='White')
ltextport.place(x=550,y=253)

ltexthostname = tk.Label(window, text="Nombre del Host:", font=('Italic' , 11), fg='Black', bg='White')
ltexthostname.place(x=550,y=291)


#seccion openai
textin_apikey =  tk.Entry(window,show="•",width=59,state=tk.DISABLED)
textin_apikey.place(x=320,y=520)

ltextapikey = tk.Label(window, text="APIKEY:", font=('Italic' , 11), fg='Black', bg='White')
ltextapikey.place(x=252,y=520)

#boton de generacion 

button_gen  = tk.Button( window, image=None,compound ='left', text='GENERAR .ENV', font=('italic', 12,'bold'), fg='navy', bg = 'gold' , command=pulsar_boton, width=20,
                           height=2, relief='flat', borderwidth=0, state=tk.DISABLED)
button_gen.place(x=362,y=560)

button_gen.bind("<Enter>",on_mouse_enter)
button_gen.bind("<Leave>", on_mouse_leave)
window.mainloop()