from flask import Flask, jsonify, request

app = Flask(__name__)

# =====================
# OOP: Class Mahasiswa
# =====================
class Mahasiswa:
    def __init__(self, nim, nama):
        self.nim = nim
        self.nama = nama
        self.nilai = []

    def tambah_nilai(self, nilai):
        self.nilai.append(nilai)

    def rata_rata(self):
        if len(self.nilai) == 0:
            return 0
        return sum(self.nilai) / len(self.nilai)

    def status(self):
        return "LULUS" if self.rata_rata() >= 75 else "TIDAK LULUS"

    def to_dict(self):
        return {
            "nim": self.nim,
            "nama": self.nama,
            "nilai": self.nilai,
            "rata_rata": self.rata_rata(),
            "status": self.status()
        }


# =====================
# Penyimpanan Data (LIST)
# =====================
data_mahasiswa = []


# =====================
# API ENDPOINTS
# =====================

@app.route("/mahasiswa", methods=["GET"])
def get_mahasiswa():
    return jsonify([m.to_dict() for m in data_mahasiswa])


@app.route("/mahasiswa", methods=["POST"])
def tambah_mahasiswa():
    data = request.json
    mhs = Mahasiswa(data["nim"], data["nama"])
    data_mahasiswa.append(mhs)
    return jsonify({"message": "Mahasiswa berhasil ditambahkan"})


@app.route("/nilai/<nim>", methods=["POST"])
def tambah_nilai(nim):
    data = request.json
    for mhs in data_mahasiswa:
        if mhs.nim == nim:
            mhs.tambah_nilai(data["nilai"])
            return jsonify({"message": "Nilai berhasil ditambahkan"})
    return jsonify({"message": "Mahasiswa tidak ditemukan"}), 404


# =====================
# MAIN
# =====================
if __name__ == "__main__":
    app.run(debug=True)
