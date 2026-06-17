import logging
logging.basicConfig(
    filename='device.log',
    level=logging.DEBUG, # Nhìn thấy toàn bộ luồng điều tra từ mức DEBUG trở lên
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)
logger = logging.getLogger(__name__)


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

def show_devices(devices_list):
    logger.debug("Đang hiển thị danh sách thiết bị")
    if(len(devices_list) == 0):
        print("Danh sách hiện tại không có thiết bị nào")
        return

    max_id_length = len("MÃ THIẾT BỊ")
    max_location_length = len("VỊ TRÍ PHÂN XƯỞNG")
    max_old_idx_length = len("CHỈ SỐ CŨ")
    max_new_idx_length = len("CHỈ SỐ MỚI")
    max_status_length = len("TRẠNG THÁI")

    for device in devices_list:
        if(len(device['id']) > max_id_length):
            max_id_length = len(device['id'])
        if(len(device['location']) > max_location_length):
            max_location_length = device['location']
        if(len(f"{device['old_index']}") > max_old_idx_length):
            max_old_idx_length = len(f"{device['old_index']}")
        if(len(f"{device['new_index']}") > max_new_idx_length):
            max_new_idx_length = len(f"{device['new_index']}")
        if(len(device['status']) > max_status_length):
            max_status_length = len(device['status'])

    header = f"{'MÃ THIẾT BỊ':<{max_id_length}} | {'VỊ TRÍ PHÂN XƯỞNG':<{max_location_length}} | {'CHỈ SỐ CŨ':<{max_old_idx_length}} | {'CHỈ SỐ MỚI':<{max_new_idx_length}} | {'TRẠNG THÁI':<{max_status_length}}"

    print(header)
    print("="*len(header))
    for device in devices_list:
        print(f"{device['id']:<{max_id_length}} | {device['location']:<{max_location_length}} | {device['old_index']:<{max_old_idx_length}} | {device['new_index']:<{max_new_idx_length}} | {device['status']:<{max_status_length}}")

    logger.info("[Thành công]: Đã hiển thị thành công danh sách thiết bị")

show_devices(devices)
