import pandas as pd

class DatabaseKurikulum:
    def __init__(self):
        self.data_mk_tg = [
            # MK Dasar / TPB & Umum
            {"kode": "KU1101", "nama": "Matematika Dasar I", "sks": 4},
            {"kode": "KU1102", "nama": "Fisika Dasar I", "sks": 4},
            {"kode": "KU1103", "nama": "Kimia Dasar I", "sks": 3},
            {"kode": "KU1104", "nama": "Pengantar Komputer dan Software I", "sks": 2},
            {"kode": "KU1105", "nama": "Bahasa Inggris", "sks": 2},
            {"kode": "KU1106", "nama": "Tata Tulis Karya Ilmiah", "sks": 2},
            {"kode": "KU1201", "nama": "Matematika Dasar II", "sks": 4},
            {"kode": "KU1202", "nama": "Fisika Dasar II", "sks": 4},
            {"kode": "KU1203", "nama": "Kimia Dasar II", "sks": 3},
            {"kode": "KU1204", "nama": "Pengantar Komputer dan Software II", "sks": 2},
            {"kode": "KU1205", "nama": "Olahraga", "sks": 2},
            {"kode": "KU1206", "nama": "Pengantar Lingkungan & Kebencanaan", "sks": 2},
            {"kode": "KU2001", "nama": "Pendidikan Agama", "sks": 2},
            {"kode": "KU2002", "nama": "Pendidikan Pancasila", "sks": 2},
            {"kode": "KU2003", "nama": "Pendidikan Kewarganegaraan", "sks": 2},
            {"kode": "KU2004", "nama": "Bahasa Indonesia", "sks": 2},
            {"kode": "KU3001", "nama": "Kuliah Kerja Nyata (KKN)", "sks": 2},

            # MK Inti Teknik Geofisika
            {"kode": "TG2101", "nama": "Geologi Fisik", "sks": 3},
            {"kode": "TG2102", "nama": "Matematika Teknik Geofisika I", "sks": 3},
            {"kode": "TG2103", "nama": "Fisika Matematika I", "sks": 3},
            {"kode": "TG2104", "nama": "Mekanika", "sks": 3},
            {"kode": "TG2105", "nama": "Termodinamika", "sks": 3},
            {"kode": "TG2106", "nama": "Pemrograman Geofisika", "sks": 3},
            {"kode": "TG2201", "nama": "Geologi Struktur", "sks": 3},
            {"kode": "TG2202", "nama": "Matematika Teknik Geofisika II", "sks": 3},
            {"kode": "TG2203", "nama": "Listrik Magnet", "sks": 3},
            {"kode": "TG2204", "nama": "Gelombang", "sks": 3},
            {"kode": "TG2205", "nama": "Metode Gravitasi dan Magnetik", "sks": 4},
            {"kode": "TG2206", "nama": "Mineralogi dan Petrologi", "sks": 3},
            {"kode": "TG3101", "nama": "Metode Seismik Refraksi dan Refleksi", "sks": 4},
            {"kode": "TG3102", "nama": "Metode Geolistrik dan Elektromagnetik", "sks": 4},
            {"kode": "TG3103", "nama": "Analisis Sinyal Geofisika", "sks": 3},
            {"kode": "TG3104", "nama": "Inversi Geofisika", "sks": 3},
            {"kode": "TG3105", "nama": "Stratigrafi dan Sedimentologi", "sks": 3},
            {"kode": "TG3106", "nama": "Komputasi Geofisika", "sks": 3},
            {"kode": "TG3201", "nama": "Pengolahan Data Seismik", "sks": 3},
            {"kode": "TG3202", "nama": "Interpretasi Data Seismik", "sks": 3},
            {"kode": "TG3203", "nama": "Geofisika Eksplorasi", "sks": 3},
            {"kode": "TG3204", "nama": "Geofisika Panas Bumi", "sks": 3},
            {"kode": "TG3205", "nama": "Seismologi dan Kegempaan", "sks": 3},
            {"kode": "TG3206", "nama": "Kuliah Lapangan Geofisika", "sks": 3},
            {"kode": "TG4101", "nama": "Kerja Praktik (KP)", "sks": 2},
            {"kode": "TG4102", "nama": "Metodologi Penelitian Geofisika", "sks": 2},
            {"kode": "TG4103", "nama": "Geofisika Lingkungan dan Teknik", "sks": 3},
            {"kode": "TG4104", "nama": "Vulkanologi", "sks": 3},
            {"kode": "TG4105", "nama": "Petrofisika dan Evaluasi Formasi", "sks": 3},
            {"kode": "TG4106", "nama": "Geostatistik", "sks": 3},
            {"kode": "TG4201", "nama": "Seminar Tugas Akhir", "sks": 1},
            {"kode": "TG4202", "nama": "Tugas Akhir / Skripsi", "sks": 4},
        ]

    def ambil_semua_matkul(self):
        return pd.DataFrame(self.data_mk_tg)