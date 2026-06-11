import streamlit as st

def load_css():
    st.markdown("""
    <style>
    /* Nhập font chữ đáng yêu từ Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Comfortaa:wght@400;700&family=Quicksand:wght@400;500;700&display=swap');

    html, body, [class*="st-"] {
        font-family: 'Quicksand', sans-serif;
    }

    /* Đổi màu nền toàn bộ ứng dụng sang màu pastel hồng-tím nhẹ */
    .stApp {
        background: linear-gradient(135deg, #fdfcfb 0%, #e2d1f9 100%);
    }

    /* Làm các khung nhập liệu tròn trịa hơn */
    .stTextArea textarea, .stTextInput input {
        border-radius: 20px !important;
        border: 2px solid #dcdde1 !important;
        padding: 15px !important;
        background-color: rgba(255, 255, 255, 0.8) !important;
    }

    /* Nút bấm siêu cute: bo tròn, màu tím pastel, hiệu ứng nhấn */
    div.stButton > button {
        background: linear-gradient(to right, #a18cd1 0%, #fbc2eb 100%);
        color: white;
        border: none;
        border-radius: 25px;
        padding: 10px 30px;
        font-weight: bold;
        font-size: 18px;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        width: 100%;
    }

    div.stButton > button:hover {
        transform: translateY(-3px) scale(1.02);
        box-shadow: 0 6px 20px rgba(0,0,0,0.15);
        color: white;
    }

    /* Tùy chỉnh các khối thông báo (Success, Error, Warning) */
    .stAlert {
        border-radius: 20px !important;
        border: none !important;
        box-shadow: 0 4px 10px rgba(0,0,0,0.05);
    }

    /* Khu vực hiển thị Trust Score */
    .metric-container {
        background: white;
        padding: 20px;
        border-radius: 25px;
        text-align: center;
        box-shadow: 0 10px 25px rgba(161, 140, 209, 0.2);
        margin: 20px 0;
    }

    /* Tiêu đề chính */
    h1 {
        color: #6c5ce7 !important;
        text-align: center;
        font-family: 'Comfortaa', cursive;
        font-weight: 700;
        margin-bottom: 0px !important;
    }

    .subtitle {
        text-align: center;
        color: #a29bfe;
        font-size: 1.1rem;
        margin-bottom: 30px;
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background-color: #ffffff;
        border-right: 1px solid #eee;
    }
    </style>
    """, unsafe_allow_html=True)