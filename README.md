# [Tkinter 佈局]()

```
熟悉 Python Tkinter 的三種佈局管理：Pack、Grid 與 Place。
```
## Tkinter 中最常用的三個基本元件

### 1. Label (標籤)
```
# 建立一個顯示文字的 Label
label = tk.Label(
    form, text="我是標籤", 
    bg="lightyellow", fg="black", 
    font=("Arial", 14))
label.pack()  # 放到視窗上

```

### 2.Button (按鈕)
```
def say_hello():
    print("你按下了按鈕！")
# 建立一個按鈕，點擊後執行 say_hello 函式
btn = tk.Button(form, text="點我", bg="#dddddd", command=say_hello)
btn.pack(pady=10)
```
### 3.Frame (容器/框架)
```# 建立一個 Frame (容器)，背景設為紅色以便觀察
frame_top = tk.Frame(
    form, bg='red', 
    height=50)
frame_top.pack(side="top", fill="x")

# 將 Label 放入這個 frame_top 中，而不是直接放入 form
lbl_in_frame = tk.Label(
    frame_top, 
    text="我在 Frame 裡面", 
    bg="white")
lbl_in_frame.pack()

```
## Tkinter 提供了 3 種佈局方法

### 1. [Pack](tk_pack.py)

* pack：適用於簡單的垂直或水平「切割」佈局，依照程式碼順序排列。
  * side, anchor, expand,...

### 2.  [grid](tk_grid.py)

* grid：適用於表格佈局，需要精確控制元素在列 (row) 和欄 (column) 中的位置。
   * row=0, column=2, rowspan、columnspan...

### 3. [Place](tk_place.py)
* place：適用於想精確控制元素位置 (x, y) 和大小，需要相對自由的佈局。
  * X,y, 