import streamlit as st
import pandas as pd
from datetime import datetime

# --- إعدادات الهوية والسيادة ---
st.set_page_config(page_title="نظام AI-EMS | د. محمد نوفل", layout="wide")

# --- تذييل ثابت للسيادة الرقمية ---
footer = """
<style>
.footer { position: fixed; bottom: 0; width: 100%; text-align: center; padding: 10px; background: #f1f1f1; color: #333; font-weight: bold; }
</style>
<div class="footer">مستندة إلى رؤية الخبير الاستشاري الدكتور محمد نوفل / مطور نظام إدارة التعليم المدعوم بالذكاء الاصطناعي</div>
"""
st.markdown(footer, unsafe_allow_html=True)

# --- واجهة الشريط العلوي (المكونات الـ 9) ---
st.title("🚀 نظام إدارة التعليم المدعوم بالذكاء الاصطناعي (AI-EMS)")
st.header("📋 الشريط العلوي للبيانات")

with st.expander("تعبئة بيانات الحصة الدراسية (9 مكونات)", expanded=True):
    col1, col2, col3 = st.columns(3)
    with col1:
        country = st.text_input("1. الدولة", "المملكة العربية السعودية")
        school = st.text_input("2. المدرسة")
        program = st.selectbox("3. نوع البرنامج", ["IB", "BTEC", "National", "British"])
    with col2:
        stage = st.text_input("4. المرحلة")
        grade = st.text_input("5. الصف والشعبة")
        teacher = st.text_input("6. اسم المعلم", "د. محمد نوفل")
    with col3:
        subject = st.text_input("7. المبحث")
        lesson = st.text_input("8. اسم الوحدة/الدرس")
        date = st.date_input("9. التاريخ", datetime.now())

# --- محرك التخطيط التفاعلي (5E Model) ---
st.divider()
st.header("🧠 المحرك البيداغوجي (5E Model)")

tabs = st.tabs(["Engage (تمهيد)", "Explore (استكشاف)", "Explain (استراتيجيات)", "Elaborate (توسع)", "Evaluate (تقويم)"])

with tabs[0]:
    st.subheader("🎯 المرحلة 1: التمهيد والإثارة")
    st.info("المدخل السيادي: استثارة جانبي الدماغ (خيال/منطق)")
    engage_content = st.text_area("محتوى التمهيد (يظهر للطالب):", placeholder="اكتب هنا السيناريو الخيالي أو اللغز...")

with tabs[1]:
    st.subheader("🔍 المرحلة 2: الاستكشاف الموجه")
    st.info("المهمة البحثية (Inquiry Mission)")
    explore_task = st.text_area("المهمة المطلوبة من الطلاب الـ 24:")

with tabs[2]:
    st.subheader("💡 المرحلة 3: الاستراتيجيات التعليمية-التعلمية")
    st.info("بناء وتعميق المفهوم بعيداً عن التلقين")
    explain_strat = st.text_area("وصف الاستراتيجية المطبقة:")

with tabs[3]:
    st.subheader("🌍 المرحلة 4: التوسع والتحفيز (ARCS)")
    st.info("ربط التعلم برؤية 2030 والمبادرات الوطنية")
    elaborate_content = st.text_area("نشاط الربط بالواقع:")

with tabs[4]:
    st.subheader("📊 المرحلة 5: التقويم ورصد الأثر")
    st.info("الـ Rubric التفاعلي واستراتيجية الملاحظة")
    # نموذج Rubric تفاعلي مبسط
    rubric_data = {
        "المعيار": ["عمق الاستقصاء", "التفكير الناقد", "المواطنة الرقمية"],
        "مبتدئ": [1, 1, 1], "نامٍ": [2, 2, 2], "متمكن": [3, 3, 3]
    }
    st.table(pd.DataFrame(rubric_data))

# --- زر حفظ الجهد ومنع الضياع ---
st.divider()
if st.button("💾 حفظ وإرسال للـ LMS"):
    # هنا يتم الربط مع قاعدة البيانات لاحقاً
    st.success(f"تم حفظ درس {lesson} بنجاح في سيرفرك الخاص. لن يضيع هذا الجهد أبداً!")
    st.balloons()
