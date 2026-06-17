import logging

# =========================
# LOGGING CONFIG
# =========================
logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

logger = logging.getLogger(__name__)

# =========================
# ERROR CODES
# =========================
ERROR_CODES = {
    "ERR-E01": "[Lỗi] (ERR-E01): Mã thiết bị này không tồn tại trong danh sách hệ thống!",
    "ERR-E02": "[Lỗi] (ERR-E02): Số liệu lỗi! Chỉ số mới không được nhỏ hơn chỉ số cũ!",
    "ERR-E03": "[Lỗi] (ERR-E03): Định dạng không hợp lệ! Chỉ số điện phải là số lớn hơn hoặc bằng 0!",
    "ERR-E04": "[Lỗi] (ERR-E04): Thao tác bị hủy! Thiết bị này đã được kích hoạt trạng thái OVERLOAD từ trước!",
    "ERR-E05": "[Lỗi] (ERR-E05): Lựa chọn sai! Vui lòng nhập đúng số thứ tự chức năng từ 1 đến 5!"
}

# =========================
# SAMPLE DATA
# =========================
devices_list = [
    {
        "id": "M01",
        "location": "Mechanical Shop A",
        "old_index": 1000,
        "new_index": 7000,
        "status": "Normal"
    },
    {
        "id": "M02",
        "location": "Factory B",
        "old_index": 2000,
        "new_index": 5000,
        "status": "Normal"
    },
    {
        "id": "M03",
        "location": "Factory C",
        "old_index": 1000,
        "new_index": 9000,
        "status": "Overload"
    }
]


# Kích hoạt trạng thái cảnh báo quá tải
def trigger_overload_alert(devices_list):
    """
    Kích hoạt trạng thái cảnh báo OVERLOAD cho thiết bị giám sát.

    Chức năng:
    - Tiếp nhận mã thiết bị từ người dùng.
    - Kiểm tra thiết bị có tồn tại trong hệ thống hay không.
    - Kiểm tra trạng thái hiện tại của thiết bị.
    - Tính lượng điện tiêu thụ theo công thức:
        new_index - old_index
    - Nếu lượng điện tiêu thụ vượt quá 5000 kWh:
        + Chuyển trạng thái từ "Normal" sang "Overload".
        + Ghi log cảnh báo WARNING.
    - Nếu thiết bị đã ở trạng thái "Overload":
        + Hiển thị mã lỗi ERR-E04.
    - Nếu mã thiết bị không tồn tại:
        + Hiển thị mã lỗi ERR-E01.

    Args:
        devices_list (list):
            Danh sách chứa các thiết bị giám sát
            dưới dạng dictionary.

    Returns:
        None
    """

    logger.debug(
        f"Đang kiểm tra OVERLOAD cho "
        f"{len(devices_list)} thiết bị"
    )

    device_id = input(
        "Nhập mã thiết bị cần kích hoạt cảnh báo: "
    ).strip()

    logger.debug(
        f"Người dùng nhập mã thiết bị: {device_id}"
    )

    found_device = None

    # Tìm thiết bị
    for device in devices_list:

        if device["id"] == device_id:
            found_device = device
            break

    # Không tìm thấy thiết bị
    if found_device is None:

        logger.error(
            f"[Lỗi]: Không tìm thấy thiết bị "
            f"có mã {device_id}"
        )

        print(ERROR_CODES["ERR-E01"])
        return

    # Đã overload từ trước
    if found_device["status"] == "Overload":

        logger.warning(
            f"[Cảnh báo]: Thiết bị {device_id} "
            f"đã ở trạng thái OVERLOAD"
        )

        print(ERROR_CODES["ERR-E04"])
        return

    # Tính lượng điện tiêu thụ
    total_consumption = (
        found_device["new_index"] -
        found_device["old_index"]
    )

    logger.debug(
        f"Thiết bị {device_id} tiêu thụ "
        f"{total_consumption} kWh"
    )

    # Kiểm tra vượt ngưỡng
    if total_consumption > 5000:

        found_device["status"] = "Overload"

        logger.warning(
            f"[Cảnh báo]: Thiết bị {device_id} "
            f"đã vượt ngưỡng tiêu thụ an toàn "
            f"và được chuyển sang OVERLOAD"
        )

        print(
            f"Thiết bị {device_id} "
            f"đã được chuyển sang trạng thái OVERLOAD."
        )

    else:

        logger.info(
            f"[Thông tin]: Thiết bị {device_id} "
            f"không vượt ngưỡng tiêu thụ an toàn"
        )

        print(
            f"Thiết bị {device_id} "
            f"chưa vượt ngưỡng tiêu thụ an toàn."
        )


# =========================
# MAIN
# =========================
def main():

    logger.info(
        "[Thành công]: Hệ thống Smart Energy Monitor khởi động"
    )

    while True:

        print("\n" + "=" * 95)
        print(f"{'SMART ENERGY MONITOR SYSTEM':^95}")
        print("=" * 95)

        print("1. Xem danh sách thiết bị giám sát")
        print("2. Cập nhật chỉ số điện tiêu thụ")
        print("3. Kích hoạt trạng thái cảnh báo quá tải")
        print("4. Tính tổng lượng điện & Chi phí năng lượng")
        print("5. Thoát hệ thống")

        print("=" * 95)

        try:

            choice = int(
                input("Nhập lựa chọn chức năng: ")
            )

            logger.debug(
                f"Người dùng chọn chức năng: {choice}"
            )

            match choice:

                case 1:
                    pass

                case 2:
                    pass

                case 3:
                    trigger_overload_alert(devices_list)

                case 4:
                    pass

                case 5:

                    logger.info(
                        "[Thành công]: Người dùng đã thoát hệ thống"
                    )

                    print(
                        "Đã thoát khỏi hệ thống Smart Energy Monitor."
                    )

                    break

                case _:

                    logger.error(
                        "[Lỗi]: Người dùng nhập sai lựa chọn menu"
                    )

                    print(ERROR_CODES["ERR-E05"])

        except ValueError:

            logger.error(
                "[Lỗi]: Người dùng nhập sai kiểu dữ liệu menu"
            )

            print(ERROR_CODES["ERR-E05"])


# RUN PROGRAM
if __name__ == "__main__":
    main()