import streamlit as st
from collections import deque

# =====================================
# CLASS PENGIRIMAN
# =====================================
class PengirimanQueue:
    def __init__(self):
        self.antrian = deque()

    def hitung_ongkir(self, berat):
        ongkir_dasar = 15000

        if berat > 5:
            return ongkir_dasar + ((berat - 5) * 2000)
        return ongkir_dasar

    def tambah_barang(self, resi, nama, kategori, berat, alamat):
        ongkir = self.hitung_ongkir(berat)

        self.antrian.append({
            "No Resi": resi,
            "Nama Barang": nama,
            "Kategori": kategori,
            "Berat (kg)": berat,
            "Alamat Tujuan": alamat,
            "Ongkir": ongkir
        })

    def kirim_barang(self):
        if self.antrian:
            return self.antrian.popleft()
        return None

    def lihat_antrian(self):
        return list(self.antrian)

# =====================================
# SESSION STATE
# =====================================
if "queue" not in st.session_state:
    st.session_state.queue = PengirimanQueue()

# =====================================
# TAMPILAN
# =====================================
st.title("📦 Sistem Pengiriman Barang")

menu = st.sidebar.selectbox(
    "Pilih Menu",
    ["Tambah Barang", "Kirim Barang", "Lihat Antrian"]
)

# =====================================
# TAMBAH BARANG
# =====================================
if menu == "Tambah Barang":

    st.subheader("Tambah Barang ke Antrian")

    resi = st.text_input("No Resi")
    nama = st.text_input("Nama Barang")
    kategori = st.text_input("Kategori Barang")
    berat = st.number_input(
        "Berat Barang (kg)",
        min_value=1,
        step=1
    )
    alamat = st.text_area("Alamat Tujuan")

    if berat:
        ongkir = 15000 if berat <= 5 else 15000 + ((berat - 5) * 2000)
        st.info(f"Estimasi Ongkir: Rp {ongkir:,}")

    if st.button("Tambah Barang"):
        if resi and nama and kategori and alamat:

            st.session_state.queue.tambah_barang(
                resi,
                nama,
                kategori,
                berat,
                alamat
            )

            st.success("Barang berhasil masuk antrian!")

        else:
            st.error("Semua data harus diisi!")

# =====================================
# KIRIM BARANG
# =====================================
elif menu == "Kirim Barang":

    st.subheader("Proses Pengiriman")

    if st.button("Kirim Barang Berikutnya"):

        barang = st.session_state.queue.kirim_barang()

        if barang:

            st.success("Barang berhasil dikirim!")

            st.write("### Detail Barang")
            st.write(f"**No Resi :** {barang['No Resi']}")
            st.write(f"**Nama Barang :** {barang['Nama Barang']}")
            st.write(f"**Kategori :** {barang['Kategori']}")
            st.write(f"**Berat :** {barang['Berat (kg)']} kg")
            st.write(f"**Alamat Tujuan :** {barang['Alamat Tujuan']}")
            st.write(f"**Ongkir :** Rp {barang['Ongkir']:,}")

        else:
            st.warning("Antrian kosong!")

# =====================================
# LIHAT ANTRIAN
# =====================================
elif menu == "Lihat Antrian":

    st.subheader("Daftar Antrian Pengiriman")

    data = st.session_state.queue.lihat_antrian()

    if data:
        st.table(data)
    else:
        st.info("Belum ada barang dalam antrian.")