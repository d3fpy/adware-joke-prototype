import tkinter as tk
from tkinter import ttk,messagebox
from tkinter.messagebox import showerror
from PIL import Image, ImageTk

root = tk.Tk()
root.title("Специальное предложение! Установка: Курицы [РЕКЛАМА] ")
root.geometry("750x500")

btn_frame = ttk.Frame(root)
btn_frame.pack(side="bottom", pady=30)

# **/

pil_image = Image.open("assets/reference.jpg")
pil_image = pil_image.resize((700, 350))

# **/
tk_image = ImageTk.PhotoImage(pil_image)
label = tk.Label(root, image=tk_image)
label.pack()

pb = ttk.Progressbar(root, orient="horizontal", length=400, mode="determinate", maximum=100)
pb.pack(pady=20)


def new_install():
    btn_install.config(state="disabled")
    
    if pb["value"] < 100:
        pb["value"] += 2
        root.after(100, new_install)
    else:
      messagebox.showinfo("Мастер установки рекомендованного ПО: Готово!", "файлы распакованы под кроватью. двepь удалена для освобождения места. не оборaчuвaйmecь, чтобы завершить настройку")
      root.destroy()
          
def decline_info():
   showerror(title="Ошибка", message="Внимание! Сбой четверга")        
          
btn_install = ttk.Button(btn_frame, text="УСТАНОВИТЬ", command=new_install)
btn_close = ttk.Button(btn_frame, text="ОТМЕНА", command=decline_info)

btn_install.pack(side="left", padx=25)
btn_close.pack(side="left", padx=25)

root.resizable(False, False)
root.mainloop()   
