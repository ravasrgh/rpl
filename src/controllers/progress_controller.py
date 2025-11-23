""" Implementation of ProgressController from DPPL2 """
""" Temporary, testing kalau UI and model udah jadi """

from ..database.db_manager import db_manager

class ProgressController():

    def __init__(self, progress_ui):
        """ Butuh kode UI and Model """
        self.db = db_manager
        self.UI = progress_ui
        
    def lihatLaporan(self, user_id: int):
        """ Menampilkan laporan progress pengguna """
        data = self.getData(user_id)
        if self.isDataKosong(data) is True:
            self.tampilkanError("Belum ada data progress yang tercatat")
            return None
        
        self.UI.tampilkanTabel(data)
        self.UI.tampilkanGrafik(data)
        self.tampilkanSukses("Laporan progress berhasil ditampilkan")

    def getData(self, user_id: int):
        """ Mengambil data progress dari sumber data user """
        query = """ SELECT tanggal, durasi, kalori, catatan,
                    FROM progress_data
                    WHERE user_id = ?
                    ORDER BY tanggal ASC
                """
        listData = []
        rows = self.db.execute_query(query, (user_id,), fetch_one=True)
        return rows or listData

    def isDataKosong(self, data):
        """ Meriksa apakah data kosong """
        if data is None or len(data) == 0:
            return True
        else:
            return False

    def tampilkanError(self, msg: str):
        """
        Menampilkan pesan error ke UI.
        """
        self.UI.tampilkanError(msg)

    def tampilkanSukses(self, msg: str):
        """
        Menampilkan pesan sukses ke UI.
        """
        self.UI.tampilkanSukses(msg)