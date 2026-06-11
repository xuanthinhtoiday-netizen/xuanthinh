import streamlit as st
from analyze import analyze_article
from utils import extract_from_url
from styles import load_css

# Thiết lập trang
st.set_page_config(
    page_title="Panda Detector 🐼",
    page_icon="🐾",
    layout="centered"
)

# Tải CSS cute vào
load_css()

# --- HEADER ---
# Thêm một icon mascot (Dùng emoji hoặc link ảnh GIF cute)
st.markdown("<h1>🐾 Panda News Lab 🐾</h1>", unsafe_allow_html=True)
st.markdown("<p class='subtitle'>Tớ sẽ giúp bạn soi tin giả bằng sức mạnh AI cực xịn! ✨</p>", unsafe_allow_html=True)

# --- SIDEBAR (Thêm thông tin hỗ trợ) ---
with st.sidebar:
    st.image("https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExOHp5emRyeG91M3R0N3J5N3R0N3R0N3R0N3R0N3R0N3R0N3R0Jm0&ep=v1_gifs_search&rid=giphy.gif&ct=g", width=200)
    st.markdown("### 📝 Hướng dẫn")
    st.info("Chỉ cần dán nội dung bài báo hoặc Link, tớ sẽ phân tích ngay!")
    st.divider()
    st.caption("Made with ❤️ by Your Name")

# --- MAIN INPUT ---
container = st.container()
with container:
    input_type = st.segmented_control(
        "Bạn muốn nhập gì nào?",
        ["📝 Dán văn bản", "🌐 Dùng Link"],
        default="📝 Dán văn bản"
    )

    if "📝 Dán văn bản" in input_type:
        article_text = st.text_area(
            "Nội dung bài báo ở đây nha...",
            placeholder="Dán nội dung vào đây để tớ soi cho...",
            height=200
        )
    else:
        url = st.text_input("Đường link bài báo...", placeholder="https://example.com/news")
        article_text = extract_from_url(url) if url else ""

    # Nút bấm chính
    analyze_btn = st.button("✨ Phân Tích Ngay ✨")

# --- XỬ LÝ KẾT QUẢ ---
if analyze_btn and article_text:
    if len(article_text) < 50:
        st.warning("🐾 Nội dung ngắn quá, tớ không đủ dữ liệu để soi rồi...")
    else:
        with st.spinner("🐼 Đợi tớ một xíu, tớ đang đọc kỹ đây..."):
            try:
                result = analyze_article(article_text)
                
                # Hiển thị kết quả trong một khung đẹp
                st.divider()
                
                score = result["trust_score"]
                
                # Khu vực điểm số
                st.markdown(f"""
                <div class="metric-container">
                    <h3 style='margin:0; color:#6c5ce7;'>Độ Tin Cậy</h3>
                    <h1 style='font-size: 60px; margin:0;'>{score}%</h1>
                </div>
                """, unsafe_allow_html=True)

                # Đánh giá nhanh
                if score >= 70:
                    st.success(f"✅ **Tin này có vẻ ổn áp nè!** ({score}/100)")
                    st.balloons()
                elif score >= 40:
                    st.warning(f"⚠️ **Hmm, có vẻ hơi nghi nghi, cẩn thận nhé!** ({score}/100)")
                else:
                    st.error(f"❌ **Oái! Tin này khả năng cao là Fake rồi!** ({score}/100)")

                # Chi tiết
                col1, col2 = st.columns([1, 1])
                
                with col1:
                    st.markdown("### 💡 Giải thích")
                    st.write(result["explanation"])
                
                with col2:
                    st.markdown("### 🚩 Dấu hiệu nghi vấn")
                    for flag in result["red_flags"]:
                        st.markdown(f"📍 {flag}")

            except Exception as e:
                st.error(f"🐼 Ôi hỏng rồi, tớ bị lỗi xíu: {str(e)}")

elif analyze_btn and not article_text:
    st.error("🐼 Bạn chưa nhập gì cả mà...")

# --- FOOTER ---
st.markdown("<br><br><p style='text-align: center; color: #aaa;'>Cẩn thận với tin giả, bảo vệ cộng đồng ✨</p>", unsafe_allow_html=True)