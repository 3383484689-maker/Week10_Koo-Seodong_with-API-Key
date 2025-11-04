# 🏛️ Art Explorer – Offline Open API Demo
# No external API required
# Author: Your Name

import streamlit as st
import random

# ---------- 页面设置 ----------
st.set_page_config(page_title="Art Explorer (Demo)", layout="wide")

# ---------- 标题 ----------
st.title("🏛️ Art Explorer (Offline Open API Demo)")
st.markdown("Explore simulated artworks from famous artists — **no API key or internet connection needed!**")
st.caption("Type a keyword like 'flower', 'portrait', or 'abstract' to explore.")

# ---------- 用户输入 ----------
keyword = st.text_input("🎨 Enter artwork keyword", "flower")

# ---------- 模拟艺术作品数据 ----------
def fake_artworks(keyword):
    """Generate pseudo artwork data for demonstration."""
    artists = [
        "Vincent van Gogh", "Claude Monet", "Leonardo da Vinci",
        "Pablo Picasso", "Frida Kahlo", "Andy Warhol",
        "Salvador Dalí", "Johannes Vermeer", "Paul Cézanne"
    ]
    titles = [
        f"{keyword.title()} Dream", f"The Spirit of {keyword.title()}",
        f"{keyword.title()} Reflections", f"{keyword.title()} Landscape",
        f"{keyword.title()} and Light", f"Echoes of {keyword.title()}"
    ]
    colors = ["#FFD166", "#EF476F", "#06D6A0", "#118AB2", "#073B4C", "#A29BFE", "#FABE58"]
    fake_data = []
    for i in range(6):
        fake_data.append({
            "title": random.choice(titles),
            "artist": random.choice(artists),
            "year": random.randint(1500, 2021),
            "color": random.choice(colors),
            "style": random.choice(["Impressionism", "Surrealism", "Cubism", "Abstract", "Realism"])
        })
    return fake_data

# ---------- 显示结果 ----------
if st.button("🔍 Search Artworks"):
    data = fake_artworks(keyword)
    for item in data:
        with st.container():
            st.markdown(f"### 🖼️ {item['title']}")
            st.markdown(f"**Artist:** {item['artist']}  \n**Year:** {item['year']}  \n**Style:** {item['style']}")
            st.markdown(
                f"<div style='background-color:{item['color']};width:100%;height:200px;border-radius:10px;'></div>",
                unsafe_allow_html=True
            )
            st.write("---")

# ---------- 页脚 ----------
st.write("---")
st.caption("Made with ❤️ using Streamlit • This is a simulated Open API art demo project.")
