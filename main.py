"""Chương trình menu dòng lệnh sao kê MB Bank. Chạy: python main.py"""
import sys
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


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    txs = make_txs()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            k_text = input("Số giao dịch: ").strip()
            try:
                k = int(k_text)
            except ValueError:
                k = 0
            if k <= 0:
                print("Lỗi: Số giao dịch phải là số nguyên dương")
            else:
                result = latest_first(txs, k)
                for tx in result:
                    print(tx[0] + " | " + tx[1] + " | " + money(tx[2]))

        elif choice == "2":
            content = input("Nội dung: ").strip()
            amount_text = input("Số tiền (âm là tiền ra): ").strip()
            try:
                tx = add_tx(txs, content, amount_text)
                print("Đã ghi " + tx[0] + ": " + money(tx[2]) + ".")
            except ValueError as error:
                print("Lỗi: " + str(error))

        elif choice == "3":
            n_text = input("Số phần tử: ").strip()
            try:
                n = int(n_text)
            except ValueError:
                n = 0
            if n < 1 or n > 100:
                print("Lỗi: Số phần tử phải là số nguyên từ 1 đến 100")
            else:
                print("số phần tử | getsizeof (byte)")
                for item_count, size in capacity_steps(n):
                    print(str(item_count) + " | " + str(size))

        elif choice == "4":
            print("n | insert(0) (ms) | đọc từ cuối (ms)")
            rows = benchmark(SIZES)
            for n, slow_ms, latest_ms in rows:
                print(str(n) + " | " + f"{slow_ms:.2f}" + " | " + f"{latest_ms:.2f}")

        elif choice == "5":
            print("Cảm ơn quý khách đã sử dụng MB Bank!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
