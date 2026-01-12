from database import create_table, get_user, update_user
create_table()
import streamlit as st
import os
from PIL import Image
import numpy as np

st.set_page_config(page_title="EcoTogether", page_icon="♻️")

if "username" not in st.session_state:
    st.session_state.username = ""
    if "username" not in st.session_state:
        st.session_state.username = ""

username_input = st.text_input("Nhập tên của bạn", key="username_input")

if username_input:
    st.session_state.username = username_input
    st.session_state.total_points = get_user(username_input)
    st.success(f"🎯 Điểm hiện tại: {st.session_state.total_points:.1f}")
else:
    st.warning("⚠️ Vui lòng nhập tên để tích điểm")

st.sidebar.title("♻️ EcoTogether")
st.sidebar.markdown("### 🌍 Bảo vệ môi trường")
st.sidebar.markdown("- AI phân loại rác\n- Tích điểm\n- Đổi quà")

st.sidebar.divider()
st.sidebar.markdown("👤 Người dùng")
st.sidebar.write(
    st.session_state.username if st.session_state. username else "Chưa đăng nhập"
)




st.title("♻️ EcoTogether – AI phân loại rác")
st.subheader("👤 Người dùng")



st.caption("Upload ảnh → AI nhận diện → tích điểm → đổi quà")
st.divider()

# ================== CHECK FILE ==================
model_ok = True

if not os.path.exists("keras_model.h5"):
    st.error("❌ Thiếu file keras_model.h5")
    model_ok = False

if not os.path.exists("labels.txt"):
    st.error("❌ Thiếu file labels.txt")
    model_ok = False

# ================== LOAD MODEL ==================
if model_ok:
    try:
        from tensorflow import keras
        model = keras.models.load_model("keras_model.h5", compile=False)
        with open("labels.txt", "r", encoding="utf-8") as f:
            labels = [line.strip() for line in f.readlines()]
    except Exception as e:
        st.error("❌ Lỗi load AI model")
        st.code(str(e))
        model_ok = False

# ================== SESSION ==================
if "total_points" not in st.session_state:
    st.session_state.total_points = 0

# ================== UPLOAD / CAMERA ==================
image_file = st.file_uploader(
    "📷 Chụp ảnh rác, Hoặc tải ảnh rác",
    type=["jpg", "png", "jpeg"]
)

# ================== XỬ LÝ ==================
if image_file is not None:
    image = Image.open(image_file)
    st.image(image, width=350)
    st.success("✅ Đã nhận ảnh rác")

    if model_ok:
        img = image.resize((224, 224))
        arr = np.asarray(img) / 255.0
        arr = np.expand_dims(arr, axis=0)

        with st.spinner("🤖 AI đang nhận diện..."):
            pred = model.predict(arr)

        idx = np.argmax(pred)
        trash = labels[idx]
        conf = pred[0][idx] * 100

        st.markdown(
    f"""
    <div style="
        background-color:#e8f5e9;
        padding:16px;
        border-radius:12px;
        border-left:6px solid #2e7d32;
    ">
        🧠 <b>Loại rác:</b> {trash}<br>
        📊 <b>Độ chính xác:</b> {conf:.1f}%
    </div>
    """,
    unsafe_allow_html=True
)

        weight = st.slider("⚖️ Trọng lượng (gram)", 0, 500, 50, 10)
        points = weight / 10

if st.button("✅ Xác nhận bỏ rác") and st.session_state.username:
    st.session_state.total_points += points
    update_user(st.session_state.username, st.session_state.total_points)
    st.success(f"🎉 +{points:.1f} điểm đã được lưu")
else:
    st.warning("⚠️ AI chưa sẵn sàng – chỉ demo giao diện")


# ================== ĐIỂM ==================
st.subheader("⭐ Điểm của bạn")
st.progress(min(st.session_state.total_points / 100, 1.0))
st.metric(
    label="Tổng điểm",
    value=f"{st.session_state.total_points:.1f}"
)


# ================== QUÀ ==================
st.subheader("🎁 Quà đổi được")

if st.session_state.total_points >= 100:
    st.success("Quà đặc biệt:100K tiền mặt")
elif st.session_state.total_points >= 50:
    st.info("Quà nhỏ: 50K tiền mặt")
else:
    st.warning("♻️ Hãy bỏ thêm rác để nhận quà")



