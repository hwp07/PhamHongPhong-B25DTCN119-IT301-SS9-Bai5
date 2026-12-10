"""Chương trình menu dòng lệnh bảng thông báo Tiki. Chạy: python main.py"""
from thong_bao import make_feed, push, latest, notice_at, bench_front, bench_index

FRONT_SIZES = (10000, 20000, 40000)
INDEX_SIZES = (2000, 4000, 8000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TIKI - THÔNG BÁO ĐƠN HÀNG =====")
    print("1. Xem các thông báo mới nhất")
    print("2. Thêm thông báo")
    print("3. Xem thông báo theo thứ tự")
    print("4. Đo so sánh với list")
    print("5. Thoát")


def print_bench_table(rows):
    """In bảng kết quả đo hiệu năng theo định dạng chuẩn."""
    print("n | list (ms) | danh sách liên kết (ms)")
    for n, ms_list, ms_linked in rows:
        print(f"{n} | {ms_list:.2f} | {ms_linked:.2f}")


def handle_benchmark():
    """Xử lý menu phụ cho chức năng 4."""
    print("1. Đo thêm vào đầu")
    print("2. Đo đọc theo vị trí")
    sub_choice = input("Chọn phép đo (1-2): ").strip()
    if sub_choice == "1":
        rows = bench_front(FRONT_SIZES)
        print_bench_table(rows)
    elif sub_choice == "2":
        rows = bench_index(INDEX_SIZES, probes=200)
        print_bench_table(rows)
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    feed = make_feed()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            k_text = input("Số thông báo: ")
            try:
                items = latest(feed, k_text)
                for idx, msg in enumerate(items, start=1):
                    print(f"{idx}. {msg}")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "2":
            content = input("Nội dung: ")
            try:
                push(feed, content)
                print(f"Đã thêm. Có {feed.size} thông báo.")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "3":
            pos_text = input("Thứ tự: ")
            try:
                msg = notice_at(feed, pos_text)
                print(msg)
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "4":
            handle_benchmark()

        elif choice == "5":
            print("Cảm ơn bạn đã mua sắm trên Tiki!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()