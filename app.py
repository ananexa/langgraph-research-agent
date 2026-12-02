import streamlit as st
from agent_graph import app_graph

st.set_page_config(page_title="LangGraph Research Agent", page_icon="🤖", layout="centered")

st.title("🤖 ایجنت هوشمند تحقیق و نگارش (LangGraph)")
st.markdown("این ایجنت با استفاده از LangGraph ابتدا در وب جستجو می‌کند، گزارش می‌نویسد و در یک حلقه خوداصلاح‌گر کیفیت آن را بررسی و تکمیل می‌کند.")

topic = st.text_input("موضوع تحقیق را وارد کنید (فارسی یا انگلیسی):", placeholder="مثلاً: کاربردهای معماری Agentic AI در سال 2026")

if st.button("شروع تحقیق و نگارش 🚀", type="primary"):
    if not topic.strip():
        st.warning("لطفاً ابتدا یک موضوع وارد کنید.")
    else:
        with st.spinner("ایجنت در حال اجرای گره‌های گراف و بررسی کیفیت است..."):
            initial_state = {
                "topic": topic,
                "research_data": "",
                "draft": "",
                "critique": "",
                "revision_count": 0,
                "steps_log": []
            }
            final_state = app_graph.invoke(initial_state)

        with st.expander("🧭 مسیر تصمیم‌گیری و مراحل اجرای ایجنت (Graph Execution Log)", expanded=True):
            for step in final_state["steps_log"]:
                st.write(step)

        st.subheader("📄 گزارش نهایی:")
        st.markdown(final_state["draft"])