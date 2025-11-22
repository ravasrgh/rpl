from ..models.aktivitas import Aktivitas
from ..utils.validator import ValidationError
from ..utils.helpers import trim_string, safe_int

class AktivitasController():
    def __init__(self, aktivitas_UI):
        """ Butuh kode UI """
        self.UI = aktivitas_UI

    def catatAktivitas(self, user_ID: int):
        """
        Mencatat aktivitas baru berdasarkan input dari UI.

        Args:
            user_id: ID user yang sedang login / pemilik aktivitas.
        """
        data = self.UI.ambilInput() 
        if data is None:
            self.tampilkanError("Input aktivitas tidak lengkap")
            return
        
        jenis = trim_string(data.get("jenis"))
        durasi = safe_int(data.get("durasi"), default=0)
        tanggal = trim_string(data.get("tanggal"))

        if jenis == "" or durasi == 0 or tanggal == "":
            self.tampilkanError("Input aktivitas tidak lengkap")
            return

        aktivitas = Aktivitas()

        try:
            aktivitas.set_aktivitas(jenis, durasi, tanggal)
            if self.simpanAktivitas(user_ID, aktivitas):
                self.tampilkanSukses("Aktivitas berhasil dicatat")

        except ValidationError as e:
            self.tampilkanError(str(e))
        except Exception:
            self.tampilkanError("Terjadi kesalahan saat mencatat aktivitas")

    def simpanAktivitas(self, user_ID: int, aktivitas: Aktivitas) -> bool:
        """
        Menyimpan aktivitas ke database.

        Args:
            user_id: ID user pemilik aktivitas.
            aktivitas: Objek Aktivitas yang sudah tervalidasi.

        Returns:
            True jika insert berhasil, False jika gagal.
        """
        try:
            simpan_aktivitas = aktivitas.create(
                user_id = user_ID,
                jenis = aktivitas.jenis,
                durasi = aktivitas.durasi,
                tanggal = aktivitas.tanggal,
                intensitas = aktivitas.intensitas,
                catatan = aktivitas.catatan,
            )
            if simpan_aktivitas is not None:
                return True
            else:
                return False

        except ValidationError as e:
            self.tampilkanError(str(e))
            return False
        except Exception:
            self.tampilkanError("Gagal menyimpan aktivitas")
            return False

    def batalkanAktivitas(self):
        """
        Membatalkan proses pencatatan aktivitas.

        Returns:
            None
        """        
        konfirmasi = input("Yakin ingin membatalkan pencatatan aktivitas? (y/n): ")
        if str(konfirmasi).lower() == "y":
            self.UI.clearForm()
            self.tampilkanSukses("Pencatatan aktivitas dibatalkan")
        else:
            self.tampilkanSukses("Pencatatan tetap dilanjutkan")

    def tampilkanError(self, msg: str):
        """
        Menampilkan pesan error ke UI.

        Args:
            msg: Pesan error yang akan ditampilkan ke user.

        Returns:
            None
        """
        self.UI.tampilkanError(msg)

    def tampilkanSukses(self, msg: str):
        """
        Menampilkan pesan sukses ke UI.

        Args:
            msg: Pesan sukses yang akan ditampilkan ke user.

        Returns:
            None
        """
        self.UI.tampilkanSukses(msg)
