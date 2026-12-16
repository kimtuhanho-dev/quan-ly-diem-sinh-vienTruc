import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Cấu hình trang web
st.set_page_config(
    page_title="Quản lý điểm sinh viên",
    page_icon="🎓",
    layout="centered"
)

# 1. Tiêu đề ứng dụng
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# 2. Tạo DataFrame 10 sinh viên và tính điểm tổng kết
data = {
    "Họ tên": ["An", "Bình", "Chi", "Dũng", "Hà", "Lan", "Minh", "Nam", "Phúc", "Trang"],
    "Chuyên cần": [8.0, 8.5, 7.0, 9.0, 7.5, 6.0, 9.0, 7.0, 8.0, 9.5],
    "Giữa kỳ":    [7.5, 8.0, 6.5, 9.5, 7.0, 5.5, 8.5, 6.5, 7.5, 9.0],
    "Cuối kỳ":    [8.0, 8.2, 6.3, 9.0, 7.2, 6.0, 8.5, 7.0, 7.3, 9.4]
}

df = pd.DataFrame(data)

# Công thức: 20% Chuyên cần + 30% Giữa kỳ + 50% Cuối kỳ
df["Tổng kết"] = (
    0.20 * df["Chuyên cần"] +
    0.30 * df["Giữa kỳ"] +
    0.50 * df["Cuối kỳ"]
).round(2)

# Xếp loại theo quy định
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

df["Xếp loại"] = df["Tổng kết"].apply(xep_loai)

# 3. Hiển thị bảng điểm của 10 sinh viên
st.subheader("1. Bảng điểm của 10 sinh viên")
st.dataframe(df, use_container_width=True, hide_index=True)

# 4. Hiển thị thống kê: điểm trung bình, cao nhất, thấp nhất, số SV đạt
st.subheader("2. Thống kê kết quả học tập")

diem_tb = df["Tổng kết"].mean()
sv_cao_nhat = df.loc[df["Tổng kết"].idxmax()]
sv_thap_nhat = df.loc[df["Tổng kết"].idxmin()]
so_sv_dat = (df["Tổng kết"] >= 5.0).sum()

col1, col2 = st.columns(2)
with col1:
    st.metric("Điểm trung bình của lớp", f"{diem_tb:.2f}")
    st.success(f"Sinh viên điểm cao nhất: **{sv_cao_nhat['Họ tên']}** ({sv_cao_nhat['Tổng kết']} điểm)")
with col2:
    st.metric("Số sinh viên đạt (≥ 5.0)", f"{so_sv_dat} / {len(df)} sinh viên")
    st.error(f"Sinh viên điểm thấp nhất: **{sv_thap_nhat['Họ tên']}** ({sv_thap_nhat['Tổng kết']} điểm)")

# 5. Danh sách xổ xuống (Selectbox) tra cứu từng sinh viên
st.subheader("3. Tra cứu điểm theo sinh viên")
sv_duoc_chon = st.selectbox("Chọn một sinh viên:", df["Họ tên"])

sv_row = df[df["Họ tên"] == sv_duoc_chon].iloc[0]

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Chuyên cần", sv_row["Chuyên cần"])
c2.metric("Giữa kỳ", sv_row["Giữa kỳ"])
c3.metric("Cuối kỳ", sv_row["Cuối kỳ"])
c4.metric("Điểm tổng kết", sv_row["Tổng kết"])
c5.metric("Xếp loại", sv_row["Xếp loại"])

# 6. Biểu đồ cột điểm tổng kết của 10 sinh viên
st.subheader("4. Biểu đồ điểm tổng kết của 10 sinh viên")

fig, ax = plt.subplots(figsize=(8, 4.8))
df_chart = df.iloc[::-1]

ax.barh(df_chart["Họ tên"], df_chart["Tổng kết"], color="#4A90E2", height=0.65)
ax.set_title("Biểu đồ điểm tổng kết của 10 sinh viên", fontsize=12, fontweight="bold")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Họ tên sinh viên")
ax.set_xlim(0, 10)
ax.grid(axis="x", linestyle="--", alpha=0.5)

for i, val in enumerate(df_chart["Tổng kết"]):
    ax.text(val + 0.12, i, f"{val:.2f}", va="center", fontsize=9)

plt.tight_layout()
st.pyplot(fig)

# 7. Thông tin người tạo ứng dụng ở cuối trang (cỡ chữ nhỏ)
st.markdown("---")
st.caption("Người tạo ứng dụng: Đinh Thùy Trúc – MSSV: 049308011215")
