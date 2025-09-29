from fastapi import FastAPI

# 1. Impor setiap router dari modul users
from modules.users.routes import createusers, readusers, updateusers, deleteusers


app = FastAPI(
    title="CRUD ",
    description="Tugas Kapita Selekta Analitika Data.",
    version="1.0.0"
)

# 3. Daftarkan setiap router ke aplikasi utama
# FastAPI akan otomatis menggabungkan semua endpoint dari setiap router
app.include_router(createusers.router)
app.include_router(readusers.router)
app.include_router(updateusers.router)
app.include_router(deleteusers.router)



# 4. (Opsional) Buat endpoint root untuk pengetesan
@app.get("/")
def root():
    """
    Endpoint.
    """
    return {"message": "Hasil Submit"}