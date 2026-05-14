import tkinter as tk
from tkinter import messagebox
import os


# --------------------
# ฟังก์ชันหลักสำหรับการคำนวณ
# --------------------
def calc_flow_rate(A, v):
    return A * v


def calc_reynolds(rho, v, D, mu):
    Re = (rho * v * D) / mu
    if Re <= 2000:
        flow = "Laminar Flow"
    elif Re >= 4000:
        flow = "Turbulent Flow"
    else:
        flow = "Transition Flow"
    return Re, flow


def calc_pressure(rho, h):
    GRAVITY = 9.81
    return rho * GRAVITY * h


def calc_velocity(Q, A):
    return Q / A


# --------------------
# สร้างหน้าต่างหลัก
# --------------------
window = tk.Tk()
window.title("Fluid Mechanics Calculator")
window.geometry("850x650")  # ปรับความกว้างขึ้นนิดหน่อยเพื่อให้วางซ้ายขวาได้สวยงาม
window.configure(bg="#2C3E50")

# ระบบจัดการรูปภาพ
images = {}


def load_image(name, filename):
    try:
        images[name] = tk.PhotoImage(file=filename)
    except:
        images[name] = None


load_image("flow_rate", "flow-rate2.gif")
load_image("laminar", "laminar.gif")
load_image("pressure", "ความดัน3.gif")
load_image("velocity", "ความเร็ว3.gif")
load_image("mascot", "โมชิโมโร่3.png")


# --------------------
# ระบบสลับหน้าต่าง (Frame Switching)
# --------------------
def show_menu():
    frame_q.pack_forget()
    frame_v.pack_forget()
    frame_p.pack_forget()
    frame_re.pack_forget()
    main_menu.pack(fill="both", expand=True)


def show_page(page_frame):
    main_menu.pack_forget()
    page_frame.pack(fill="both", expand=True)


def exit_program():
    window.destroy()
    try:
        os.system('python 2030.2.py')
    except:
        pass


# ==========================================
# หน้า MAIN MENU (หน้าหลัก)
# ==========================================
main_menu = tk.Frame(window, bg="#2C3E50")

tk.Label(main_menu, text="Fluid Mechanics Calculator", font=("Arial Bold", 24), bg="#2C3E50", fg="white").pack(pady=40)
tk.Label(main_menu, text="กรุณาเลือกสูตรที่ต้องการคำนวณ", font=("Arial", 14), bg="#2C3E50", fg="white").pack(pady=10)

# ปุ่มเมนู
btn_frame = tk.Frame(main_menu, bg="#2C3E50")
btn_frame.pack(pady=20)

tk.Button(btn_frame, text="1. Flow Rate (อัตราการไหล)", font=("Arial Bold", 14), bg="#A8DADC", width=30, height=2,
          command=lambda: show_page(frame_q)).grid(row=0, column=0, pady=10)
tk.Button(btn_frame, text="2. Flow Velocity (ความเร็วการไหล)", font=("Arial Bold", 14), bg="#A9DFBF", width=30,
          height=2, command=lambda: show_page(frame_v)).grid(row=1, column=0, pady=10)
tk.Button(btn_frame, text="3. Hydrostatic Pressure (ความดัน)", font=("Arial Bold", 14), bg="#F5CBA7", width=30,
          height=2, command=lambda: show_page(frame_p)).grid(row=2, column=0, pady=10)
tk.Button(btn_frame, text="4. Reynolds Number", font=("Arial Bold", 14), bg="#D2B4DE", width=30, height=2,
          command=lambda: show_page(frame_re)).grid(row=3, column=0, pady=10)

tk.Button(main_menu, text="Exit / Back to Main", font=("Arial Bold", 12), bg="#E74C3C", fg="white", width=20,
          command=exit_program).pack(pady=30)


# ==========================================
# ฟังก์ชันสร้างหน้าต่างเนื้อหาแบบ ซ้าย-ขวา
# ==========================================
def create_page(parent_frame, bg_color, title_text, desc_text, img_topic, inputs_list, calc_cmd):
    # แบ่งฝั่งซ้าย (เนื้อหา) และขวา (รูปมาสคอต)
    left_side = tk.Frame(parent_frame, bg=bg_color)
    left_side.pack(side="left", fill="both", expand=True, padx=20, pady=20)

    right_side = tk.Frame(parent_frame, bg=bg_color)
    right_side.pack(side="right", fill="both", expand=True, padx=20, pady=20)

    # --- ฝั่งขวา (ใส่รูปโมชิโมโร่) ---
    if images.get("mascot"):
        tk.Label(right_side, image=images["mascot"], bg=bg_color).pack(expand=True)

    # --- ฝั่งซ้าย (เนื้อหา) ---
    tk.Label(left_side, text=title_text, font=("Arial Bold", 20), bg=bg_color).pack(pady=10)

    if images.get(img_topic):
        tk.Label(left_side, image=images[img_topic], bg=bg_color).pack(pady=5)

    tk.Label(left_side, text=desc_text, font=("Arial", 10), bg=bg_color, wraplength=400, justify="center").pack(pady=10)

    # กรอกข้อมูล
    input_frame = tk.Frame(left_side, bg=bg_color)
    input_frame.pack(pady=10)

    entries = {}
    for i, (lbl_text, var_name) in enumerate(inputs_list):
        tk.Label(input_frame, text=lbl_text, bg=bg_color, font=("Arial", 12)).grid(row=i, column=0, padx=10, pady=5,
                                                                                   sticky="e")
        ent = tk.Entry(input_frame, font=("Arial", 12))
        ent.grid(row=i, column=1, pady=5)
        entries[var_name] = ent

    # แสดงผลลัพธ์
    result_lbl = tk.Label(left_side, text="Result = ", font=("Arial Bold", 14), fg="blue", bg=bg_color)
    result_lbl.pack(pady=15)

    # ปุ่มคำนวณ และ ปุ่มกลับ
    btn_box = tk.Frame(left_side, bg=bg_color)
    btn_box.pack(pady=10)

    tk.Button(btn_box, text="Calculate", font=("Arial Bold", 12), bg="#3498DB", fg="white", width=15,
              command=lambda: calc_cmd(entries, result_lbl)).grid(row=0, column=0, padx=5)
    tk.Button(btn_box, text="Back to Menu", font=("Arial Bold", 12), bg="#95A5A6", fg="white", width=15,
              command=show_menu).grid(row=0, column=1, padx=5)


# ==========================================
# สร้างหน้า 1: Flow Rate
# ==========================================
frame_q = tk.Frame(window, bg="#F1FAEE")


def cmd_q(entries, result_lbl):
    try:
        Q = calc_flow_rate(float(entries['A'].get()), float(entries['v'].get()))
        result_lbl.config(text=f"Q = {Q:.2f} m³/s")
    except:
        messagebox.showerror("Error", "กรุณาใส่ตัวเลขให้ถูกต้อง")


create_page(frame_q, "#F1FAEE", "Flow Rate (Q = A × v)",
            "ปริมาณของของไหลที่ไหลผ่านพื้นที่หน้าตัดของท่อ ณ จุดหนึ่ง ในหนึ่งหน่วยเวลา",
            "flow_rate", [("Area A (m²):", "A"), ("Velocity v (m/s):", "v")], cmd_q)

# ==========================================
# สร้างหน้า 2: Flow Velocity
# ==========================================
frame_v = tk.Frame(window, bg="#E9F5DB")


def cmd_v(entries, result_lbl):
    try:
        v = calc_velocity(float(entries['Q'].get()), float(entries['A'].get()))
        result_lbl.config(text=f"Velocity = {v:.2f} m/s", fg="#229954")
    except:
        messagebox.showerror("Error", "กรุณาใส่ตัวเลขให้ถูกต้อง")


create_page(frame_v, "#E9F5DB", "Velocity (v = Q / A)",
            "ความเร็วของไหลที่แปรผันตามอัตราการไหลและพื้นที่หน้าตัด",
            "velocity", [("Flow Rate Q (m³/s):", "Q"), ("Area A (m²):", "A")], cmd_v)

# ==========================================
# สร้างหน้า 3: Hydrostatic Pressure
# ==========================================
frame_p = tk.Frame(window, bg="#FFF1E6")


def cmd_p(entries, result_lbl):
    try:
        P = calc_pressure(float(entries['rho'].get()), float(entries['h'].get()))
        result_lbl.config(text=f"Pressure = {P:.2f} Pa", fg="#D35400")
    except:
        messagebox.showerror("Error", "กรุณาใส่ตัวเลขให้ถูกต้อง")


create_page(frame_p, "#FFF1E6", "Pressure (P = ρgh)",
            "แรงดันที่ของไหลกระทำต่อหน่วยพื้นที่ผิวสัมผัส",
            "pressure", [("Density ρ (kg/m³):", "rho"), ("Height h (m):", "h")], cmd_p)

# ==========================================
# สร้างหน้า 4: Reynolds Number
# ==========================================
frame_re = tk.Frame(window, bg="#F3E8FF")


def cmd_re(entries, result_lbl):
    try:
        Re, flow = calc_reynolds(float(entries['rho'].get()), float(entries['v'].get()), float(entries['D'].get()),
                                 float(entries['mu'].get()))
        result_lbl.config(text=f"Re = {Re:.2f}\nStatus = {flow}", fg="purple")
    except:
        messagebox.showerror("Error", "กรุณาใส่ตัวเลขให้ถูกต้อง")


create_page(frame_re, "#F3E8FF", "Reynolds Number (Re = ρvD/μ)",
            "ตัวบ่งชี้การเปลี่ยนสถานะการไหล จาก Laminar สู่ Turbulent",
            "laminar", [("Density ρ (kg/m³):", "rho"), ("Velocity v (m/s):", "v"),
                        ("Diameter D (m):", "D"), ("Viscosity μ (Pa·s):", "mu")], cmd_re)

# --------------------
# เริ่มต้นโปรแกรมด้วยการโชว์หน้า Main Menu
# --------------------
show_menu()
window.mainloop()