import streamlit as st

# 1. สร้างหน้าแอป
st.set_page_config(page_title="คำนวณค่าเดินทาง",
page_icon="🚗")

# 2. ส่วนหัวแอป
st.title("🚗 คำนวณค่าเดินทาง (น้ำมัน & EV)")
st.subheader("สำหรับสมาชิกโดยพี่บิ๊ก")

# 3. เลือกประเภทรถ
vehicle_type = st
st.sidebar.selectbox("เลือกประเภทรถของท่าน:", ["รถน้ำมัน",
"รถไฟฟ้า (EV)"])

# 4. สร้างกล่องใส่ข้อมูล
if vehicle_type == "รถน้ำมัน":
    with st.container():
        dist = st.number_input("ระยะทางเดินทาง (กม.)",
min_value=0.0, step=1.0)
        cons = st.number_input("อัตรากินน้ำมัน ((กม./ลิตร)", min_value=0.0, step=0.1)
        price = st.number_input("ราคาน้ำมันปัจจุบัน (
(บาท/ลิตร)", min_value=0.0, step=0.1)
        if st.button("คำนวณ"):
            if cons > 0:
                units_used = dist / cons
                total = units_used * price
                st.success(f"💰 ต้องจ่ายค่า

>>> ``python
... import streamlit as st
...
... # 1. สร้างหน้าแอป
... st.set_page_config(page_title="คำนวณค่าเดินทาง",
... page_icon="🚗")
...
... # 2. ส่วนหัวแอป
... st.title("🚗 คำนวณค่าเดินทาง (น้ำมัน & EV)")
... st.subheader("สำหรับสมาชิกโดยพี่บิ๊ก")
...
... # 3. เลือกประเภทรถ
... vehicle_type = st
... st.sidebar.selectbox("เลือกประเภทรถของท่าน:", ["รถน้ำมัน",
... "รถไฟฟ้า (EV)"])
...
... # 4. สร้างกล่องใส่ข้อมูล
... if vehicle_type == "รถน้ำมัน":
...     with st.container():
...         dist = st.number_input("ระยะทางเดินทาง (กม.)",
... min_value=0.0, step=1.0)
...         cons = st.number_input("อัตรากินน้ำมัน (
... (กม./ลิตร)", min_value=0.0, step=0.1)
...         price = st.number_input("ราคาน้ำมันปัจจุบัน (
... (บาท/ลิตร)", min_value=0.0, step=0.1)
...         if st.button("คำนวณ"):
...             if cons > 0:
...                 units_used = dist / cons
...                 total = units_used * price
...                 st.success(f"💰 ต้องจ่ายค่า
 ```python
import streamlit as st

# 1. สร้างหน้าแอป
st.set_page_config(page_title="คำนวณค่าเดินทาง",
page_icon="🚗")

# 2. ส่วนหัวแอป
st.title("🚗 คำนวณค่าเดินทาง (น้ำมัน & EV)")
st.subheader("สำหรับสมาชิกโดยพี่บิ๊ก")

# 3. เลือกประเภทรถ
vehicle_type = st
st.sidebar.selectbox("เลือกประเภทรถของท่าน:", ["รถน้ำมัน",
"รถไฟฟ้า (EV)"])

# 4. สร้างกล่องใส่ข้อมูล
if vehicle_type == "รถน้ำมัน":
    with st.container():
        dist = st.number_input("ระยะทางเดินทาง (กม.)",
min_value=0.0, step=1.0)
        cons = st.number_input("อัตรากินน้ำมัน (
(กม./ลิตร)", min_value=0.0, step=0.1)
        price = st.number_input("ราคาน้ำมันปัจจุบัน (
(บาท/ลิตร)", min_value=0.0, step=0.1)
        if st.button("คำนวณ"):
            if cons > 0:
                units_used = dist / cons
                total = units_used * price
                st.success(f"💰 ต้องจ่ายค่า {total:.2f}
บาท")
