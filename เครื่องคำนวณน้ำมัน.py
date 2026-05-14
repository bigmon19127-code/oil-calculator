import streamlit as st

# 1. ตั้งค่าหน้าเว็บ
st.set_page_config(page_title="คำนวณค่าเดินทาง", page_icon="🚗")

# 2. ส่วนหัวของแอป
st.title("🚗 คำนวณค่าเดินทาง (น้ำมัน & EV)")
st.subheader("สำหรับสมาชิกโดยพี่บิ๊ก")

# 3. เมนูเลือกประเภทรถ
vehicle_type = st.radio("เลือกประเภทรถของท่าน:", ["รถน้ำมัน", "รถไฟฟ้า (EV)"])

# 4. สร้างกล่องใส่ข้อมูล
with st.container():
    dist = st.number_input("ระยะทางเดินทาง (กม.)", min_value=0.0, step=1.0)
    
    if vehicle_type == "รถน้ำมัน":
        cons = st.number_input("อัตรากินน้ำมัน (กม./ลิตร)", min_value=0.0, step=0.1)
        price = st.number_input("ราคาน้ำมันปัจจุบัน (บาท/ลิตร)", min_value=0.0, step=0.1)
    else:
        # ปรับให้กรอกตามหน้าจรรถ EV: "ใช้ไฟกี่หน่วย ต่อ 100 กม."
        ev_cons = st.number_input("อัตรากินไฟ (หน่วยต่อ 100 กม.)", min_value=0.0, step=0.1)
        price = st.number_input("ราคาค่าไฟต่อหน่วย (บาท/หน่วย)", min_value=0.0, step=0.1)

# 5. ปุ่มคำนวณ
if st.button("ผลการคำนวณ"):
    if vehicle_type == "รถน้ำมัน":
        if cons > 0:
            units_used = dist / cons
            total = units_used * price
            st.success(f"💰 ต้องจ่ายค่าน้ำมัน: {total:,.2f} บาท")
            st.info(f"⛽ ใช้น้ำมันไปทั้งหมด: {units_used:,.2f} ลิตร")
        else:
            st.error("กรุณากรอกอัตราการกินน้ำมันให้ถูกต้องครับ")
    else:
        # สูตรคำนวณสำหรับรถไฟฟ้าแบบใหม่: (ระยะทาง / 100) * อัตรากินไฟต่อ 100 กม.
        if ev_cons > 0:
            units_used = (dist / 100) * ev_cons
            total = units_used * price
            st.success(f"💰 ต้องจ่ายค่าไฟ: {total:,.2f} บาท")
            st.info(f"🔋 ใช้ไฟฟ้าไปทั้งหมด: {units_used:,.2f} หน่วย (kWh)")
        else:
            st.error("กรุณากรอกอัตราการกินไฟให้ถูกต้องครับ")

# 6. ส่วนท้ายแอป
st.caption("พัฒนาโดยพี่บิ๊ก DIY | ขอบคุณสมาชิกที่ติดตามครับ")
