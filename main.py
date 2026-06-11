import logging

logging.basicConfig(
    filename="momo_transactions.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
balance = 0
def deposit_money():
    global balance
    print("\n--- NẠP TIỀN VÀO VÍ ---")
    while True:
        try:
            amount = int(input("Nhập số tiền cần nạp: "))
            if amount <= 0:
                raise ValueError
            balance += amount

            print(f"\nNạp tiền thành công: +{amount:,} VND")
            print(f"Số dư hiện tại: {balance:,} VND")

            logging.info(
                f"Deposit successful: +{amount} VND. "
                f"Current Balance: {balance}"
            )
            break
        except ValueError:
            print("Lỗi: Vui lòng nhập số tiền hợp lệ.")
            logging.error(
                "ValueError: Invalid numeric input "
                "or invalid amount for deposit."
            )

def transfer_money():
    global balance
    print("\n--- CHUYỂN TIỀN ---")
    phone = input(
        "Nhập số điện thoại người nhận: "
    ).strip()
    if not phone.isdigit() or len(phone) != 10:
        print("Lỗi: Số điện thoại không hợp lệ.")
        return
    try:
        amount = int(
            input("Nhập số tiền cần chuyển: ")
        )
        if amount <= 0:
            raise ValueError
        if amount > balance:
            print(
                "\nGiao dịch thất bại: "
                "Số dư của bạn không đủ."
            )
            print(
                f"Số dư hiện tại: "
                f"{balance:,} VND"
            )
            logging.error(
                f"Insufficient balance. "
                f"Attempted to transfer {amount} VND "
                f"with balance {balance} VND."
            )
            return
        if amount >= 10000000:
            logging.warning(
                f"High value transaction detected: "
                f"{amount} VND to {phone}"
            )
        balance -= amount
        print(
            f"\nChuyển tiền thành công tới "
            f"số điện thoại {phone}."
        )
        print(
            f"Số tiền đã chuyển: "
            f"{amount:,} VND"
        )
        print(
            f"Số dư còn lại: "
            f"{balance:,} VND"
        )
        logging.info(
            f"Transfer successful: -{amount} VND "
            f"to {phone}. "
            f"Current Balance: {balance}"
        )
    except ValueError:
        print(
            "Lỗi: Số tiền giao dịch "
            "phải lớn hơn 0."
        )
        logging.error(
            "ValueError: Invalid numeric input "
            "or invalid amount for transfer."
        )

def read_logs():
    print(
        "\n--- 5 SỰ KIỆN GẦN NHẤT "
        "TRONG HỆ THỐNG ---"
    )
    try:
        with open(
            "momo_transactions.log",
            "r",
            encoding="utf-8"
        ) as file:
            logs = file.readlines()

        if len(logs) == 0:
            print(
                "Chưa có lịch sử giao dịch nào "
                "trong hệ thống."
            )
            return
        for index, log in enumerate(
            logs[-5:],
            start=1
        ):
            print(f"{index}. {log.strip()}")
    except FileNotFoundError:
        print(
            "Chưa có lịch sử giao dịch nào "
            "trong hệ thống."
        )

def show_balance():
    print("\n--- SỐ DƯ VÍ MOMO ---")
    print(f"Số dư hiện tại: {balance:,} VND")

    logging.info(
        f"Balance checked. "
        f"Current Balance: {balance}"
    )

def display_menu():
    print("\n========== VÍ MOMO GIẢ LẬP ==========")
    print("1. Nạp tiền vào ví")
    print("2. Chuyển tiền")
    print("3. Xem lịch sử hệ thống")
    print("4. Xem số dư tài khoản")
    print("5. Thoát chương trình")
    print("=====================================")
def main():
    while True:
        display_menu()

        choice = input(
            "Chọn chức năng (1-5): "
        ).strip()

        if choice == "1":
            deposit_money()
        elif choice == "2":
            transfer_money()
        elif choice == "3":
            read_logs()
        elif choice == "4":
            show_balance()
        elif choice == "5":
            logging.info("System shutdown")
            print(
                "\nCảm ơn bạn đã sử dụng dịch vụ."
            )
            break
        else:
            print(
                "Lựa chọn không hợp lệ."
            )


if __name__ == "__main__":
    main()

