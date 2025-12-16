import tkinter as tk

form = tk.Tk()
form.title("Tkinter Place")
form.geometry("400x300")
form.resizable(False, False)
# 左側
left = tk.Frame(form, bg="lightgreen")
left.place(relx=0, rely=0, relwidth=0.1, relheight=1)
# 右側
right_sidebar = tk.Frame(form, bg="lightblue")
right_sidebar.place(relx=1 - 0.1, rely=0, relwidth=0.1, relheight=1)
# 上層 
frame_top = tk.Frame(form, bg="red")
frame_top.place(relx=0.1, rely=0, relwidth=1 - 2 * 0.1, relheight=0.2)
# 中層
middle_frame = tk.Frame(form, bg="yellow")
middle_frame.place(relx=0.1, rely=0.2, relwidth=1 - 2 * 0.1, relheight=0.7)
# 下層 
bottom_frame = tk.Frame(form, bg="blue")
bottom_frame.place(relx=0.1, rely=0.1 + 0.7, relwidth=1 - 2 * 0.1, relheight=0.1)
# labels in frame_top
label_left = tk.Label(frame_top, text="left", bg="white", fg="black")
label_left.place(relx=0.15, rely=0.1, anchor="n")

label_center = tk.Label(frame_top, text="center", bg="white", fg="black")
label_center.place(relx=0.50, rely=0.1, anchor="n")

label_right = tk.Label(frame_top, text="Right", bg="white", fg="black")
label_right.place(relx=0.85, rely=0.1, anchor="n")


form.mainloop()  # 等待處理事件保持視窗執行