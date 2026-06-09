raw_logs = []
processed_logs = []


def clean_logs(log_text):
    """
    Làm sạch dữ liệu log.

    Args:
        log_text (str): Chuỗi log thô.

    Returns:
        list: Danh sách log đã làm sạch.
    """

    remove_chars = "!@#$"
    translation_table = str.maketrans("", "", remove_chars)
    cleaned_text = log_text.translate(translation_table)
    logs = [log.strip() for log in cleaned_text.split(";") if log.strip()]

    return logs


def filter_danger_logs():
    """
    Lọc các log chứa ERROR hoặc CRITICAL.

    Returns:
        list: Danh sách log nguy hiểm.
    """

    global processed_logs

    processed_logs = [
        log
        for log in raw_logs
        if "ERROR" in log.upper()
        or "CRITICAL" in log.upper()
    ]

    return processed_logs


def mask_ip_logs():
    """
    Mã hóa IP trong các log nguy hiểm.

    Returns:
        list: Danh sách log đã mã hóa IP.
    """

    masked_logs = []
    for log in processed_logs:
        words = log.split()
        
        for i in range(len(words)):
            if "." in words[i]:
                ip_parts = words[i].split(".")
                if len(ip_parts) == 4:
                    words[i] = ".".join(
                        [ip_parts[0], ip_parts[1], "*", "*"]
                    )

        masked_logs.append(" ".join(words))

    return masked_logs


def load_log_data():
    """
    Chức năng nhập dữ liệu log.
    """

    global raw_logs

    print("\n--- NẠP DỮ LIỆU LOG ---")
    log_text = input("Nhập chuỗi log thô (cách nhau bởi dấu ;): ").strip()

    if not log_text:
        print("Dữ liệu không được để trống!")
        return

    raw_logs = clean_logs(log_text)

    print(f"Đã làm sạch và lưu {len(raw_logs)} dòng log vào hệ thống.")


def show_danger_logs():
    """
    Chức năng lọc log nguy hiểm.
    """

    if not raw_logs:
        print("\nChưa có dữ liệu log, vui lòng thực hiện chức năng 1")
        return

    result = filter_danger_logs()

    print("\n--- LỌC CẢNH BÁO ---")

    if not result:
        print("Không tìm thấy cảnh báo nguy hiểm.")
        return

    print(f"Tìm thấy {len(result)} cảnh báo nguy hiểm:")

    for log in result:
        print(f"- {log}")


def show_masked_logs():
    """
    Chức năng mã hóa IP.
    """

    if not raw_logs:
        print("\nChưa có dữ liệu log, vui lòng thực hiện chức năng 1")
        return

    if not processed_logs:
        print("\nChưa có log nguy hiểm. Hãy thực hiện chức năng 2 trước.")
        return

    masked_logs = mask_ip_logs()

    print("\n--- MÃ HÓA IP ---")

    if not masked_logs:
        print("Không có dữ liệu để mã hóa.")
        return

    print("Báo cáo log an toàn:")

    for index, log in enumerate(masked_logs, start=1):
        print(f"{index}. {log}")


def main():
    while True:

        print("\n============= SECURITY LOG ANALYZER =============")
        print("1. Nhập và làm sạch dữ liệu Log thô")
        print("2. Lọc các Log cảnh báo mức độ cao (ERROR/CRITICAL)")
        print("3. Mã hóa địa chỉ IP (Masking)")
        print("4. Đóng hệ thống")
        print("=================================================")

        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            load_log_data()

        elif choice == "2":
            show_danger_logs()

        elif choice == "3":
            show_masked_logs()

        elif choice == "4":
            print("\nĐóng hệ thống thành công!")
            break

        else:
            print("Lựa chọn không hợp lệ. Vui lòng nhập từ 1-4.")


main()