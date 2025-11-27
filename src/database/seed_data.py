from database.db_manager import db_manager
from models.user import User
from models.mentor import Mentor
from models.profile_kesehatan import ProfileKesehatan
from models.target import Target
from models.aktivitas import Aktivitas


def seed_users():
    u = User()

    user1_id = u.create(
        username="john_doe",
        password="password123",
        nama="John Doe",
        role="User",
    )

    user2_id = u.create(
        username="jane_smith",
        password="password123",
        nama="Jane Smith",
        role="User",
    )

    mentor = Mentor()
    mentor_id = u.create(
        username="dr_mentor",
        password="password123",
        nama="Dr. Mentor",
        role="Mentor"
    )

    mentor_id = mentor.create_mentor(
        user_obj=User().get_by_username("dr_mentor"),
        spesialisasi="Gizi dan kebugaran"
    )

    return user1_id, user2_id, mentor_id

def seed_profiles(user1_id, user2_id):
    print("\nCreating sample profiles...")

    # USER 1
    p1 = ProfileKesehatan()
    p1.from_dict({
        "user_id": user1_id,
        "usia": 25,
        "tinggi_badan": 170,
        "berat_badan": 70,
        "jenis_kelamin": "L",
        "riwayat_penyakit": "Tidak ada",
        "alergi": "Tidak ada",
        "preferensi_olahraga": "Lari",
        "waktu_tidur": "7 jam"
    })
    pid1 = p1.save_or_update()
    print(f"Profile saved for user {user1_id} (ID: {pid1})")

    # USER 2
    p2 = ProfileKesehatan()
    p2.from_dict({
        "user_id": user2_id,
        "usia": 28,
        "tinggi_badan": 165,
        "berat_badan": 60,
        "jenis_kelamin": "P",
        "riwayat_penyakit": "Asma ringan",
        "alergi": "Debu",
        "preferensi_olahraga": "Yoga",
        "waktu_tidur": "8 jam"
    })
    pid2 = p2.save_or_update()
    print(f"Profile saved for user {user2_id} (ID: {pid2})")


def seed_targets(user1):
    t = Target()
    t.create(user1, "langkah", 10000, "User")
    t.create(user1, "kalori", 2000, "User")
    t.create(user1, "waktu_tidur", 8, "User")
    t.create(user1, "minum", 2, "User")

def seed_aktivitas(user1):
    a = Aktivitas()

    # Hitung Kalori Lari Sedang
    kalori_lari = a.hitung_kalori_olahraga(durasi_menit=30, intensitas="Sedang") 
    a.create(
        user_id=user1,
        jenis="lari",
        durasi=30,
        tanggal="2025-01-15",
        intensitas="Sedang",
        catatan="Pagi hari di taman",
        kalori=kalori_lari, # <--- BARU: Masukkan hasil hitungan
    )

    # Hitung Kalori Gym Tinggi
    kalori_gym = a.hitung_kalori_olahraga(durasi_menit=45, intensitas="Tinggi") 
    a.create(
        user_id=user1,
        jenis="gym",
        durasi=45,
        tanggal="2025-01-16",
        intensitas="Tinggi",
        catatan="Latihan beban",
        kalori=kalori_gym, # <--- BARU: Masukkan hasil hitungan
    )

def seed_all():
    print("=== Seeding Database ===")
    user1, user2, mentor = seed_users()
    seed_profiles(user1, user2)
    seed_targets(user1)
    seed_aktivitas(user1)
    print("=== Done ===")
