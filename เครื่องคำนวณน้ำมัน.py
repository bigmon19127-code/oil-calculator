import streamlit as st

# ตั้งค่าหน้าเว็บให้ดูดีบนมือถือ
st.set_page_config(page_title="คำนวณค่าน้ำมันรถ", page_icon="🚗")

# ส่วนหัวของแอป
st.title("🚗 คำนวณค่าน้ำมันรถ")
st.subheader("สำหรับสมาชิกโดยพี่บิ๊ก")

# สร้างกล่องใส่ข้อมูล
with st.container():
    dist = st.number_input("ระยะทางเดินทาง (กม.)", min_value=0.0, step=1.0)
    cons = st.number_input("อัตรากินน้ำมัน (กม./ลิตร)", min_value=0.0, step=0.1)
    price = st.number_input("ราคาน้ำมันปัจจุบัน (บาท/ลิตร)", min_value=0.0, step=0.1)

# ปุ่มคำนวณ
if st.button("คำนวณผล"):
    if cons > 0:
        fuel_used = dist / cons
        total = fuel_used * price
        
        # แสดงผลลัพธ์แบบเด่นๆ
        st.success(f"### 💰 ต้องจ่ายค่าน้ำมัน: {total:,.2f} บาท")
        st.info(f"⛽ ใช้น้ำมันไปทั้งหมด: {fuel_used:.2f} ลิตร")
    else:
        st.error("กรุณากรอกอัตรากินน้ำมันให้ถูกต้องครับพี่บิ๊ก")

st.caption("พัฒนาโดยพี่บิ๊ก DIY | ขอบคุณสมาชิกที่ติดตามครับ")