import tkinter as tk
# 以 tk.TK() 類別建立視窗物件
form = tk.Tk()
form.title("Tkinter Grid")
form.geometry("400x300")
# (不可調整大小)
form.resizable(False, False)
#  Grid 使用 sticky='n'
# 左側
left = tk.Frame(form, bg="lightgreen", width=40)
left.grid(row=0, column=0, rowspan=2, sticky="ns")
left.grid_propagate(False)
# 右側
right = tk.Frame(form, bg="lightblue", width=40)
right.grid(row=0, column=2, rowspan=2, sticky="ns")
right.grid_propagate(False)
# 中間 (Center Area)
center_area = tk.Frame(form)
center_area.grid(row=0, column=1, rowspan=2, sticky="nsew")
center_area.columnconfigure(0, weight=1)
# top, middle, bottom
center_area.rowconfigure((0, 2), weight=0)  
center_area.rowconfigure(1, weight=1)  
#  中間區塊
# 上層 (Top - Red)
frame_top = tk.Frame(center_area, bg="red", height=60)
frame_top.grid(row=0, column=0, sticky="ew")
frame_top.grid_propagate(False)
frame_top.columnconfigure((0, 1, 2), weight=1)
# 三個 Label
label_left = tk.Label(frame_top, text="left", bg="white", fg="black")
label_left.grid(row=0, column=0, sticky="n", pady=5)

label_center = tk.Label(frame_top, text="center", bg="white", fg="black")
label_center.grid(row=0, column=1, sticky="n", pady=5)

label_right = tk.Label(frame_top, text="Right", bg="white", fg="black")
label_right.grid(row=0, column=2, sticky="n", pady=5)

# 中層 (Middle - Yellow)
middle_frame = tk.Frame(center_area, bg="yellow")
middle_frame.grid(row=1, column=0, sticky="nsew")

# 下層 (Bottom - Blue)
bottom_frame = tk.Frame(center_area, bg="blue", height=30)
bottom_frame.grid(row=2, column=0, sticky="ew")
bottom_frame.grid_propagate(False)

# 設定權重 (Weight) 是 Grid 佈局自適應大小的關鍵
form.columnconfigure((0, 2), weight=0)  # 左側欄
form.columnconfigure(1, weight=1)  # 中間區域   
form.rowconfigure((0, 1), weight=1)

form.mainloop()
