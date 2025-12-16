import tkinter as tk
# 以 tk.TK() 類別建立視窗物件
form = tk.Tk()
form.title("Tkinter Pack 佈局")
form.geometry("400x300")
# (不可調整大小)
form.resizable(False, False)
#  1. 建立標題列 Frame
#  左側欄
left = tk.Frame(form, bg="lightgreen", width=40)
#  將 Frame 放到左側，y垂直填滿    
left.pack(side="left", fill="y")
# 【關鍵】關閉 pack_propagate，讓 Frame 維持 不隨內部 Label 縮小
left.pack_propagate(False)
#  右側欄
right = tk.Frame(form, bg="lightblue", width=40)
right.pack(side="right", fill="y")
right.pack_propagate(False)
# 中間主要區域
center_area = tk.Frame(form)
center_area.pack(side="left", fill="both", expand=True)

# 上層（紅）
frame_top = tk.Frame(center_area, bg="red", height=60)
frame_top.pack(side="top", fill="x")
frame_top.pack_propagate(False)

# 中層（黃）
middle_frame = tk.Frame(center_area, bg="yellow")
middle_frame.pack(side="top", fill="both", expand=True)

# 下層（藍）
bottom_frame = tk.Frame(center_area, bg="blue", height=30)
bottom_frame.pack(side="bottom", fill="x")
bottom_frame.pack_propagate(False)
# 將 Label 放入這個 frame_top 中，而不是直接放入 form
label_left = tk.Label(frame_top, text="left", bg="white", fg="black")
label_left.pack(side="left", padx=40, pady=5, anchor="n")

label_center = tk.Label(frame_top, text="center", bg="white", fg="black")
label_center.pack(side="left", padx=31, pady=5, anchor="n")

label_right = tk.Label(frame_top, text="Right", bg="white", fg="black")
label_right.pack(side="left", padx=40, pady=5, anchor="n")

form.mainloop()
