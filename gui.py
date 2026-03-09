import tkinter as tk
from tkinter import messagebox, filedialog
from gear_optimizer import optimize_gear
import pandas as pd

def run_opt():
    try:
        T = float(entry_T.get())
        i = float(entry_i.get())
    except:
        result.set("⚠ 请输入正确的数值！")
        return

    multi = var_multi.get()
    m, z1, z2, b, V = optimize_gear(T, i, multi_objective=multi)

    # 更新结果显示
    result.set(
        f"最优齿轮参数:\n"
        f"模数 m = {m}\n"
        f"小齿轮 z1 = {z1}, 大齿轮 z2 = {z2}\n"
        f"齿宽 b = {b:.2f} mm\n"
        f"体积 V = {V:.2f}"
    )
    # 保存到全局字典，方便保存按钮使用
    global last_result
    last_result = {"T": T, "i": i, "m": m, "z1": z1, "z2": z2, "b": b, "V": V, "多目标": multi}

def clear_all():
    entry_T.delete(0, tk.END)
    entry_i.delete(0, tk.END)
    result.set("")

def save_result():
    if not last_result:
        messagebox.showwarning("提示","请先运行优化生成结果")
        return
    file_path = filedialog.asksaveasfilename(defaultextension=".xlsx",
                                             filetypes=[("Excel 文件","*.xlsx")])
    if file_path:
        df = pd.DataFrame([last_result])
        df.to_excel(file_path, index=False)
        messagebox.showinfo("保存成功", f"结果已保存到 {file_path}")

# ------------------ 主窗口 ------------------
root = tk.Tk()
root.title("齿轮传动优化设计软件")
root.geometry("550x400")
root.resizable(False, False)

# 输入框
frame_input = tk.Frame(root, padx=20, pady=20)
frame_input.pack()

tk.Label(frame_input, text="传递转矩 T (N·mm)", font=("Arial",12)).grid(row=0,column=0,sticky="w", pady=10)
entry_T = tk.Entry(frame_input, width=25, font=("Arial",12))
entry_T.grid(row=0,column=1, pady=10)

tk.Label(frame_input, text="传动比 i", font=("Arial",12)).grid(row=1,column=0,sticky="w", pady=10)
entry_i = tk.Entry(frame_input, width=25, font=("Arial",12))
entry_i.grid(row=1,column=1, pady=10)

# 多目标选择
var_multi = tk.BooleanVar()
chk_multi = tk.Checkbutton(frame_input, text="多目标优化（体积最小 + 寿命最大）", variable=var_multi, font=("Arial",12))
chk_multi.grid(row=2, column=0, columnspan=2, pady=10)

# 按钮
frame_btn = tk.Frame(root, pady=10)
frame_btn.pack()
btn_run = tk.Button(frame_btn, text="开始优化", command=run_opt, bg="#4da6ff", fg="white", font=("Arial",12), width=15)
btn_run.grid(row=0, column=0, padx=10)

btn_clear = tk.Button(frame_btn, text="清空", command=clear_all, bg="#ff9933", fg="white", font=("Arial",12), width=10)
btn_clear.grid(row=0, column=1, padx=10)

btn_save = tk.Button(frame_btn, text="保存结果", command=save_result, bg="#33cc33", fg="white", font=("Arial",12), width=15)
btn_save.grid(row=0, column=2, padx=10)

# 输出框
frame_output = tk.Frame(root, padx=20, pady=10)
frame_output.pack()
result = tk.StringVar()
tk.Label(frame_output, textvariable=result, fg="blue", font=("Arial",12), justify="left").pack()

# 全局保存结果
last_result = {}

root.mainloop()
