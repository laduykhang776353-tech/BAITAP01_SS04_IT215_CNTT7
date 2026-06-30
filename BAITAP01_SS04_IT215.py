from fastapi import FastAPI
app = FastAPI()
products = [
    {"id": 1, "name": "Laptop Dell", "price": 15000000},
    {"id": 2, "name": "Chuột Logitech", "price": 350000},
    {"id": 3, "name": "Bàn phím cơ", "price": 1200000}
]
@app.get("/products/{product_id}")
def get_product_detail(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product

    return {
        "message": "Không tìm thấy sản phẩm"
    }

# Khi gọi GET /products/1, vì sao API trả về 404 Not Found?
# Vì API hiện tại chỉ khai báo endpoint, là một đường dẫn cố định nên FastAPI chỉ chấp nhận URL đó

# Dòng code đang khai báo sai Path Parameter: @app.get("/products/product_id")

# Vì sao /products/product_id không phải là Path Parameter?
# Trong FastAPI, Path Parameter phải được đặt trong dấu ngoặc nhọn {}.
# Còn tròn trường hợp trên được hiểu là một URL cố định có tên là product_id, không phải giá trị tuyền từ URL

# Endpoint đúng cần sửa thành gì?
# Endpoint đúng là: @app.get("/products/{product_id}")