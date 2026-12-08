"""Chương trình menu dòng lệnh sao kê MB Bank. Chạy: python main.py"""
from sao_ke import make_txs, money, add_tx, latest_first, capacity_steps, benchmark

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== MB BANK - SAO KÊ TÀI KHOẢN =====")
    print("1. Xem sao kê gần nhất")
    print("2. Ghi giao dịch")
    print("3. Quan sát dung lượng list")
    print("4. Đo bản cũ và bản mới")
    print("5. Thoát")


def read_count(prompt, message):
    try:
        return int(input(prompt))
    except ValueError:
        raise ValueError(message) from None


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    txs = make_txs()
    while True:
        try:
            show_menu()
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "1":
                message = "Số giao dịch phải là số nguyên dương"
                count = read_count("Số giao dịch: ", message)
                if count < 1:
                    raise ValueError(message)
                for code, content, amount in latest_first(txs, count):
                    print(f"{code} | {content} | {money(amount)}")
            elif choice == "2":
                content = input("Nội dung: ")
                amount = input("Số tiền (âm là tiền ra): ")
                tx = add_tx(txs, content, amount)
                print(f"Đã ghi {tx[0]}: {money(tx[2])}.")
            elif choice == "3":
                message = "Số phần tử phải là số nguyên từ 1 đến 100"
                count = read_count("Số phần tử: ", message)
                if not 1 <= count <= 100:
                    raise ValueError(message)
                print("số phần tử | getsizeof (byte)")
                for length, size in capacity_steps(count):
                    print(f"{length} | {size}")
            elif choice == "4":
                print("n | insert(0) (ms) | đọc từ cuối (ms)")
                for size, slow_ms, fast_ms in benchmark(SIZES):
                    print(f"{size} | {slow_ms:.2f} | {fast_ms:.2f}")
            elif choice == "5":
                print("Cảm ơn quý khách đã sử dụng MB Bank!")
                return
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print(f"Lỗi: {error}")
        except EOFError:
            return


if __name__ == "__main__":
    main()
