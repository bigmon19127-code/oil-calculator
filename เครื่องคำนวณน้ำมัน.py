import streamlit as st

# 1. ตั้งค่าหน้าเว็บ (ส่วนที่พี่ทำไว้ดีแล้ว)
st.set_page_config(page_title="คำนวณค่าเดินทาง", page_icon="🚗")

# 2. ส่วนหัวของแอป
st.title("🚗 คำนวณค่าเดินทาง (น้ำมัน & EV)")
st.subheader("สำหรับสมาชิกโดยพี่บิ๊ก")

# 3. เมนูเลือกประเภทรถ (เพิ่มเข้ามาใหม่เพื่อให้สมาชิกเลือกได้)
vehicle_type = st.radio("เลือกประเภทรถของท่าน:", ["รถน้ำมัน", "รถไฟฟ้า (EV)"])

# 4. สร้างกล่องใส่ข้อมูล
with st.container():
    dist = st.number_input("ระยะทางเดินทาง (กม.)", min_value=0.0, step=1.0)
    
    if vehicle_type == "รถน้ำมัน":
        # ส่วนของรถน้ำมัน (โค้ดเดิมของพี่)
        cons = st.number_input("อัตรากินน้ำมัน (กม./ลิตร)", min_value=0.0, step=0.1)
        price = st.number_input("ราคาน้ำมันปัจจุบัน (บาท/ลิตร)", min_value=0.0, step=0.1)
    else:
        # ส่วนของรถไฟฟ้า (เพิ่มใหม่)
        cons = st.number_input("อัตรากินไฟ (กม./หน่วย หรือ km/kWh)", min_value=0.0, step=0.1)
        price = st.number_input("ราคาค่าไฟต่อหน่วย (บาท/หน่วย)", min_value=0.0, step=0.1)

# 5. ปุ่มคำนวณ
if st.button("ผลการคำนวณ"):
    if cons > 0:
        units_used = dist / cons
        total = units_used * price
        
        # แสดงผลลัพธ์แบบเด่นๆ ตามสไตล์พี่บิ๊ก
        if vehicle_type == "รถน้ำมัน":
            st.success(f"💰 ต้องจ่ายค่าน้ำมัน: {total:,.2f} บาท")
            st.info(f"⛽ ใช้น้ำมันไปทั้งหมด: {units_used:,.2f} ลิตร")
        else:
            st.success(f"💰 ต้องจ่ายค่าไฟ: {total:,.2f} บาท")
            st.info(f"🔋 ใช้ไฟฟ้าไปทั้งหมด: {units_used:,.2f} หน่วย")
    else:
        st.error("กรุณากรอกอัตราการสิ้นเปลืองให้ถูกต้องครับพี่บิ๊ก")

# 6. ส่วนท้ายแอป
st.caption("พัฒนาโดยพี่บิ๊ก DIY | ขอบคุณสมาชิกที่ติดตามครับ")
