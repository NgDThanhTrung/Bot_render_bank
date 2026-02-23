# bot.py
import random
from aiogram import Router, F
from aiogram.filters import Command, CommandStart
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton

# ────────────────────────────────────────────────
# Thông tin donate (lấy từ trang HTML của bạn)
# ────────────────────────────────────────────────
DONATE_INFO = {
    "MBV": {
        "bank": "OceanBank (MBV)",
        "stk": "538888888888",
        "qr_url": "https://raw.githubusercontent.com/NgDanhThanhTrung/Bank/main/QR_MBV.jpg"
    },
    "MB": {
        "bank": "MB Bank",
        "stk": "56002005032008",
        "qr_url": "https://raw.githubusercontent.com/NgDanhThanhTrung/Bank/main/QR_MB.jpg"
    },
    "MOMO": {
        "bank": "Ví MoMo",
        "stk": "0981506719",
        "qr_url": "https://raw.githubusercontent.com/NgDanhThanhTrung/Bank/main/QR_MOMO.jpg"
    },
    "SPP": {
        "bank": "ShopeePay",
        "stk": "0981506719",
        "qr_url": "https://raw.githubusercontent.com/NgDanhThanhTrung/Bank/main/QR_SPP.jpg"
    },
}

WELCOME_MESSAGES = [
    "Xin chào,\nCảm ơn bạn đã ghé thăm bot hỗ trợ của Nguyễn Danh Thành Trung.\nChúng tôi rất trân trọng mọi sự ủng hộ để duy trì và phát triển dự án.",
    "Chào bạn,\nRất vui được gặp bạn tại đây. Nếu bạn muốn đóng góp cho dự án, hãy sử dụng lệnh /donate để xem thông tin chi tiết.",
    "Xin chào bạn,\nCảm ơn bạn đã quan tâm đến dự án. Mọi sự hỗ trợ đều là nguồn động lực lớn. Hãy dùng /donate để biết thêm thông tin."
]

MENU_TEXT = (
    "📌 **Menu chính**\n\n"
    "• /start — Hiển thị lời chào và menu\n"
    "• /donate — Xem thông tin hỗ trợ tài chính\n"
    "• /genqr — Tạo mã QR chuyển khoản nhanh\n\n"
    "Trân trọng,\nNguyễn Danh Thành Trung"
)

router = Router()

@router.message(CommandStart())
async def cmd_start(message: Message):
    welcome = random.choice(WELCOME_MESSAGES)
    await message.answer(
        f"{welcome}\n\n{MENU_TEXT}",
        parse_mode="MarkdownV2",
        disable_web_page_preview=True
    )

@router.message(Command("menu"))
async def cmd_menu(message: Message):
    await message.answer(MENU_TEXT, parse_mode="MarkdownV2")

@router.message(Command("donate"))
async def cmd_donate(message: Message):
    keyboard = InlineKeyboardMarkup(inline_keyboard=[])

    for key, info in DONATE_INFO.items():
        keyboard.inline_keyboard.append([
            InlineKeyboardButton(
                text=f"Copy STK — {info['bank']}",
                callback_data=f"copy_{key}"
            ),
            InlineKeyboardButton(
                text=f"QR — {info['bank'].split()[0]}",
                callback_data=f"qr_{key}"
            )
        ])

    text = (
        "🌟 **Hỗ trợ dự án**\n\n"
        "Mọi đóng góp của bạn đều giúp duy trì và phát triển dự án lâu dài.\n"
        "Chúng tôi xin chân thành cảm ơn sự ủng hộ của bạn.\n\n"
        "Vui lòng chọn phương thức thanh toán:\n"
        "• Copy STK để chuyển khoản qua ứng dụng ngân hàng\n"
        "• QR để quét mã thanh toán ngay trong chat\n\n"
        "Trân trọng,\nNguyễn Danh Thành Trung"
    )

    await message.answer(
        text,
        reply_markup=keyboard,
        parse_mode="MarkdownV2",
        disable_web_page_preview=True
    )

@router.callback_query(F.data.startswith("copy_"))
async def process_copy(callback):
    key = callback.data.split("_")[-1]
    info = DONATE_INFO.get(key)
    if not info:
        await callback.answer("Không tìm thấy thông tin", show_alert=True)
        return

    await callback.message.answer(
        f"**{info['bank']}**\n"
        f"``` {info['stk']} ```\n\n"
        f"Đã sao chép số tài khoản.\n"
        f"Vui lòng dán vào ứng dụng ngân hàng để thực hiện chuyển khoản.\n\n"
        f"Cảm ơn sự hỗ trợ của bạn.",
        parse_mode="MarkdownV2"
    )
    await callback.answer("Đã sao chép STK")

@router.callback_query(F.data.startswith("qr_"))
async def process_qr(callback):
    key = callback.data.split("_")[-1]
    info = DONATE_INFO.get(key)
    if not info:
        await callback.answer("Không tìm thấy mã QR", show_alert=True)
        return

    try:
        await callback.message.answer_photo(
            photo=info["qr_url"],
            caption=(
                f"**Mã QR — {info['bank']}**\n\n"
                f"Số tài khoản: ```{info['stk']}```\n\n"
                "Vui lòng quét mã để thực hiện chuyển khoản.\n"
                "Chúng tôi rất trân trọng sự hỗ trợ của bạn.\n\n"
                "Trân trọng,\nNguyễn Danh Thành Trung"
            ),
            parse_mode="MarkdownV2"
        )
        await callback.answer("Đã gửi mã QR")
    except Exception:
        await callback.answer("Không thể gửi mã QR lúc này. Vui lòng thử lại sau.", show_alert=True)

@router.message(Command("genqr"))
async def cmd_genqr(message: Message):
    args = message.text.split(maxsplit=1)
    if len(args) < 2:
        await message.answer(
            "Cách sử dụng:\n"
            "/genqr [nội dung chuyển khoản]\n\n"
            "Ví dụ:\n"
            "/genqr 0981506719 Nguyễn Danh Thành Trung 200000\n"
            "/genqr 56002005032008 Ủng hộ dự án",
            parse_mode="MarkdownV2"
        )
        return

    content = args[1].strip()
    qr_url = f"https://api.qrserver.com/v1/create-qr-code/?size=320x320&data={content.replace(' ', '%20').replace('#', '%23')}"

    await message.answer_photo(
        photo=qr_url,
        caption=(
            f"**Mã QR chuyển khoản nhanh**\n\n"
            f"Nội dung: ```{content}```\n\n"
            "Vui lòng quét mã để thực hiện chuyển khoản.\n"
            "Chúng tôi xin chân thành cảm ơn sự hỗ trợ của bạn.\n\n"
            "Trân trọng"
        ),
        parse_mode="MarkdownV2"
    )
