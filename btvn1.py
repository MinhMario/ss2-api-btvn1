from fastapi import FastAPI

app = FastAPI()
students = ["An", "Binh", "Cuong"]

@app.get("/students")
def get_students():
    return students 
#Khi FastAPI nhận return "Danh sach sinh vien: ...", nó tự động đóng gói thành JSON — nhưng một chuỗi text thì JSON chỉ biết biểu diễn là "Danh sach sinh vien: [\"An\", \"Binh\", ...]"
# REST chuẩn dùng danh từ số nhiều, viết thường cho endpoint. Động từ như get, create, delete không cần thiết