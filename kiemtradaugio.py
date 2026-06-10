products = [
    {'id': 'P01', 'name': 'Coca Cola', 'price': 15000},
    {'id': 'P02', 'name': 'Bánh mì', 'price': 20000}
]


def show_menu():
    print("="*60)
    print("QUẢN LÝ CỬA HÀNG - MINI STORE")
    print("="*60)
    print("1. Xem danh sách sản phẩm hiện có")
    print("2. Thêm một sản phẩm mới")
    print("3. Cập nhật giá sản phẩm theo ID")
    print("4. Thoát chương trình")
    print("="*60)
    
def get_validate_input(prompt, input_type: "str"):
    while True:
        user_input = input(prompt).strip()
        if not user_input:
            print("Dữ liệu nhập không được để trống! Nhập lại!")
        if input_type == "int":
            try:
                value = int(user_input)
                if value <= 0:
                    print("Dữ liệu phải là số nguyên dương! Nhập lại!")
                    continue
                return value
            except ValueError:
                print("Dữ liệu không hợp lệ! Nhập lại!")
        return user_input

def show_products():
    if not products:
        print("Cửa hàng hiện chưa có sản phẩm nào!")
        
    for item in products:
        print("-- Danh sách sản phẩm --")
        print(f"ID      | Tên sản phẩm         | Giá bán")
        print("-"*60)
        print(f"{item["id"]}     {item["name"]}    {item["price"]}")
        print("-"*60)
        
def input_trip(product):
    num_product = get_validate_input("Nhập số lượng sản phẩm mới: ", "int")
    for i in range(num_product):
        print(f"Nhập vào sản phẩm thứ {i+1}")
        while True:
            input_id = get_validate_input("Nhập vào ID sản phẩm: ", "int")
            for item in product:
                if(input_id == item.get("id")):
                    print("ID bị trùng! Vui lòng nhập lại!")
                    break
            else:
                input_name = get_validate_input("Nhập vào tên sản phẩm: ")
                input_price = get_validate_input("nhập vào giá sản phẩm: ", "int")
                
                product.append({
                    "id": input_id,
                    "name": input_name,
                    "price": input_price
                })
                print("Thêm sản phẩm thành công!")
                break
            
def update_price():
    found = False
    update_product = input("Nhập ID muốn cập nhật: ")
    update_product = update_product.upper().strip()
    for product in products:
        if product["id"] == update_product:
            print(f"Tìm thấy sản phẩm: {product["name"]} (giá hiện tại: {product["price"]})")
            product["price"] = input("Nhập giá mới: ")
            found = True
            print("Cập nhật thành công!")
    if not found:
        print("Không tìm thấy ID!")

def main():
    while True:
        show_menu()
        choice = input("Nhập vào lựa chọn (1-4): ")
        match choice:
            case "1":
                show_products()
            case "2":
                input_trip()
            case "3":
                update_price()
            case "4":
                print("Cảm ơn bạn đã sử dụng phần mềm!")
                break
            case _:
                print("Lựa chọn nhập không hợp lệ! Nhập lại!")
main()
            