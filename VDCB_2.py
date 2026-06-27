# Câu 1. Endpoint hiện tại trong source code là gì?
# Endpoint hiện tại là:@app.get("/student")
# Đường dẫn API là:GET /student

# Câu 2. Vì sao khi gọi GET /students lại bị lỗi 404 Not Found?
# Vì trong chương trình không có endpoint /students.
# FastAPI chỉ khai báo:@app.get("/student")
# Nên khi truy cập:GET /students
# FastAPI không tìm thấy route phù hợp nên trả về lỗi:404 Not Found

# Câu 3. Vì sao tên endpoint /student chưa phù hợp với yêu cầu lấy danh sách sinh viên?
# /student mang nghĩa là một sinh viên (số ít).
# Trong khi yêu cầu là lấy danh sách tất cả sinh viên, nên endpoint nên dùng số nhiều:/students

# Câu 4. Vì sao dòng return students[0] chưa đúng với yêu cầu nghiệp vụ?
# return students[0]  ==> Chỉ trả về sinh viên đầu tiên trong danh sách.
# Trong khi yêu cầu là trả về toàn bộ danh sách sinh viên.
# Nên phải:return students

# Câu 5. API đúng theo yêu cầu khách hàng nên có đường dẫn là gì?
# GET /students

from fastapi import FastAPI

app = FastAPI()
students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"},
]

@app.get("/students")
def get_students():
    return students

# Chạy http://127.0.0.1:8000/students