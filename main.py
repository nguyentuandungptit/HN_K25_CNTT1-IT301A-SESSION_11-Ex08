"""Chương trình menu dòng lệnh công thức khuyến mãi Haravan. Chạy: python main.py"""
from cong_thuc import Shop, money, eval_v1, eval_v2, set_formula, promo_prices, benchmark

SIZES = (1000, 2000, 4000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== HARAVAN - CÔNG THỨC KHUYẾN MÃI =====")
    print("1. Xem giá khuyến mãi")
    print("2. Đổi công thức")
    print("3. Thử công thức với một giá")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def handle_show_prices(shop):
    """Hiển thị công thức đang áp dụng và bảng giá khuyến mãi của từng sản phẩm."""
    print(f"Công thức: {shop.formula}")
    for code, name, original_price, promo_price in promo_prices(shop):
        print(f"{code} | {name} | {money(original_price)} -> {money(promo_price)}")


def handle_change_formula(shop):
    """Đọc công thức mới và áp dụng nếu hợp lệ với toàn bộ sản phẩm."""
    formula_text = input("Công thức: ")
    try:
        applied_formula = set_formula(shop, formula_text)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return
    print(f"Đã áp dụng: {applied_formula}")


def handle_test_formula():
    """Menu phụ chọn giải pháp 1 hoặc 2 để thử tính công thức với một giá gốc."""
    print("1. Giải pháp 1")
    print("2. Giải pháp 2")
    sub_choice = input("Chọn giải pháp (1-2): ").strip()
    if sub_choice not in ("1", "2"):
        print("Lựa chọn không hợp lệ.")
        return

    formula_text = input("Công thức: ")
    price_text = input("Giá gốc: ").strip()
    try:
        # Giá gốc phải là số nguyên không âm để đồng nhất với toán hạng số trong công thức
        if not price_text.isdigit():
            raise ValueError("Giá gốc phải là số nguyên không âm")
        base_price = int(price_text)
        evaluator = eval_v1 if sub_choice == "1" else eval_v2
        result = evaluator(formula_text, base_price)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return
    print(f"Kết quả: {money(result)}")


def handle_benchmark():
    """Đo và in bảng thời gian chạy giữa Giải pháp 1 và Giải pháp 2."""
    rows = benchmark(SIZES)
    print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
    for n, ms_v1, ms_v2 in rows:
        print(f"{n} | {ms_v1:.1f} | {ms_v2:.1f}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    # Khởi tạo cửa hàng với 3 sản phẩm mẫu và công thức mặc định "gia"
    shop = Shop()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "1":
                handle_show_prices(shop)
            elif choice == "2":
                handle_change_formula(shop)
            elif choice == "3":
                handle_test_formula()
            elif choice == "4":
                handle_benchmark()
            elif choice == "5":
                print("Đã lưu công thức. Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except EOFError:
            # Thoát sạch nếu luồng nhập kết thúc đột ngột
            break


if __name__ == "__main__":
    main()
