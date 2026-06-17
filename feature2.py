import logging

logging.basicConfig(
    filename="energy.log",
    filemode="a",
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

logger = logging.getLogger(__name__)

ERRORS = {
    "ERR-E01": "[Lỗi] (ERR-E01): Mã thiết bị này không tồn tại trong danh sách hệ thống!",
    "ERR-E02": "[Lỗi] (ERR-E02): Số liệu lỗi! Chỉ số mới không được nhỏ hơn chỉ số cũ!",
    "ERR-E03": "[Lỗi] (ERR-E03): Định dạng không hợp lệ! Chỉ số điện phải là số lớn hơn hoặc bằng 0!",
    "ERR-E04": "[Lỗi] (ERR-E04): Thao tác bị hủy! Thiết bị này đã được kích hoạt trạng thái OVERLOAD từ trước!",
    "ERR-E05": "[Lỗi] (ERR-E05): Lựa chọn sai! Vui lòng nhập đúng số thứ tự chức năng từ 1 đến 5!"
}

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


def find_device(devices_list, device_id):
    """
    Tìm thiết bị theo mã.

    Args:
        devices_list (list): Danh sách thiết bị.
        device_id (str): Mã thiết bị cần tìm.

    Returns:
        dict | None: Trả về thiết bị nếu tìm thấy, ngược lại trả về None.
    """
    for device in devices_list:
        if device["id"].lower() == device_id.lower():
            return device
    return None


def input_device_id(devices_list):
    """
    Nhập và kiểm tra mã thiết bị.

    Returns:
        dict: Thông tin thiết bị hợp lệ.
    """
    while True:
        device_id = input("Nhập mã thiết bị: ").strip()
        if len(device_id) == 0:
            print("Mã thiết bị không được để trống, vui lòng nhập lại!")
            continue
        device = find_device(devices_list, device_id)
        if device is None:
            print(ERRORS["ERR-E01"])
            logging.warning(
                "ERR-E01 - Device '%s' does not exist.",
                device_id.upper()
            )
            continue
        else:
            break

    logging.info("Device '%s' selected.", device_id.upper())
    return device


def input_index(message):
    """
    Nhập chỉ số điện hợp lệ.

    Args:
        message (str): Nội dung hiển thị khi nhập.

    Returns:
        float: Chỉ số điện hợp lệ.
    """
    while True:
        try:
            value = float(input(message))

            if value < 0:
                print(ERRORS["ERR-E03"])
                logging.warning(
                    "ERR-E03 - Negative value: %.2f",
                    value
                )
                continue

            return value

        except ValueError:
            print(ERRORS["ERR-E03"])
            logging.warning(
                "ERR-E03 - Invalid numeric format."
            )


def update_indices(devices_list):
    """
    Cập nhật chỉ số điện tiêu thụ của thiết bị.

    Args:
        devices_list (list): Danh sách thiết bị.

    Returns:
        None
    """
    logging.info("Start updating electricity indices.")

    device = input_device_id(devices_list)

    if device.get("status") == "OVERLOAD":
        print(ERRORS["ERR-E04"])
        logging.warning(
            "ERR-E04 - Device '%s' is already OVERLOAD.",
            device["id"]
        )
        return

    while True:
        old_index = device.get("new_index")
        print(f"Chỉ số cũ: {old_index}")
        new_index = input_index("Nhập chỉ số mới: ")

        if new_index < old_index:
            print(ERRORS["ERR-E02"])
            logging.warning(
                "ERR-E02 - New index %.2f is smaller than old index %.2f.",
                new_index,
                old_index
            )
            continue

        break

    device["old_index"] = old_index
    device["new_index"] = new_index
    device["consumption"] = new_index - old_index

    logging.info(
        "Device '%s' updated successfully | old_index=%.2f | new_index=%.2f | consumption=%.2f",
        device["id"],
        old_index,
        new_index,
        device["consumption"]
    )

    print("Cập nhật chỉ số điện thành công!")


    # TEST DATA
devices = [
    {
        "id": "TB001",
        "name": "Máy CNC",
        "old_index": 120,
        "new_index": 150,
        "consumption": 30,
        "status": "NORMAL"
    },
    {
        "id": "TB002",
        "name": "Máy Ép",
        "old_index": 500,
        "new_index": 560,
        "consumption": 60,
        "status": "OVERLOAD"
    }
]

update_indices(devices)