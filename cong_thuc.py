"""Nghiệp vụ công thức giá khuyến mãi dạng hậu tố trên Haravan.

Công thức viết dạng hậu tố (toán tử đứng sau hai toán hạng, không cần ngoặc), các phần cách nhau bằng khoảng trắng:
số nguyên không âm, biến gia (giá gốc), toán tử + - * / (/ là chia lấy phần nguyên //).
Ví dụ "gia 90 * 100 /" là giảm 10%; "gia 20000 -" là giảm 20.000đ.
"""
import timeit

OPS = ("+", "-", "*", "/")
INVALID = "Biểu thức không hợp lệ"
DIV_ZERO = "Không chia được cho 0"


def to_tokens(text, price):
    """Có sẵn. Tách công thức thành list: số (int) hoặc toán tử (str); gia thay bằng price. Phần lạ hoặc công thức trống báo
    ValueError(INVALID)."""
    parts = text.split()
    if not parts:
        raise ValueError(INVALID)
    tokens = []
    for part in parts:
        if part == "gia":
            tokens.append(price)
        elif part.isdigit():
            tokens.append(int(part))
        elif part in OPS:
            tokens.append(part)
        else:
            raise ValueError(INVALID)
    return tokens


def apply(op, a, b):
    """Có sẵn. a op b; chia cho 0 báo ValueError(DIV_ZERO)."""
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if b == 0:
        raise ValueError(DIV_ZERO)
    return a // b


def eval_v1(text, price):
    """Giải pháp 1. Giá trị công thức với gia = price. Lỗi: ValueError(INVALID) khi phần lạ, thiếu toán hạng, thừa toán hạng;
    ValueError(DIV_ZERO) khi chia cho 0 (xét theo thứ tự tính từ trái sang phải). Không làm đổi gì ngoài biến cục bộ."""
    tokens = to_tokens(text, price)

    # Lặp lại cho đến khi chỉ còn đúng 1 kết quả cuối cùng
    while len(tokens) > 1:
        op_index = -1
        for idx, token in enumerate(tokens):
            if isinstance(token, str):
                op_index = idx
                break

        # Còn nhiều hơn 1 phần tử nhưng không còn toán tử -> thừa toán hạng
        if op_index == -1:
            raise ValueError(INVALID)
        # Toán tử xuất hiện khi chưa có đủ 2 toán hạng đứng trước -> thiếu toán hạng
        if op_index < 2:
            raise ValueError(INVALID)

        result = apply(tokens[op_index], tokens[op_index - 2], tokens[op_index - 1])
        # Thay thế bộ (toán hạng 1, toán hạng 2, toán tử) bằng kết quả rồi ghép lại danh sách
        tokens = tokens[: op_index - 2] + [result] + tokens[op_index + 1 :]

    # Trường hợp công thức chỉ có đúng 1 toán tử (ví dụ "+")
    if isinstance(tokens[0], str):
        raise ValueError(INVALID)
    return tokens[0]


def eval_v2(text, price):
    """Giải pháp 2: cùng kết quả, cùng lỗi, cách làm khác, nhanh hơn rõ rệt; công thức 200.001 phần trong 1 giây."""
    tokens = to_tokens(text, price)
    stack = []

    # Duyệt một lượt từ trái sang phải bằng ngăn xếp (stack)
    for token in tokens:
        if isinstance(token, int):
            stack.append(token)
        else:
            if len(stack) < 2:
                raise ValueError(INVALID)
            # Lấy đúng thứ tự: toán hạng thứ hai (b) nằm trên đỉnh stack, toán hạng thứ nhất (a) nằm dưới
            b_operand = stack.pop()
            a_operand = stack.pop()
            stack.append(apply(token, a_operand, b_operand))

    # Nếu cuối cùng không còn đúng 1 giá trị (còn dư toán hạng) thì biểu thức sai
    if len(stack) != 1:
        raise ValueError(INVALID)
    return stack[0]


class Shop:
    """Có sẵn. Sản phẩm (mã, tên, giá gốc) và công thức đang áp dụng."""

    def __init__(self):
        self.products = [("SP01", "Áo thun", 250000), ("SP02", "Quần jean", 480000), ("SP03", "Mũ lưỡi trai", 120000)]
        self.formula = "gia"


def money(value):
    """Có sẵn. 225000 -> "225.000đ"."""
    return ("-" if value < 0 else "") + f"{abs(value):,}".replace(",", ".") + "đ"


def set_formula(shop, text):
    """Đổi công thức (bỏ khoảng trắng thừa): phải tính được (eval_v2) cho mọi sản phẩm và không ra giá âm, không thì báo lỗi của
    eval_v2 hoặc ValueError("Giá sau khuyến mãi của <mã> bị âm") (sản phẩm đầu tiên bị âm) và giữ công thức cũ. Trả về công thức."""
    # Gộp nhiều khoảng trắng liên tiếp thành một dấu cách
    normalized_formula = " ".join(text.split())

    # Kiểm tra trước trên toàn bộ sản phẩm; có lỗi sẽ thoát ra trước khi cập nhật shop.formula
    for code, _name, price in shop.products:
        promo = eval_v2(normalized_formula, price)
        if promo < 0:
            raise ValueError(f"Giá sau khuyến mãi của {code} bị âm")

    shop.formula = normalized_formula
    return shop.formula


def promo_prices(shop):
    """List (mã, tên, giá gốc, giá khuyến mãi) theo công thức hiện tại."""
    return [
        (code, name, price, eval_v2(shop.formula, price))
        for code, name, price in shop.products
    ]


def benchmark(sizes):
    """Với từng n: công thức "gia" + n lần " 1 +"; đo (ms) eval_v1 và eval_v2 với giá 100. Trả về list bộ (n, ms 1, ms 2)."""
    formulas = [(n, "gia" + " 1 +" * n) for n in sizes]
    best = {n: [float("inf"), float("inf")] for n in sizes}
    evaluators = (eval_v1, eval_v2)

    # Đo xen kẽ nhiều vòng và lấy min để giảm nhiễu xung nhịp CPU
    for _ in range(4):
        for n, formula in formulas:
            for idx, evaluator in enumerate(evaluators):
                elapsed_ms = timeit.timeit(lambda fn=evaluator, expr=formula: fn(expr, 100), number=1) * 1000
                if elapsed_ms < best[n][idx]:
                    best[n][idx] = elapsed_ms

    return [(n, best[n][0], best[n][1]) for n in sizes]
