from typing import Dict, Any, List, Optional
from datetime import datetime
from collections import defaultdict
from PyQt6.QtWidgets import QMessageBox
from database.db_manager import db_manager
from models.progress_data import ProgressData  

class ProgressController:
    def __init__(self, progress_ui):
        self.UI = progress_ui
        self.db = db_manager
        self.progress_model = ProgressData()

    def applyProgressToUI(self, user_id: int, data_list = None, limit: int = 30 ) -> List[Dict[str, Any]]:
        """ Main Entry for progress """
        if data_list is None:
            data_list = self.getData(user_id, limit)

        if not data_list:
            self._update_ui([], [])
            return []

        normalized = self._normalize_and_sort(data_list)
        table_rows = self._hitung_perubahan(normalized)
        chart_points = self._build_chart_points(normalized)

        self._update_ui(table_rows, chart_points)
        return table_rows

    def lihatLaporan(self, user_id: int):
        """ Melihat laporan progress pada UI """
        self.applyProgressToUI(user_id = user_id)

    def getData(self, user_id: int, limit: int) -> List[Dict[str, Any]]:
        """ Ambil data dari database """
        try:
            rows = self.progress_model.get_summary_by_user(user_id, limit = limit) or []
            return rows
        except Exception as e:
            self.tampilkanError(f"Gagal ambil data progress: {e}")
            return []

    def _normalize_and_sort(self, rows: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """ Menormalisasi format penulisan tanggal dan sort """
        cleaned = []

        for row in rows:
            tanggal = row.get("tanggal")
            if not tanggal:
                continue

            if isinstance(tanggal, datetime):
                tanggal_dt = tanggal
                tanggal_str = tanggal_dt.date().isoformat()
            else:
                try:
                    tanggal_dt = datetime.fromisoformat(str(tanggal))
                    tanggal_str = tanggal_dt.date().isoformat()
                except Exception:
                    continue

            try:
                durasi_val = int(row.get("durasi", 0)) if row.get("durasi") is not None else 0
            except Exception:
                durasi_val = 0

            try:
                kalori_val = float(row.get("kalori", 0)) if row.get("kalori") is not None else 0.0
            except Exception:
                kalori_val = 0.0

            cleaned.append({
                "tanggal": tanggal_str,    
                "_tanggal_dt": tanggal_dt, 
                "durasi": durasi_val,
                "kalori": kalori_val,
                "catatan": row.get("catatan", "")
            })

        cleaned.sort(key = lambda x: x["_tanggal_dt"])
        return cleaned

    def _hitung_perubahan(self, normalized: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """ Menghitung persentase perubahan kalori """
        out = []
        prev_kalori = None

        for row in normalized:
            kal = row["kalori"]
            if prev_kalori is None or prev_kalori <= 0:
                perubahan = 0.0
            else:
                perubahan = ((kal - prev_kalori) / prev_kalori) * 100.0

            out.append({
                "tanggal": row["tanggal"],
                "durasi": row["durasi"],
                "kalori": row["kalori"],
                "perubahan": round(perubahan, 2),
                "catatan": row.get("catatan", "")
            })

            prev_kalori = kal

        return out

    def _build_chart_points(self, normalized: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """ Ubah data progress jadi format points untuk grafik """
        by_date = defaultdict(list)
        for row in normalized:
            day = row["_tanggal_dt"].date()
            by_date[day].append(row["kalori"])

        points = []
        for day in sorted(by_date.keys()):
            val = by_date[day]
            avg_kalori = sum(val) / len(val)
            points.append({"date": datetime.combine(day, datetime.min.time()), "value": avg_kalori})

        return points

    def _update_ui(self, table_rows: List[Dict[str, Any]], chart_points: List[Dict[str, Any]]):
        """ Update progress """
        self.UI.update_progress_data(table_rows)
        self.UI.update_chart_data(chart_points)

        if table_rows:
            self.tampilkanSukses("Laporan progress berhasil ditampilkan.")

    def tampilkanError(self, msg: str):
        """ Menampilkan pesan Error ke UI dengan styling """
        mbox = QMessageBox(self.UI)
        mbox.setWindowTitle("Error")
        mbox.setText(msg)
        mbox.setIcon(QMessageBox.Icon.Critical)
        # MEMPERBAIKI TAMPILAN: Memaksa teks berwarna hitam
        mbox.setStyleSheet("QLabel { color: black; }")
        mbox.exec()

    def tampilkanSukses(self, msg: str):
        """ Menampilkan pesan Sukses ke UI dengan styling """
        mbox = QMessageBox(self.UI)
        mbox.setWindowTitle("Sukses")
        mbox.setText(msg)
        mbox.setIcon(QMessageBox.Icon.Information)
        # MEMPERBAIKI TAMPILAN: Memaksa teks berwarna hitam
        mbox.setStyleSheet("QLabel { color: black; }")
        mbox.exec()
