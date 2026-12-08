import matplotlib.pyplot as plt

class VisualisasiAkademik:
    def __init__(self):
        plt.style.use("dark_background")

    def plot_tren_ips(self, df_ips):
        fig, ax = plt.subplots(figsize=(6.5, 4.2))
        fig.patch.set_facecolor("#0E1117")
        ax.set_facecolor("#161B22")

        if df_ips.empty:
            ax.text(0.5, 0.5, "Belum ada data nilai", ha="center", va="center", color="gray", fontsize=12)
            ax.set_xticks([])
            ax.set_yticks([])
            return fig

        semester = df_ips["Semester"].astype(str)
        ips = df_ips["IPS"]

        ax.plot(semester, ips, marker="o", linewidth=2.5, markersize=8, color="#38BDF8", label="IPS Aktual")

        for x, y in zip(semester, ips):
            ax.annotate(
                f"{y:.2f}",
                (x, y),
                textcoords="offset points",
                xytext=(0, 10),
                ha="center",
                fontsize=9.5,
                fontweight="bold",
                color="white",
            )

        ax.set_title("Perkembangan Indeks Prestasi Semester (IPS)", fontsize=12, fontweight="bold", pad=12)
        ax.set_xlabel("Semester", fontsize=10)
        ax.set_ylabel("IPS", fontsize=10)
        ax.set_ylim(0, 4.4)
        ax.grid(True, linestyle="--", alpha=0.25)
        ax.legend(loc="lower right", frameon=True)
        plt.tight_layout()
        return fig

    def plot_distribusi_nilai(self, df_nilai):
        fig, ax = plt.subplots(figsize=(6.5, 4.2))
        fig.patch.set_facecolor("#0E1117")
        ax.set_facecolor("#161B22")

        urutan_nilai = ["A", "AB", "B", "BC", "C", "D", "E"]
        warna_bar = ["#22C55E", "#4ADE80", "#38BDF8", "#FACC15", "#FB923C", "#F87171", "#EF4444"]

        if df_nilai.empty:
            ax.text(0.5, 0.5, "Belum ada data nilai", ha="center", va="center", color="gray", fontsize=12)
            ax.set_xticks([])
            ax.set_yticks([])
            return fig

        dist = df_nilai.groupby("Nilai")["SKS"].sum().reindex(urutan_nilai, fill_value=0)
        bars = ax.bar(dist.index, dist.values, color=warna_bar, width=0.55, edgecolor="none")

        for bar in bars:
            tinggi = bar.get_height()
            if tinggi > 0:
                ax.annotate(
                    f"{int(tinggi)} SKS",
                    xy=(bar.get_x() + bar.get_width() / 2, tinggi),
                    xytext=(0, 5),
                    textcoords="offset points",
                    ha="center",
                    fontsize=9,
                    fontweight="bold",
                    color="white",
                )

        ax.set_title("Distribusi SKS Berdasarkan Nilai Huruf", fontsize=12, fontweight="bold", pad=12)
        ax.set_xlabel("Nilai Huruf", fontsize=10)
        ax.set_ylabel("Jumlah SKS", fontsize=10)
        ax.set_ylim(0, max(dist.values.max() + 6, 10))
        ax.grid(axis="y", linestyle="--", alpha=0.25)
        plt.tight_layout()
        return fig