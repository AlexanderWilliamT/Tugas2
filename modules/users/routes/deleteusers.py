from fastapi import APIRouter, HTTPException, Header, status
from typing import Annotated
# Menggunakan db_users sesuai permintaan Anda
from modules.users.db import db_users 

router = APIRouter()

@router.delete("/users/{user_id}", status_code=status.HTTP_200_OK, tags=["Users"])
def delete_user(user_id: int, x_user_role: Annotated[str, Header()]):
    
    if x_user_role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN, 
            detail="Akses ditolak. Tindakan ini hanya dapat dilakukan oleh administrator."
        )

    global db_users
    user_index = next((i for i, u in enumerate(db_users) if u["id"] == user_id), -1)

    if user_index == -1:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail=f"Pengguna dengan ID {user_id} tidak ditemukan."
        )

    db_users.pop(user_index)
    
    return {"message": f"Data pengguna dengan ID {user_id} telah berhasil dihapus."}