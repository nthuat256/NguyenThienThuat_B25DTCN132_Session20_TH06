"""Danh sách chờ nâng hạng ghế của Vietnam Airlines: xếp ưu tiên theo nhiều tiêu chí bằng một khóa tuple."""

TIERS = ("Bạch kim", "Vàng", "Titan", "Bạc", "Thường")  # thứ tự ưu tiên giảm dần
TIER_RANK = {name: k for k, name in enumerate(TIERS)}    # Bạch kim -> 0, ..., Thường -> 4


def make_waitlist():
    """Có sẵn. Dữ liệu mẫu: list (mã, tên, hạng thẻ, điểm tích lũy, giờ check-in) theo thứ tự đăng ký chờ."""
    return [("VN1001", "An", "Bạc", 52000, "06:40"), ("VN1002", "Bình", "Vàng", 88000, "06:55"),
            ("VN1003", "Chi", "Bạch kim", 150000, "07:20"), ("VN1004", "Dũng", "Vàng", 88000, "06:30"),
            ("VN1005", "Giang", "Titan", 61000, "06:10"), ("VN1006", "Hà", "Thường", 0, "06:05"),
            ("VN1007", "Khánh", "Vàng", 120000, "07:05")]


def check_tier(text):
    """Chuẩn hóa hạng thẻ (không phân biệt hoa thường, bỏ khoảng trắng thừa); trả tên đúng trong TIERS."""
    normalized = " ".join(text.split()).casefold()
    for tier in TIERS:
        if normalized == tier.casefold():
            return tier
    raise ValueError("Hạng thẻ phải là một trong: " + ", ".join(TIERS))


def _read_number(text, minimum, maximum, message):
    """Đọc số nguyên không âm và dùng thông báo riêng cho từng trường."""
    digits = text.strip()
    if not digits.isascii() or not digits.isdecimal():
        raise ValueError(message)
    digits = digits.lstrip("0") or "0"
    if len(digits) > len(str(maximum)):
        raise ValueError(message)
    value = int(digits)
    if not minimum <= value <= maximum:
        raise ValueError(message)
    return value


def add_passenger(waitlist, code, name, tier_text, points_text, time_text):
    """Thêm hành khách vào cuối danh sách chờ; trả mã. Kiểm tra theo thứ tự: mã, trùng mã, tên, hạng, điểm, giờ."""
    code = code.strip().upper()
    if len(code) != 6 or not code.startswith("VN") or not code.isascii() or not code[2:].isdigit():
        raise ValueError("Mã hành khách phải có dạng VN và 4 chữ số")
    if any(row[0] == code for row in waitlist):
        raise ValueError(f"Hành khách đã trong danh sách chờ: {code}")
    name = name.strip()
    if not name:
        raise ValueError("Tên hành khách không được để trống")
    tier = check_tier(tier_text)
    points = _read_number(points_text, 0, 10_000_000,
                          "Điểm tích lũy phải là số nguyên từ 0 đến 10000000")
    time = time_text.strip()
    if not (len(time) == 5 and time[2] == ":" and time.isascii()
            and time[:2].isdigit() and time[3:].isdigit()
            and time[:2] <= "23" and time[3:] <= "59"):
        raise ValueError("Giờ check-in phải có dạng HH:MM")

    # Chỉ thêm sau khi mọi trường đều hợp lệ.
    waitlist.append((code, name, tier, points, time))
    return code


def priority_list(waitlist):
    """List MỚI theo thứ tự ưu tiên: hạng thẻ cao trước, điểm cao trước, check-in sớm trước, mã nhỏ trước.

    Một lần sorted với khóa tuple; hạng thẻ so bằng TIER_RANK, không so chuỗi tên hạng; không sửa waitlist.
    """
    def priority_key(passenger):
        code, _, tier, points, time = passenger
        return TIER_RANK[tier], -points, time, code

    return sorted(waitlist, key=priority_key)


def upgrade(waitlist, seats_text):
    """Cấp k ghế hạng Thương gia cho k người đầu danh sách ưu tiên: xóa họ khỏi waitlist, trả list người được cấp."""
    if not waitlist:
        raise ValueError("Danh sách chờ đang trống")
    size = len(waitlist)
    seats = _read_number(seats_text, 1, size, f"Số ghế phải từ 1 đến {size}")
    selected = priority_list(waitlist)[:seats]
    selected_codes = {row[0] for row in selected}
    # Lọc trên danh sách gốc để giữ thứ tự đăng ký của người còn chờ.
    waitlist[:] = [row for row in waitlist if row[0] not in selected_codes]
    return selected
