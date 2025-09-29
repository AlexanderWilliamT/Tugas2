from fastapi.testclient import TestClient
# Asumsi: Anda telah memperbaiki error dan 'app' dapat diimpor
from modules.users.main import app 

# TestClient memungkinkan kita untuk memanggil API di dalam kode Python
client = TestClient(app)

# --- KONSTANTA DATA UNTUK MEMPERMUDAH ---
ADMIN_HEADERS = {"X-User-Role": "admin", "X-User-Id": "1"} # Asumsi ID 1 adalah Admin
STAFF_ID_2_HEADERS = {"X-User-Role": "staff", "X-User-Id": "2"} # Asumsi ID 2 adalah Staff

def test_create_user_success():
    """Tes skenario berhasil membuat user baru."""
    response = client.post(
        "/users/",
        json={
            "username": "userstaffa",
            "email": "user.a@tester.com",
            "role": "staff",
            "password": "SecurePassword1!"
        }
    )
    assert response.status_code == 201
    data = response.json()
    assert data["username"] == "userstaffa"
    assert data["email"] == "user.a@tester.com"
    assert "id" in data

def test_create_user_invalid_password():
    """Tes skenario gagal karena password tidak memenuhi syarat (422)."""
    response = client.post(
        "/users/",
        json={
            "username": "usertestfail",
            "email": "testfail@email.com",
            "role": "staff",
            "password": "salah" # Password melanggar REGEX
        }
    )
    assert response.status_code == 422 # Unprocessable Entity


def test_get_all_users_as_admin():
    """Tes skenario berhasil mendapatkan semua user sebagai admin (200)."""
    response = client.get("/users/", headers=ADMIN_HEADERS)
    assert response.status_code == 200
    # Memastikan responsenya adalah sebuah list (daftar)
    assert isinstance(response.json(), list)

def test_get_all_users_as_staff_forbidden():
    """Tes skenario gagal mendapatkan semua user sebagai staff (403)."""
    response = client.get("/users/", headers=STAFF_ID_2_HEADERS)
    assert response.status_code == 403 # Forbidden


def test_get_own_user_as_staff():
    """Tes skenario staff berhasil melihat datanya sendiri (200)."""
    # 1. Buat user baru untuk mendapatkan ID yang pasti
    new_user_data = {
        "username": "userstaffself",
        "email": "staff.self@email.com",
        "role": "staff",
        "password": "SelfPassword1@"
    }
    response_create = client.post("/users/", json=new_user_data)
    assert response_create.status_code == 201
    user_id = response_create.json()["id"]

    # 2. Minta data user tersebut dengan header yang sesuai
    headers = {"X-User-Role": "staff", "X-User-Id": str(user_id)}
    response_get = client.get(f"/users/{user_id}", headers=headers)
    
    assert response_get.status_code == 200
    assert response_get.json()["id"] == user_id

def test_get_other_user_as_staff_forbidden():
    """Tes skenario staff gagal melihat data user lain (403/404)."""
    # Target ID 1 (Admin)
    target_user_id = 1 
    
    # Header untuk staff dengan ID 2
    response = client.get(f"/users/{target_user_id}", headers=STAFF_ID_2_HEADERS)
    # Ekspektasi adalah 403 karena staff mencoba melihat ID lain
    assert response.status_code == 403 

def test_delete_user_as_admin():
    """Tes skenario admin berhasil menghapus user (200)."""
    # 1. Buat user yang akan dihapus
    response_create = client.post("/users/", json={
        "username": "usertodelete", "email": "hapus@user.com", "role": "staff", "password": "PasswOrdtodelete1!"
    })
    assert response_create.status_code == 201
    user_id = response_create.json()["id"]

    # 2. Hapus user tersebut sebagai admin
    response_delete = client.delete(f"/users/{user_id}", headers=ADMIN_HEADERS)
    assert response_delete.status_code == 200

    # 3. Pastikan user sudah benar-benar tidak ada
    # Gunakan header admin untuk mencoba membaca data yang sudah dihapus
    response_get = client.get(f"/users/{user_id}", headers=ADMIN_HEADERS)
    assert response_get.status_code == 404 # Not Found