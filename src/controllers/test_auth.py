import sys
from PyQt6.QtWidgets import QApplication
from src.controllers.auth_controller import AuthControll
from src.views.login_ui import LoginUI
from src.views.register_ui import RegisterUI
from src.models.user import User

def seed_dummy_users():
    dummy = [
        {"username": "user1", "password": "pass1", "nama": "User Satu", "role": "User"},
        {"username": "mentor1", "password": "pass2", "nama": "Mentor Satu", "role": "Mentor"},
    ]
    for d in dummy:
        try:
            if User().get_by_username(d["username"]) is None:
                u = User()
                u.create(
                    username=d["username"],
                    password=d["password"],
                    nama=d["nama"],
                    role=d["role"]
                )
        except Exception:
            pass

    print("✅ Seed dummy selesai.")

def main():
    seed_dummy_users()
    app = QApplication(sys.argv)
    
    login_ui = LoginUI()
    register_ui = RegisterUI()

    ctrl = AuthControll(login_ui, register_ui)
    ctrl.show()
    sys.exit(app.exec())
    
if __name__ == "__main__":
    main()
