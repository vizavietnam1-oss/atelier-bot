
# Бот v2 - красивый, современный. Портфолио + Магазин с выбором размера.
# Фото: photo1..photo6, banner - в папке с ботом. Поддерживаются .jpg .webp .png
import os
import asyncio
from aiogram import Bot, Dispatcher, F, types
from aiogram.filters import Command
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, FSInputFile
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

BOT_TOKEN = os.getenv("BOT_TOKEN", "9034274535:AAHsOqGi0RtJLsykjep_XRF9lMCrS6l5bxk")
ADMIN_ID = 8764225850

PRODUCTS = [
    {"id": "p1", "cat": "dresses", "title": "Платье шелковое шампань (пример)", "price": 11500, "old_price": 3200, "badge": "💎 PREMIUM", "rating": "4.9", "reviews": 127, "stock": "В наличии", "desc": "Пример товара. Шелк, шампань, драпировка.", "photo": "photo1", "sizes": ["XS","S","M","L","XL"], "colors": "Бежевый, Черный, Красный"},
    {"id": "p2", "cat": "dresses", "title": "Костюм айвори шерсть (пример)", "price": 14900, "old_price": 0, "badge": "💎 PREMIUM", "rating": "4.8", "reviews": 89, "stock": "В наличии", "desc": "Пример товара. Шерсть, айвори, пиджак + брюки.", "photo": "photo2", "sizes": ["XS","S","M","L","XL"], "colors": "Бежевый, Черный"},
    {"id": "p3", "cat": "tops", "title": "Топ кашемир крем (пример)", "price": 6800, "old_price": 1290, "badge": "💎 PREMIUM", "rating": "5.0", "reviews": 214, "stock": "В наличии", "desc": "Пример товара. Кашемир 100%, кремовый.", "photo": "photo3", "sizes": ["XS","S","M","L","XL"], "colors": "Белый, Черный"},
    {"id": "p4", "cat": "bottom", "title": "Брюки индиго премиум (пример)", "price": 7200, "old_price": 0, "badge": "💎 PREMIUM", "rating": "4.9", "reviews": 156, "stock": "Осталось 3 шт", "desc": "Пример товара. Деним премиум, темно-синий, прямой крой.", "photo": "photo4", "sizes": ["25","26","27","28","29","30","31","32"], "colors": "Голубой, Синий, Черный"},
    {"id": "p5", "cat": "accessories", "title": "Сумка кожаная бежевая (пример)", "price": 8900, "old_price": 2400, "badge": "💎 PREMIUM", "rating": "4.7", "reviews": 64, "stock": "В наличии", "desc": "Пример товара. Кожа, бежевая, золотая фурнитура.", "photo": "photo5", "sizes": ["One Size"], "colors": "Черный, Бежевый, Коричневый"},
    {"id": "p6", "cat": "accessories", "title": "Сертификат ATELIER (пример)", "price": 5000, "old_price": 0, "badge": "💎 PREMIUM", "rating": "5.0", "reviews": 98, "stock": "В наличии", "desc": "Пример товара. Подарочный сертификат, крем + золото.", "photo": "photo6", "sizes": ["One Size"], "colors": "-"},
    {"id": "p7", "cat": "bottom", "title": "Юбка шелковая плиссе (пример)", "price": 6500, "old_price": 2600, "badge": "💎 PREMIUM", "rating": "4.8", "reviews": 73, "stock": "В наличии", "desc": "Пример товара. Шелк, бежевая, плиссе, миди.", "photo": "photo7", "sizes": ["XS","S","M","L","XL"], "colors": "Бежевый, Черный"},
    {"id": "p8", "cat": "outer", "title": "Пиджак шерсть бежевый (пример)", "price": 9800, "old_price": 0, "badge": "💎 PREMIUM", "rating": "4.9", "reviews": 112, "stock": "В наличии", "desc": "Пример товара. Шерсть, бежевый, приталенный.", "photo": "photo8", "sizes": ["XS","S","M","L","XL"], "colors": "Черный, Бежевый"},
    {"id": "p9", "cat": "outer", "title": "Пальто кашемир кэмел (пример)", "price": 12900, "old_price": 7900, "badge": "💎 PREMIUM", "rating": "4.9", "reviews": 94, "stock": "В наличии", "desc": "Пример товара. Кашемир 100%, кэмел, Италия.", "photo": "photo9", "sizes": ["XS","S","M","L","XL"], "colors": "Бежевый, Серый, Черный"},
    {"id": "p10", "cat": "tops", "title": "Рубашка белая (пример)", "price": 1900, "old_price": 0, "badge": "✨ НОВИНКА", "rating": "4.8", "reviews": 88, "stock": "В наличии", "desc": "Пример товара. Хлопок, свободный крой, с карманом.", "photo": "photo10", "sizes": ["XS","S","M","L","XL"], "colors": "Белый"},
    {"id": "p11", "cat": "shoes", "title": "Кеды белые (пример)", "price": 3400, "old_price": 3900, "badge": "🔥 ХИТ", "rating": "5.0", "reviews": 201, "stock": "В наличии", "desc": "Пример товара. Легкие, дышащие, на толстой подошве.", "photo": "photo11", "sizes": ["36","37","38","39","40","41"], "colors": "Белый"},
    {"id": "p12", "cat": "accessories", "title": "Шарф + шапка (пример)", "price": 1600, "old_price": 0, "badge": "🎁 ПОДАРОК", "rating": "4.9", "reviews": 67, "stock": "В наличии", "desc": "Пример товара. Вязаный комплект, теплый, мягкий. Бежевый.", "photo": "photo12", "sizes": ["One Size"], "colors": "Бежевый"},
    {"id": "p13", "cat": "outer", "title": "Пальто кашемир кэмел (пример)", "price": 12900, "old_price": 6900, "badge": "💎 PREMIUM", "rating": "4.9", "reviews": 187, "stock": "В наличии", "desc": "Пример товара. Кашемир, кэмел, прямое. Тихая роскошь.", "photo": "photo13", "sizes": ["XS","S","M","L","XL"], "colors": "Черный"},
    {"id": "p14", "cat": "dresses", "title": "Платье шелковое с драпировкой (пример)", "price": 8900, "old_price": 0, "badge": "💎 PREMIUM", "rating": "5.0", "reviews": 234, "stock": "В наличии", "desc": "Пример товара. Шелк, шампань, драпировка. Вечернее, но без блесток.", "photo": "photo14", "sizes": ["XS","S","M","L"], "colors": "Серебро"},
    {"id": "p15", "cat": "outer", "title": "Жакет твидовый (пример)", "price": 7400, "old_price": 0, "badge": "💎 PREMIUM", "rating": "4.9", "reviews": 156, "stock": "В наличии", "desc": "Пример товара. Твид, белый с черной отделкой, золотые пуговицы.", "photo": "photo15", "sizes": ["XS","S","M","L","XL"], "colors": "Голубой"},
    {"id": "p16", "cat": "bottom", "title": "Юбка атласная миди (пример)", "price": 3900, "old_price": 3600, "badge": "✨ ЭЛЕГАНТ", "rating": "4.8", "reviews": 98, "stock": "В наличии", "desc": "Пример товара. Атлас, черная, миди. С кашемиром и шелком.", "photo": "photo16", "sizes": ["XS","S","M","L","XL"], "colors": "Хаки"},
    {"id": "p17", "cat": "tops", "title": "Свитер кашемир крем (пример)", "price": 6200, "old_price": 0, "badge": "💎 PREMIUM", "rating": "4.9", "reviews": 143, "stock": "В наличии", "desc": "Пример товара. Кашемир 100%, кремовый, мягкий.", "photo": "photo17", "sizes": ["XS","S","M","L","XL"], "colors": "Разноцветный"},
    {"id": "p18", "cat": "dresses", "title": "Брюки палаццо лен (пример)", "price": 4900, "old_price": 0, "badge": "✨ ЭЛЕГАНТ", "rating": "4.9", "reviews": 176, "stock": "В наличии", "desc": "Пример товара. Лен, бежевые, широкие, высокая посадка.", "photo": "photo18", "sizes": ["XS","S","M","L"], "colors": "Розовый цветочный"},
    {"id": "p19", "cat": "accessories", "title": "Сумка структурированная (пример)", "price": 6900, "old_price": 0, "badge": "💎 PREMIUM", "rating": "4.8", "reviews": 129, "stock": "В наличии", "desc": "Пример товара. Кожа, черная, жесткая форма. Дорогая база.", "photo": "photo19", "sizes": ["XS","S","M","L"], "colors": "Черный"},
    {"id": "p20", "cat": "tops", "title": "Платье вечернее асимметрия (пример)", "price": 9500, "old_price": 3400, "badge": "💎 PREMIUM", "rating": "4.9", "reviews": 201, "stock": "В наличии", "desc": "Пример товара. Черное, асимметрия, драпировка. Интересный крой.", "photo": "photo20", "sizes": ["XS","S","M","L","XL"], "colors": "Розовый"},
    {"id": "p21", "cat": "outer", "title": "Тренч бежевый (пример)", "price": 8900, "old_price": 0, "badge": "💎 PREMIUM", "rating": "4.9", "reviews": 112, "stock": "В наличии", "desc": "Пример товара. Тренч, бежевый, пояс, классика.", "photo": "photo21", "sizes": ["XS","S","M","L","XL"], "colors": "Бежевый"},
    {"id": "p22", "cat": "outer", "title": "Пиджак шерсть черный (пример)", "price": 9800, "old_price": 0, "badge": "💎 PREMIUM", "rating": "5.0", "reviews": 89, "stock": "В наличии", "desc": "Пример товара. Шерсть, приталенный, на подкладке.", "photo": "photo22", "sizes": ["XS","S","M","L","XL"], "colors": "Черный"},
    {"id": "p23", "cat": "dresses", "title": "Платье вязаное миди (пример)", "price": 7600, "old_price": 0, "badge": "💎 PREMIUM", "rating": "4.9", "reviews": 134, "stock": "В наличии", "desc": "Пример товара. Вязаное, кремовое, косы.", "photo": "photo23", "sizes": ["XS","S","M","L"], "colors": "Кремовый"},
    {"id": "p24", "cat": "tops", "title": "Блуза шелковая белая (пример)", "price": 5400, "old_price": 0, "badge": "✨ ЭЛЕГАНТ", "rating": "4.9", "reviews": 98, "stock": "В наличии", "desc": "Пример товара. Шелк, белая, с бантом.", "photo": "photo24", "sizes": ["XS","S","M","L","XL"], "colors": "Белый"},
    {"id": "p25", "cat": "shoes", "title": "Лоферы кожаные (пример)", "price": 7200, "old_price": 0, "badge": "💎 PREMIUM", "rating": "4.9", "reviews": 76, "stock": "В наличии", "desc": "Пример товара. Кожа, черные, на низком ходу.", "photo": "photo25", "sizes": ["36","37","38","39","40","41"], "colors": "Черный"},
    {"id": "p26", "cat": "accessories", "title": "Платок шелковый (пример)", "price": 2900, "old_price": 0, "badge": "✨ ЭЛЕГАНТ", "rating": "4.9", "reviews": 67, "stock": "В наличии", "desc": "Пример товара. Шелк, бежево-золотой принт.", "photo": "photo26", "sizes": ["One Size"], "colors": "Бежево-золотой"},
    {"id": "p27", "cat": "accessories", "title": "Шарф кашемир (пример)", "price": 4200, "old_price": 0, "badge": "💎 PREMIUM", "rating": "5.0", "reviews": 145, "stock": "В наличии", "desc": "Пример товара. Кашемир, бежевый, теплый.", "photo": "photo27", "sizes": ["One Size"], "colors": "Бежевый"},
    {"id": "p28", "cat": "accessories", "title": "Клатч стеганый (пример)", "price": 5800, "old_price": 0, "badge": "💎 PREMIUM", "rating": "4.9", "reviews": 92, "stock": "В наличии", "desc": "Пример товара. Стеганая кожа, золотая застежка, вечерний.", "photo": "photo28", "sizes": ["One Size"], "colors": "Черный"}
]

CATEGORIES = {
    "dresses": "👗 Платья и костюмы",
    "tops": "👚 Топы и рубашки",
    "bottom": "👖 Джинсы и юбки",
    "outer": "🧥 Верхняя одежда",
    "shoes": "👟 Обувь",
    "accessories": "👜 Сумки и аксессуары",
    "all": "🛍️ Все товары",
}

PORTFOLIO = {
    "photo": {"title": "📸 Фото", "text": "Съемки для бутиков, предметка, лукбуки, фото для карточек WB и Ozon. Пример: 10 фото за 3 дня."},
    "video": {"title": "🎬 Видео", "text": "Ролики до 15 сек для Reels и карточек товара. Оживающие фото, реклама, поздравления."},
    "design": {"title": "🎨 Дизайн", "text": "Оформление профилей, хайлайтс, баннеры, карточки товара, презентации. Дорого и чисто."},
    "bots": {"title": "🤖 Боты", "text": "Боты для магазина: каталог, корзина, заказ, оплата. Этот бот - пример такого бота."},
}

SERVICES = [
    {"title": "Фотосъемка для бутика", "price": "от 5000 руб", "desc": "До 25 фото, обработка, готовность 3 дня."},
    {"title": "Видео для карточки товара", "price": "от 600 руб", "desc": "До 10 сек, музыка, текст."},
    {"title": "Оформление Instagram", "price": "от 3000 руб", "desc": "Шапка, хайлайтс, 9 постов."},
    {"title": "Бот для магазина", "price": "от 7000 руб", "desc": "Каталог, корзина, заказ, оплата. Как этот бот."},
]

SIZE_CHART = """📏 РАЗМЕРНАЯ СЕТКА ATELIER

ОДЕЖДА:
XS - 40-42, грудь 80-84, талия 60-64, бедра 88-92
S - 42-44, грудь 84-88, талия 64-68, бедра 92-96
M - 44-46, грудь 88-92, талия 68-72, бедра 96-100
L - 46-48, грудь 92-96, талия 72-76, бедра 100-104
XL - 48-50, грудь 96-100, талия 76-80, бедра 104-108

ДЖИНСЫ / БРЮКИ:
25 - 40, 26 - 42, 27 - 44, 28 - 46
29 - 48, 30 - 50, 31 - 52, 32 - 54

ОБУВЬ:
36 - 23 см, 37 - 23.5 см, 38 - 24 см
39 - 24.5 см, 40 - 25 см, 41 - 25.5 см

Если между размерами - бери меньший, ткань тянется.
Не уверена? Напиши стилисту - подберем размер по меркам."""

DELIVERY_TEXT = """🚚 ДОСТАВКА И ОПЛАТА

Выбери удобную доставку:

🚀 Яндекс Доставка - 290 руб, 1-2 дня, до двери
📦 СДЭК - 350 руб, 2-4 дня, до пункта или до двери
🏪 5Post (Пятёрочка) - 250 руб, 3-5 дней, забрать в магазине
📮 Почта России - 300 руб, 4-7 дней
🏙 Курьер по городу - 500 руб, в день заказа
🏠 Самовывоз - бесплатно

🎁 Бесплатная доставка от 10 000 руб - любая служба!

💳 Оплата: при получении, онлайн по карте, переводом.
↩️ Обмен / возврат: 14 дней, если не подошел размер.

Стоимость доставки считается при оформлении - кнопка "Выбрать доставку"."""

TRACK_TEXT = """📦 КАК ОТСЛЕДИТЬ ЗАКАЗ

1. После отправки пришлем тебе трек-номер в этот чат.
2. Введи трек-номер на сайте службы:
- СДЭК - cdek.ru
- Яндекс Доставка - в приложении Яндекс Go
- 5Post - 5post.ru
- Почта России - pochta.ru

Не пришел трек в течение 24 часов? Напиши нам - проверим."""

ABOUT_TEXT = """✨ ATELIER - бутик тихой роскоши

Ткани: кашемир, шелк, шерсть, лен.
Крой: чистый, спокойный, дорогой.
28 изделий. Коллекция PREMIUM.

Что у нас удобно:
- Размеры в наличии - видно сразу у товара
- Размерная сетка - в 1 клик
- Доставка на выбор - Яндекс, СДЭК, 5Post, Почта
- Стилист поможет с размером и образом
- Обмен 14 дней без вопросов"""

# размеры в наличии - для демо: у некоторых товаров 1 размер закончился, чтобы показать как это выглядит
OUT_OF_STOCK = {
    "p1": ["L"],
    "p4": ["30"],
    "p9": ["XS"],
    "p11": ["39"],
    "p13": ["M"],
    "p21": ["XL"],
    "p25": ["38"],
}

def sizes_stock_line(p):
    out = OUT_OF_STOCK.get(p["id"], [])
    parts = []
    for s in p["sizes"]:
        if s == "One Size":
            return "Размеры в наличии: One Size ✅"
        if s in out:
            parts.append(f"{s} ❌")
        else:
            parts.append(f"{s} ✅")
    return "Размеры в наличии: " + "  ".join(parts)


class Order(StatesGroup):
    waiting_name = State()
    waiting_phone = State()
    waiting_delivery = State()
    waiting_address = State()
    waiting_quick_delivery = State()
    waiting_quick_address = State()

carts = {}
favorites = {}
selected_size = {}

def get_cart(uid):
    return carts.setdefault(uid, [])
def get_fav(uid):
    return favorites.setdefault(uid, [])
def find_photo(base):
    if not base:
        return None
    if os.path.exists(base):
        return base
    for ext in [".jpg", ".jpeg", ".png", ".webp"]:
        cand = base + ext if not base.endswith(ext) else base
        if os.path.exists(cand):
            return cand
    # also try base without ext + ext
    b = base.rsplit(".",1)[0] if "." in base else base
    for ext in [".jpg", ".jpeg", ".png", ".webp"]:
        cand = b + ext
        if os.path.exists(cand):
            return cand
    return None

def main_kb():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🛍 Коллекция - 28 товаров", callback_data="shop")],
        [InlineKeyboardButton(text="✨ Новинки", callback_data="cat:new"), InlineKeyboardButton(text="🎁 Акции", callback_data="promo")],
        [InlineKeyboardButton(text="❤️ Избранное", callback_data="favorites"), InlineKeyboardButton(text="🛒 Корзина", callback_data="cart")],
        [InlineKeyboardButton(text="📏 Размерная сетка", callback_data="sizechart_main"), InlineKeyboardButton(text="🚚 Доставка и оплата", callback_data="delivery")],
        [InlineKeyboardButton(text="📦 Как отследить", callback_data="track"), InlineKeyboardButton(text="💬 Связаться / Стилист", callback_data="contact")],
        [InlineKeyboardButton(text="⭐ Отзывы", callback_data="reviews"), InlineKeyboardButton(text="✨ О магазине", callback_data="about")],
        [InlineKeyboardButton(text="✅ Заказать быстро", callback_data="shop")],
    ])

def back_kb():
    return InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="⬅️ Назад", callback_data="home")]])

def size_grid_kb(p, sel=None):
    rows = []
    sizes = p["sizes"]
    per = 4 if len(sizes) > 5 else 3
    out = OUT_OF_STOCK.get(p["id"], [])
    for i in range(0, len(sizes), per):
        row = []
        for s in sizes[i:i+per]:
            if s in out:
                label = f"{s} ❌"
                row.append(InlineKeyboardButton(text=label, callback_data=f"outofstock:{p['id']}:{s}"))
            else:
                label = f"✅ {s}" if sel == s else s
                row.append(InlineKeyboardButton(text=label, callback_data=f"size:{p['id']}:{s}"))
        rows.append(row)
    rows.append([InlineKeyboardButton(text="📏 Размерная сетка", callback_data=f"sizechart:{p['id']}"), InlineKeyboardButton(text="📦 Размеры в наличии", callback_data=f"sizes_stock:{p['id']}")])
    if sel:
        rows.append([InlineKeyboardButton(text=f"✅ Заказать - размер {sel}", callback_data=f"quick:{p['id']}")])
        rows.append([InlineKeyboardButton(text=f"🛒 В корзину - размер {sel}", callback_data=f"add:{p['id']}")])
    else:
        rows.append([InlineKeyboardButton(text="👆 Сначала выбери размер", callback_data="needsize")])
    rows.append([InlineKeyboardButton(text="🚚 Стоимость доставки", callback_data="delivery"), InlineKeyboardButton(text="💬 Задать вопрос", callback_data="contact")])
    rows.append([InlineKeyboardButton(text="❤️ В избранное", callback_data=f"fav:{p['id']}"), InlineKeyboardButton(text="⬅️ В магазин", callback_data="shop")])
    return InlineKeyboardMarkup(inline_keyboard=rows)

def product_text(p):
    old = f" ~{p['old_price']} руб~" if p.get("old_price") else ""
    return (
        f"{p['badge']} {p['title']}\n\n"
        f"⭐ {p['rating']} ({p['reviews']} отзывов) | {p['stock']}\n"
        f"💰 Цена: {p['price']} руб{old}\n"
        f"🎨 Цвета: {p['colors']}\n"
        f"{sizes_stock_line(p)}\n"
        f"🚚 Доставка: от 250 руб, от 1 дня. Бесплатно от 10 000 руб.\n"
        f"↩️ Обмен 14 дней, если не подошел размер.\n\n"
        f"{p['desc']}\n\n"
        f"👇 Выбери размер - ✅ есть в наличии, ❌ закончился:"
    )


async def safe_show(callback, text, reply_markup=None):
    # Главная причина ошибки была тут: /start присылает ФОТО с подписью, а edit_text работает только с текстовым сообщением.
    # Поэтому не редактируем старое сообщение, а удаляем его и присылаем новое текстовое. Работает всегда - и на фото, и на тексте.
    try:
        await callback.message.delete()
    except Exception:
        pass
    await callback.message.answer(text, reply_markup=reply_markup)

async def show_home(callback):
    # Главная - снова с баннером-фото, как в /start
    try:
        await callback.message.delete()
    except Exception:
        pass
    banner = find_photo("banner")
    text = "ATELIER - бутик тихой роскоши\n\nВыбери раздел:"
    if banner:
        try:
            await callback.message.answer_photo(FSInputFile(banner), caption=text, reply_markup=main_kb())
            return
        except Exception:
            pass
    await callback.message.answer(text, reply_markup=main_kb())

async def start_cmd(message: types.Message):
    text = (
        "ATELIER — бутик тихой роскоши ✨\n\n"
        "Ткани: кашемир, шелк, шерсть, лен.\n"
        "Крой: чистый, спокойный, дорогой.\n\n"
        "28 изделий. Коллекция PREMIUM.\n"
        "🚚 Доставка: Яндекс, СДЭК, 5Post, Почта - от 250 руб\n"
        "🎁 Бесплатно от 10 000 руб\n"
        "📏 Размеры в наличии - видно у каждого товара\n"
        "💬 Стилист поможет с размером и образом\n\n"
        "Выбери раздел ↓"
    )
    banner = find_photo("banner")
    if banner:
        try:
            await message.answer_photo(FSInputFile(banner), caption=text, reply_markup=main_kb())
            return
        except Exception:
            pass
    await message.answer(text, reply_markup=main_kb())

async def home_cb(callback: types.CallbackQuery):
    await show_home(callback)
    await callback.answer()

async def portfolio_cb(callback: types.CallbackQuery):
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📸 Фото", callback_data="port:photo"), InlineKeyboardButton(text="🎬 Видео", callback_data="port:video")],
        [InlineKeyboardButton(text="🎨 Дизайн", callback_data="port:design"), InlineKeyboardButton(text="🤖 Боты", callback_data="port:bots")],
        [InlineKeyboardButton(text="⬅️ Назад", callback_data="home")],
    ])
    await safe_show(callback, "📸 Портфолио. Выбери направление:", reply_markup=kb)
    await callback.answer()

async def portfolio_item_cb(callback: types.CallbackQuery):
    key = callback.data.replace("port:", "")
    item = PORTFOLIO.get(key)
    if not item:
        await callback.answer()
        return
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="💬 Хочу так же", callback_data="contact")],
        [InlineKeyboardButton(text="⬅️ Назад", callback_data="portfolio")],
    ])
    await safe_show(callback, f"{item['title']}\n\n{item['text']}\n\nНапиши, что нужно, пришлю примеры и сроки.", reply_markup=kb)
    await callback.answer()


async def stylist_cb(callback: types.CallbackQuery):
    text = ("ATELIER — персональный стилист (пример)\n\n"
            "Помогу собрать образ из коллекции:\n"
            "• под вашу фигуру и рост\n"
            "• на работу, вечер, отпуск\n"
            "• из 2-3 вещей — полный образ\n\n"
            "Напишите рост, размер и куда нужен образ — пришлю подборку в течение часа.")
    rows = [[InlineKeyboardButton(text="Написать стилисту", callback_data="contact")],
            [InlineKeyboardButton(text="К коллекции", callback_data="shop")],
            [InlineKeyboardButton(text="На главную", callback_data="home")]]
    await safe_show(callback, text, reply_markup=InlineKeyboardMarkup(inline_keyboard=rows))
    await callback.answer()

async def shop_cb(callback: types.CallbackQuery):
    rows = []
    for key, name in CATEGORIES.items():
        cnt = len([p for p in PRODUCTS if p.get("cat")==key]) if key!="all" else len(PRODUCTS)
        rows.append([InlineKeyboardButton(text=f"{name} - {cnt} шт", callback_data=f"cat:{key}")])
    rows.append([InlineKeyboardButton(text="Избранное", callback_data="favorites"), InlineKeyboardButton(text="Корзина", callback_data="cart")])
    rows.append([InlineKeyboardButton(text="⬅️ Назад", callback_data="home")])
    await safe_show(callback, "Коллекция. Выбери категорию:\n\nВсего 28 товаров. Все - пример для демо магазина.", reply_markup=InlineKeyboardMarkup(inline_keyboard=rows))
    await callback.answer()

async def category_cb(callback: types.CallbackQuery):
    key = callback.data.replace("cat:", "")
    if key == "new":
        items = [p for p in PRODUCTS if "НОВИНКА" in p.get("badge","")]
        title = "✨ Новинки:"
        rows = []
        for p in items:
            rows.append([InlineKeyboardButton(text=f"{p['badge']} {p['title']} - {p['price']} руб ⭐ {p['rating']}", callback_data=f"product:{p['id']}")])
        rows.append([InlineKeyboardButton(text="⬅️ Категории", callback_data="shop")])
        rows.append([InlineKeyboardButton(text="Корзина", callback_data="cart")])
        await safe_show(callback, title, reply_markup=InlineKeyboardMarkup(inline_keyboard=rows))
        await callback.answer()
        return
    if key == "all":
        items = PRODUCTS
        title = "🛍️ Все товары:"
    else:
        items = [p for p in PRODUCTS if p.get("cat")==key]
        title = f"{CATEGORIES.get(key, 'Товары')}:"
    rows = []
    for p in items:
        rows.append([InlineKeyboardButton(text=f"{p['badge']} {p['title']} - {p['price']} руб ⭐ {p['rating']}", callback_data=f"product:{p['id']}")])
    rows.append([InlineKeyboardButton(text="⬅️ Категории", callback_data="shop")])
    rows.append([InlineKeyboardButton(text="Корзина", callback_data="cart")])
    await safe_show(callback, title, reply_markup=InlineKeyboardMarkup(inline_keyboard=rows))
    await callback.answer()

async def product_cb(callback: types.CallbackQuery):
    pid = callback.data.replace("product:", "")
    p = next((x for x in PRODUCTS if x["id"] == pid), None)
    if not p:
        await callback.answer()
        return
    sel = selected_size.get((callback.from_user.id, pid))
    text = product_text(p)
    kb = size_grid_kb(p, sel)
    photo = find_photo(p["photo"])
    if photo:
        try:
            await callback.message.delete()
        except Exception:
            pass
        await callback.message.answer_photo(FSInputFile(photo), caption=text, reply_markup=kb)
        await callback.answer()
    else:
        await safe_show(callback, text, reply_markup=kb)
        await callback.answer()

async def size_cb(callback: types.CallbackQuery):
    _, pid, size = callback.data.split(":", 2)
    p = next((x for x in PRODUCTS if x["id"] == pid), None)
    if not p:
        await callback.answer()
        return
    selected_size[(callback.from_user.id, pid)] = size
    # обновляем клавиатуру, показываем выбор
    try:
        await callback.message.edit_reply_markup(reply_markup=size_grid_kb(p, size))
    except Exception:
        pass
    await callback.answer(f"Выбран размер: {size}")

async def needsize_cb(callback: types.CallbackQuery):
    await callback.answer("Сначала выбери размер в сетке выше 👆", show_alert=True)

async def sizechart_cb(callback: types.CallbackQuery):
    pid = callback.data.replace("sizechart:", "")
    p = next((x for x in PRODUCTS if x["id"] == pid), None)
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="⬅️ К товару", callback_data=f"product:{pid}")],
        [InlineKeyboardButton(text="⬅️ В магазин", callback_data="shop")],
    ])
    await safe_show(callback, SIZE_CHART, reply_markup=kb)
    await callback.answer()

async def fav_cb(callback: types.CallbackQuery):
    pid = callback.data.replace("fav:", "")
    fav = get_fav(callback.from_user.id)
    if pid not in fav:
        fav.append(pid)
        await callback.answer("❤️ Добавлено в избранное")
    else:
        await callback.answer("Уже в избранном")

async def favorites_cb(callback: types.CallbackQuery):
    fav = get_fav(callback.from_user.id)
    if not fav:
        await safe_show(callback, "Избранное пусто.\n\nНажми ❤️ на товаре, чтобы добавить.", reply_markup=back_kb())
        await callback.answer()
        return
    rows = []
    for pid in fav:
        p = next((x for x in PRODUCTS if x["id"] == pid), None)
        if p:
            rows.append([InlineKeyboardButton(text=f"{p['title']} - {p['price']} руб", callback_data=f"product:{pid}")])
    rows.append([InlineKeyboardButton(text="⬅️ Назад", callback_data="home")])
    await safe_show(callback, "❤️ Твое избранное:", reply_markup=InlineKeyboardMarkup(inline_keyboard=rows))
    await callback.answer()

async def add_cb(callback: types.CallbackQuery):
    pid = callback.data.replace("add:", "")
    p = next((x for x in PRODUCTS if x["id"] == pid), None)
    if not p:
        await callback.answer()
        return
    sel = selected_size.get((callback.from_user.id, pid))
    if not sel:
        await callback.answer("Сначала выбери размер 👆", show_alert=True)
        return
    item = dict(p)
    item["size"] = sel
    get_cart(callback.from_user.id).append(item)
    await callback.answer(f"Добавлено: {p['title']} - размер {sel}")
    await callback.message.answer(f"✅ {p['title']} - размер {sel} добавлено в корзину.\n\nЦена: {p['price']} руб", reply_markup=InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Корзина", callback_data="cart")],
        [InlineKeyboardButton(text="🛍️ Продолжить покупки", callback_data="shop")],
    ]))

async def cart_cb(callback: types.CallbackQuery):
    cart = get_cart(callback.from_user.id)
    if not cart:
        await safe_show(callback, "Корзина пуста.\n\nВыбери товар в магазине.", reply_markup=InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="Коллекция", callback_data="shop")],
            [InlineKeyboardButton(text="⬅️ Назад", callback_data="home")],
        ]))
        await callback.answer()
        return
    lines = ["Корзина:\n"]
    total = 0
    for i, p in enumerate(cart, 1):
        size = p.get("size", "-")
        lines.append(f"{i}. {p['title']} - размер {size} - {p['price']} руб")
        total += p["price"]
    lines.append(f"\n💰 Итого: {total} руб")
    lines.append("Доставка: 2-4 дня, оплата при получении")
    lines.append("🎁 Промокод PRIVET10 - скидка 10% на первый заказ")
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="✅ Оформить заказ", callback_data="checkout")],
        [InlineKeyboardButton(text="🗑️ Очистить корзину", callback_data="clear_cart")],
        [InlineKeyboardButton(text="Коллекция", callback_data="shop")],
        [InlineKeyboardButton(text="⬅️ Назад", callback_data="home")],
    ])
    await safe_show(callback, "\n".join(lines), reply_markup=kb)
    await callback.answer()

async def clear_cart_cb(callback: types.CallbackQuery):
    carts[callback.from_user.id] = []
    await safe_show(callback, "Корзина очищена.", reply_markup=back_kb())
    await callback.answer()

async def checkout_cb(callback: types.CallbackQuery, state: FSMContext):
    cart = get_cart(callback.from_user.id)
    if not cart:
        await callback.answer("Корзина пуста")
        return
    await state.set_state(Order.waiting_name)
    await safe_show(callback, "✅ Оформление заказа.\n\nКак тебя зовут? Напиши имя.", reply_markup=back_kb())
    await callback.answer()

async def quick_cb(callback: types.CallbackQuery, state: FSMContext):
    pid = callback.data.replace("quick:", "")
    p = next((x for x in PRODUCTS if x["id"] == pid), None)
    if not p:
        await callback.answer()
        return
    sel = selected_size.get((callback.from_user.id, pid))
    if not sel:
        await callback.answer("Сначала выбери размер 👆", show_alert=True)
        return
    await state.update_data(quick_product=p, quick_size=sel)
    await state.set_state(Order.waiting_name)
    await callback.message.answer(f"✅ Быстрый заказ: {p['title']} - размер {sel} - {p['price']} руб\n\nКак тебя зовут? Напиши имя.")
    await callback.answer()

async def name_received(message: types.Message, state: FSMContext):
    await state.update_data(name=message.text)
    await state.set_state(Order.waiting_phone)
    await message.answer("📞 Напиши телефон для связи:")

async def phone_received(message: types.Message, state: FSMContext):
    await state.update_data(phone=message.text)
    await state.set_state(Order.waiting_delivery)
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🚀 Яндекс - 290 руб", callback_data="order_delivery:yandex")],
        [InlineKeyboardButton(text="📦 СДЭК - 350 руб", callback_data="order_delivery:sdek")],
        [InlineKeyboardButton(text="🏪 5Post - 250 руб", callback_data="order_delivery:5post")],
        [InlineKeyboardButton(text="📮 Почта - 300 руб", callback_data="order_delivery:pochta")],
        [InlineKeyboardButton(text="🏙 Курьер - 500 руб", callback_data="order_delivery:courier")],
        [InlineKeyboardButton(text="🏠 Самовывоз - 0 руб", callback_data="order_delivery:pickup")],
    ])
    await message.answer("🚚 Выбери способ доставки:", reply_markup=kb)

async def order_delivery_cb(callback: types.CallbackQuery, state: FSMContext):
    key = callback.data.replace("order_delivery:", "")
    prices = {"yandex": 290, "sdek": 350, "5post": 250, "pochta": 300, "courier": 500, "pickup": 0}
    names = {"yandex": "Яндекс Доставка", "sdek": "СДЭК", "5post": "5Post", "pochta": "Почта России", "courier": "Курьер по городу", "pickup": "Самовывоз"}
    await state.update_data(delivery=names.get(key, key), delivery_price=prices.get(key, 0))
    await state.set_state(Order.waiting_address)
    await safe_show(callback, f"Выбрана доставка: {names.get(key)} - {prices.get(key)} руб\n\n📍 Напиши адрес доставки или город:")
    await callback.answer()

async def address_received(message: types.Message, state: FSMContext):
    data = await state.get_data()
    cart = get_cart(message.from_user.id)
    quick = data.get("quick_product")
    delivery_price = data.get("delivery_price", 0)
    delivery_name = data.get("delivery", "не выбрана")
    if quick:
        items = f"{quick['title']} (размер {data.get('quick_size','-')})"
        total = quick["price"]
        carts[message.from_user.id] = []
    else:
        if not cart:
            await message.answer("Корзина пуста")
            await state.clear()
            return
        total = sum(p["price"] for p in cart)
        items = ", ".join([f"{p['title']} (размер {p.get('size','-')})" for p in cart])
    if total >= 10000:
        delivery_price = 0
        delivery_name += " (бесплатно от 10 000 руб)"
    grand = total + delivery_price
    order_text = f"Новый заказ!\n\nТовары: {items}\nТовары: {total} руб\nДоставка: {delivery_name} - {delivery_price} руб\nИТОГО: {grand} руб\nИмя: {data.get('name')}\nТелефон: {data.get('phone')}\nАдрес: {message.text}\nКлиент: @{message.from_user.username or message.from_user.id}"
    await message.answer(f"✅ Заказ принят!\n\n{items}\nТовары: {total} руб\nДоставка: {delivery_name} - {delivery_price} руб\nИТОГО: {grand} руб\n\nЯ свяжусь с тобой в течение часа для подтверждения и пришлю трек-номер.")
    if ADMIN_ID:
        try:
            await message.bot.send_message(ADMIN_ID, order_text)
        except Exception:
            pass
    carts[message.from_user.id] = []
    await state.clear()

async def services_cb(callback: types.CallbackQuery):
    lines = ["💼 Услуги и прайс:\n"]
    for s in SERVICES:
        lines.append(f"{s['title']} - {s['price']}\n{s['desc']}\n")
    await safe_show(callback, "\n".join(lines), reply_markup=InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="💬 Заказать услугу", callback_data="contact")],
        [InlineKeyboardButton(text="⬅️ Назад", callback_data="home")],
    ]))
    await callback.answer()

async def reviews_cb(callback: types.CallbackQuery):
    text = (
        "Отзывы покупателей: 4.9 из 5\n\n"
        "Мария ⭐⭐⭐⭐⭐: Заказывала платье, размер подошел идеально, доставка за 3 дня.\n\n"
        "Алина ⭐⭐⭐⭐⭐: Джинсы сели отлично, качество супер, буду брать еще.\n\n"
        "Ольга ⭐⭐⭐⭐⭐: Сумка как на фото, быстрая отправка, рекомендую магазин."
    )
    await safe_show(callback, text, reply_markup=back_kb())
    await callback.answer()

async def promo_cb(callback: types.CallbackQuery):
    text = (
        "Акции\n\n"
        "Промокод PRIVET10 - скидка 10% на первый заказ.\n"
        "Скажи промокод при оформлении заказа.\n\n"
        "🔥 Хит недели: Платье атласное - 2500 руб вместо 3200 руб\n"
        "💎 Топ базовый - 990 руб вместо 1290 руб"
    )
    await safe_show(callback, text, reply_markup=back_kb())
    await callback.answer()

async def sizechart_main_cb(callback: types.CallbackQuery):
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🛍️ К магазину", callback_data="shop")],
        [InlineKeyboardButton(text="⬅️ Назад", callback_data="home")],
    ])
    await safe_show(callback, SIZE_CHART, reply_markup=kb)
    await callback.answer()

async def delivery_cb(callback: types.CallbackQuery):
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🚀 Яндекс - 290 руб", callback_data="delivery_choice:yandex"), InlineKeyboardButton(text="📦 СДЭК - 350 руб", callback_data="delivery_choice:sdek")],
        [InlineKeyboardButton(text="🏪 5Post - 250 руб", callback_data="delivery_choice:5post"), InlineKeyboardButton(text="📮 Почта - 300 руб", callback_data="delivery_choice:pochta")],
        [InlineKeyboardButton(text="🏙 Курьер - 500 руб", callback_data="delivery_choice:courier"), InlineKeyboardButton(text="🏠 Самовывоз - 0 руб", callback_data="delivery_choice:pickup")],
        [InlineKeyboardButton(text="🛍 К коллекции", callback_data="shop")],
        [InlineKeyboardButton(text="⬅️ На главную", callback_data="home")],
    ])
    await safe_show(callback, DELIVERY_TEXT, reply_markup=kb)
    await callback.answer()

async def delivery_choice_cb(callback: types.CallbackQuery):
    mapping = {
        "yandex": "🚀 Яндекс Доставка - 290 руб, 1-2 дня, до двери. Курьер позвонит за час.",
        "sdek": "📦 СДЭК - 350 руб, 2-4 дня. До пункта выдачи или до двери. Трек-номер пришлем в чат.",
        "5post": "🏪 5Post - 250 руб, 3-5 дней. Забрать в Пятёрочке рядом с домом. Придет SMS.",
        "pochta": "📮 Почта России - 300 руб, 4-7 дней. До отделения. Трек-номер пришлем в чат.",
        "courier": "🏙 Курьер по городу - 500 руб, в день заказа. Доставка с 10:00 до 20:00.",
        "pickup": "🏠 Самовывоз - бесплатно. Забрать в шоуруме, адрес пришлем после заказа.",
    }
    key = callback.data.replace("delivery_choice:", "")
    text = mapping.get(key, "Доставка")
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="✅ Выбрать эту доставку и заказать", callback_data="checkout")],
        [InlineKeyboardButton(text="🚚 Все способы доставки", callback_data="delivery")],
        [InlineKeyboardButton(text="⬅️ На главную", callback_data="home")],
    ])
    await safe_show(callback, f"{text}\n\nНажми 'Заказать', чтобы оформить с этой доставкой.", reply_markup=kb)
    await callback.answer()

async def sizes_stock_cb(callback: types.CallbackQuery):
    pid = callback.data.replace("sizes_stock:", "")
    p = next((x for x in PRODUCTS if x["id"] == pid), None)
    if not p:
        await callback.answer()
        return
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="⬅️ К товару", callback_data=f"product:{pid}")],
        [InlineKeyboardButton(text="📏 Размерная сетка", callback_data=f"sizechart:{pid}")],
    ])
    await safe_show(callback, f"{p['title']}\n\n{sizes_stock_line(p)}\n\n✅ - есть в наличии, можно заказывать.\n❌ - закончился, напиши нам - привезем под заказ за 5-7 дней.", reply_markup=kb)
    await callback.answer()

async def outofstock_cb(callback: types.CallbackQuery):
    await callback.answer("Этот размер закончился. Выбери другой размер с ✅ или напиши нам - привезем под заказ.", show_alert=True)

async def track_cb(callback: types.CallbackQuery):
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="💬 Написать нам", callback_data="contact")],
        [InlineKeyboardButton(text="⬅️ На главную", callback_data="home")],
    ])
    await safe_show(callback, TRACK_TEXT, reply_markup=kb)
    await callback.answer()

async def about_cb(callback: types.CallbackQuery):
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🛍 К коллекции", callback_data="shop")],
        [InlineKeyboardButton(text="💬 Связаться", callback_data="contact")],
        [InlineKeyboardButton(text="⬅️ На главную", callback_data="home")],
    ])
    await safe_show(callback, ABOUT_TEXT, reply_markup=kb)
    await callback.answer()

async def contact_cb(callback: types.CallbackQuery):
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="💬 Написать стилисту", url="https://t.me/AnastasiiaVNrus")],
        [InlineKeyboardButton(text="🛍 К коллекции", callback_data="shop")],
        [InlineKeyboardButton(text="⬅️ На главную", callback_data="home")],
    ])
    await safe_show(callback, 
        "💬 СВЯЗАТЬСЯ / СТИЛИСТ\n\n"
        "Напиши нам в Telegram: @AnastasiiaVNrus\n"
        "Или оставь сообщение здесь, ответим в течение часа.\n\n"
        "Что поможем:\n"
        "• Подобрать размер по меркам\n"
        "• Собрать образ из 2-3 вещей\n"
        "• Проверить наличие размера\n"
        "• Отследить заказ\n\n"
        "Часы работы: 10:00-20:00\n"
        "Доставка: Яндекс, СДЭК, 5Post, Почта России",
        reply_markup=kb
    )
    await callback.answer()

def build_dp():
    dp = Dispatcher()
    dp.message.register(start_cmd, Command("start"))
    dp.callback_query.register(home_cb, F.data == "home")
    # портфолио убрано, только магазин
    dp.callback_query.register(shop_cb, F.data == "shop")
    dp.callback_query.register(category_cb, F.data.startswith("cat:"))
    dp.callback_query.register(product_cb, F.data.startswith("product:"))
    dp.callback_query.register(size_cb, F.data.startswith("size:"))
    dp.callback_query.register(sizechart_cb, F.data.startswith("sizechart:"))
    dp.callback_query.register(needsize_cb, F.data == "needsize")
    dp.callback_query.register(fav_cb, F.data.startswith("fav:"))
    dp.callback_query.register(favorites_cb, F.data == "favorites")
    dp.callback_query.register(add_cb, F.data.startswith("add:"))
    dp.callback_query.register(cart_cb, F.data == "cart")
    dp.callback_query.register(clear_cart_cb, F.data == "clear_cart")
    dp.callback_query.register(checkout_cb, F.data == "checkout")
    # услуги фотосессий убраны
    dp.callback_query.register(reviews_cb, F.data == "reviews")
    dp.callback_query.register(stylist_cb, F.data == "stylist")
    dp.callback_query.register(promo_cb, F.data == "promo")
    dp.callback_query.register(delivery_cb, F.data == "delivery")
    dp.callback_query.register(delivery_choice_cb, F.data.startswith("delivery_choice:"))
    dp.callback_query.register(sizes_stock_cb, F.data.startswith("sizes_stock:"))
    dp.callback_query.register(outofstock_cb, F.data.startswith("outofstock:"))
    dp.callback_query.register(quick_cb, F.data.startswith("quick:"))
    dp.callback_query.register(order_delivery_cb, F.data.startswith("order_delivery:"))
    dp.callback_query.register(track_cb, F.data == "track")
    dp.callback_query.register(about_cb, F.data == "about")
    dp.callback_query.register(sizechart_main_cb, F.data == "sizechart_main")
    dp.callback_query.register(contact_cb, F.data == "contact")
    dp.message.register(name_received, Order.waiting_name)
    dp.message.register(phone_received, Order.waiting_phone)
    dp.message.register(address_received, Order.waiting_address)
    return dp

async def main():
    bot = Bot(token=BOT_TOKEN)
    dp = build_dp()
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
