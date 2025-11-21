"""
Model Rekomendasi Engine untuk menghasilkan rekomendasi personal
"""
from typing import Dict, Any, List, Optional
from ..database import db_manager

class RekomendasiEngine:
    """Engine untuk menghasilkan rekomendasi kesehatan personal berdasarkan data user"""

    def __init__(self):
        self.db = db_manager

    # ========== Helper Methods ==========

    def _get_user_profile(self, user_id: int) -> Optional[Dict[str, Any]]:
        """Ambil profil kesehatan user"""
        query = "SELECT * FROM profile_kesehatan WHERE user_id = ?"
        return self.db.execute_query(query, (user_id,), fetch_one=True)
    
    def _get_user_targets(self, user_id: int) -> List[Dict[str, Any]]:
        """Ambil semua target user"""
        query = "SELECT * FROM targets WHERE user_id = ?"
        return self.db.execute_query(query, (user_id,))
    
    def _get_recent_aktivitas(self, user_id: int, limit: int = 7) -> List[Dict[str, Any]]:
        """Ambil aktivitas terbaru (default 7 hari terakhir)"""
        query = """
            SELECT * FROM aktivitas 
            WHERE user_id = ?
            ORDER BY tanggal DESC, created_at DESC
            LIMIT ?
        """
        return self.db.execute_query(query, (user_id, limit))
    
    # ========== Rekomendasi Logic ==========
    
    def generate_rekomendasi(self, user_id: int) -> List[str]:
        """
        Generate rekomendasi personal untuk user
        
        Args:
            user_id: ID user
            
        Returns:
            List of rekomendasi strings
        """
        rekomendasi = []

        # Ambil data user
        profile = self._get_user_profile(user_id)
        targets = self._get_user_targets(user_id)
        aktivitas = self._get_recent_aktivitas(user_id)

        # Cek profil ada atau tidak
        if not profile:
            rekomendasi.append("Lengkapi profil kesehatan Anda untuk rekomendasi yang lebih akurat")
            return rekomendasi
        
        # ===== Rekomendasi berdasarkan BMI =====
        if profile.get('tinggi_badan') and profile.get('berat_badan'):
            tinggi_m = profile['tinggi_badan'] / 100
            bmi = profile['berat_badan'] / (tinggi_m ** 2)

            if bmi < 18.5:
                rekomendasi.append("BMI anda tergolong underweight. Pertimbangkan untuk menambah asupan kalori sehat")
            elif bmi >= 25:
                rekomendasi.append("BMI anda tergolong overweigth. Tingkatkan aktivitas fisik dan atur pola makan")

        # ===== Rekomendasi berdasarkan waktu tidur =====
        waktu_tidur = profile.get('waktu_tidur', '')
        if waktu_tidur:
            try:
                jam_tidur = float(waktu_tidur.split()[0] if ' ' in waktu_tidur else float(waktu_tidur))
                if jam_tidur < 7:
                    rekomendasi.append("Tingkatkan durasi tidur menjadi minimal 7-8 jam per malam untuk pemulihan optimal")
            except:
                pass

        # ===== Rekomendasi berdasarkan aktivitas =====
        if len(aktivitas) == 0:
            rekomendasi.append("Mulai catat aktivitas harian Anda untuk tracking lebih baik")
        elif len(aktivitas) < 3:
            rekomendasi.append("Tingkatkan konsistensi aktivitas fisik anda. Target minimal 3x per minggu")
        
        # Hitung rata-rata durasi aktivitas
        if aktivitas:
            total_durasi = sum(a.get('durasi', 0) for a in aktivitas)
            avg_durasi = total_durasi / len(aktivitas)

            if avg_durasi < 30:
                rekomendasi.append("Tingkatkan durasi aktivitas fisik menjadi minimal 30 menit per sesi")

        # ===== Rekomendasi berdasarkan preferensi olahraga =====
        pref_olahraga = profile.get('preferensi_olahraga', '')
        if not pref_olahraga or pref_olahraga.lower() == 'tidak ada':
            rekomendasi.append("Coba teukan jenis olahraga yang Anda sukai untuk meningkatkan konsistensi")

        # ===== Rekomendasi umum jika tidak ada =====
        if not rekomendasi:
            rekomendasi.append("Pertahankan pola hidup sehat Anda! Terus konsisten dengan target yang telah ditetapkan")
        
        return rekomendasi
    
    def get_rekoemendasi_by_kategori(self, user_id: int, kategori: str) -> List[str]:
        """
        Get rekomendasi berdasarkan kategori tertentu
        
        Args: 
            user_id: ID user
            kategori: 'kebugaran', 'nutrisi', atau 'motivasi'
            
        Returns:
            List of rekomendasi untuk kategori tersebut
        """
        kategori = kategori.lower()

        if kategori == 'kebugaran':
            return self._rekomendasi_kebugaran(user_id)
        elif kategori == 'nutrisi':
            return self._rekomendasi_nutrisi(user_id)
        elif kategori == 'motivasi':
            return self._rekomendasi_motivasi(user_id)
        else:
            return self.generate_rekomendasi(user_id) 
        
    def _rekomendasi_kebugaran(self, user_id: int) -> List[str]:
        """Rekomendasi untuk kebugaran"""
        rekomendasi = [
            "Lakukan pemanasan 5-10 menit sebelum olahraga",
            "Variasikan jenis olahraga untuk menghindari kebosanan",
            "Istirahat yang cukup antara sesi latihan intensif"
        ]

        aktivitas = self._get_recent_aktivitas(user_id, limit=7)
        if len(aktivitas) < 3:
            rekomendasi.insert(0, "Target olahraga minimal 3x seminggu untuk hasil optimal")

        return rekomendasi
    
    def _rekomendasi_nutrisi(self, user_id: int) -> List[str]:
        """Rekomendasi spesifik nutrisi"""
        profile = self._get_user_profile(user_id)
        rekomendasi = [
            "Konsumsi air putih minimal 8 gelas per hari",
            "Perbanyak sayur dan buah dalam menu harian",
            "Hindari makanan tinggi gula dan lemak jenuh"
        ]

        # Cek alergi
        if profile and profile.get('alergi'):
            alergi = profile['alergi']
            if alergi.lower() != 'tidak ada':
                rekomendasi.insert(0, f"Perhatikan alergi anda: {alergi}")

        return rekomendasi

    def _rekomendasi_motivasi(self, user_id: int) -> List[str]:
        """Rekomendasi motivasi"""
        return [
            "Rayakan setiap pencapaian kecil dalam perjalanan sehat Anda",
            "Konsistensi lebih penting daripada kesempurnaan",
            "Mulai dari yang kecil, fokus pada progress bukan perfection",
            "Jadikan kesehatan sebagai gaya hidup, bukan target jangka pendek"
        ]    