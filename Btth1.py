import logging
pocket = 0
logging.basicConfig(
    filename="momo_transactions.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    force = True
)

def Choice1():
    global pocket
    try:
        input_moremoney = int(input("Nhập số tiền bạn muốn thêm vào ví tiền."))
        if input_moremoney < 0:
            print("Lỗi: Số tiền giao dịch phải lớn hơn 0.")
            logging.error(f"InvalidAmountError: Attempted to process {input_moremoney:,} VND.")
        else:
            print(f"Nạp tiền thành công: {input_moremoney:,}")
            pocket += input_moremoney
            print(f"Số dư còn lại: {pocket:,} VND.")
    except ValueError:
        print("Lỗi: Vui lòng nhập số tiền hợp lệ")
        logging.error("ValueError: Invalid numeric input for deposit.")

def Choice2():
    global pocket
    number_earn = input("Nhập số điện thoại người nhận: ")
    try:
        transfer_money = int(input("Nhập số tiền bạn cần chuyển: "))
        if transfer_money < 0:
            print("Lỗi: Số tiền giao dịch phải lớn hơn 0.")
            logging.error(f"InvalidAmountError: Attempted to process {transfer_money} VND")
        elif transfer_money > pocket:
            print("Giao dịch thất bại: Số dư của bạn không đủ.")
            logging.error(f"InsufficientBalanceError: Attempted to transfer {transfer_money} VND with balance {pocket} VND.")
            print(f"Số dư còn lại: {pocket:,} VND.")
        elif transfer_money >= 10000000:
            logging.warning(f"High value transaction detected: {transfer_money:,} VND to {number_earn}")
            pocket -= transfer_money
            logging.info(f"Transfer successful: {transfer_money:,} VND to {number_earn}. Current Balance: {pocket:,}")
            print(f"Số dư còn lại: {pocket:,} VND.")
        else:
            pocket -= transfer_money
            logging.info(f"Transfer successful: {transfer_money:,} VND to {number_earn}. Current Balance: {pocket:,}")
    except ValueError:
        print("Lỗi: Vui lòng nhập số tiền hợp lệ")
        logging.error("ValueError: Invalid numeric input for deposit.")

def Choice3():
    print("--- 5 SỰ KIỆN GẦN NHẤT TRONG HỆ THỐNG ---")
    
def Choice4():
    global pocket
    print("--- SỐ DƯ VÍ MOMO ---")
    print(f"Số dư hiện tại: {pocket} VND")
    logging.info(f"Balance checked. Current Balance: {pocket}")
    
def main_menu():
    while True:
        print("========== VÍ MOMO GIẢ LẬP ==========")
        print("1. Nạp tiền vào ví")
        print("2. Chuyển tiền")
        print("3. Xem lịch sử hệ thống")
        print("4. Xem số dư tài khoản")
        print("5. Thoát chương trình ")
        print("===============================================")
        choice = input("Chọn chức năng (1-5):")
        try:
            choice = int(choice)
            if choice == 1:
                Choice1()
            elif choice == 2:
                Choice2()
            elif choice == 3:
                Choice3()
            elif choice == 4:
                Choice4()
            elif choice == 5:
                print("Thoát chương trình. Tạm biệt")
                logging.info("System shutdown")
                break
            else:
                print("Lỗi: Vui lòng chọn đúng số trong khoảng từ 1 đến 5.")
        except ValueError:
            print("Lỗi kiểu nhập dữ liệu. Vui lòng nhập lại số nguyên từ 1 đến 5.")

main_menu()            