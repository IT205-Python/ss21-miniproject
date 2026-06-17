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

def calculate_energy_financials(devices_list):
    logger.debug(
        "Đang tính toán chi phí năng lượng cho %d thiết bị",
        len(devices_list)
    )

    if not devices_list:
        logger.warning(
            "[Cảnh báo]: Danh sách thiết bị rỗng."
        )
        return 0.0, 0.0, 0.0

    total_kwh = 0.0

    for device in devices_list:
        consumption = (
            device["new_index"]
            - device["old_index"]
        )
        total_kwh += consumption

    PRICE_PER_KWH = 3000
    total_cost = total_kwh * PRICE_PER_KWH

    discount_percent = 0.0

    if total_kwh >= 50000:
        discount_percent = 3.0
    discount_amount = (
        total_cost
        * discount_percent
        / 100
    )

    total_cost_after_discount = (
        total_cost
        - discount_amount
    )

    logger.info(
        "Tính toán thành công | "
        "total_kwh=%.2f | "
        "discount=%.1f%% | "
        "total_cost=%.2f",
        total_kwh,
        discount_percent,
        total_cost_after_discount
    )

    return (
        total_kwh,
        discount_percent,
        total_cost_after_discount
    )