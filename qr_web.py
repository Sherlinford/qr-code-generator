import streamlit as st
import qrcode
from PIL import Image
import io

st.title("🚀 Sherrinford 的 QR 码生成器")
st.write("输入内容，生成彩色 QR 码，还能加 Logo！")

data = st.text_input("要编码的内容（链接/文字）", "https://github.com/Sherlinford")
fill_color = st.color_picker("前景色（二维码颜色）", "#000000")
back_color = st.color_picker("背景色", "#FFFFFF")

logo_file = st.file_uploader("上传 Logo（可选，PNG/JPG）", type=["png", "jpg", "jpeg"])

if st.button("生成 QR 码"):
    if data:
        qr = qrcode.QRCode(version=1, error_correction=qrcode.constants.ERROR_CORRECT_H, box_size=10, border=4)
        qr.add_data(data)
        qr.make(fit=True)
        
        img = qr.make_image(fill_color=fill_color, back_color=back_color).convert('RGB')
        
        if logo_file:
            logo = Image.open(logo_file)
            logo_size = min(img.size) // 4
            logo = logo.resize((logo_size, logo_size), Image.LANCZOS)
            pos = ((img.size[0] - logo_size) // 2, (img.size[1] - logo_size) // 2)
            img.paste(logo, pos, logo if logo.mode == 'RGBA' else None)
        
        # 显示图片
        st.image(img, caption="你的专属 QR 码", use_column_width=True)
        
        # 下载按钮
        buffered = io.BytesIO()
        img.save(buffered, format="PNG")
        st.download_button("下载 PNG", buffered.getvalue(), "my_qr.png", "image/png")
    else:
        st.warning("请输入内容哦~")