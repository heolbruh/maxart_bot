# -*- coding: utf-8 -*-
"""Данные для бота MaxArt"""

WELCOME_TEXT = (
    "Компания <b>MaxArt</b> рада приветствовать вас на своей странице!\n\n"
    "Давайте знакомиться — мы команда мастеров и дизайнеров с опытом работы более 15 лет. "
    "Проектируем, изготавливаем и устанавливаем любую корпусную и встроенную мебель "
    "по индивидуальным размерам и дизайну."
)

CONTACTS_TEXT = (
    "📞 <b>Наши контакты</b>\n\n"
    "Телефон: +7 (999) 123-45-67\n"
    "Адрес: г. Москва, ул. Мебельная, д. 10\n"
    "Режим работы: Пн-Пт с 10:00 до 19:00\n\n"
    "Мы всегда рады ответить на ваши вопросы!"
)

FAQ_ANSWERS = {
    "faq_1": "Срок изготовления корпусной мебели составляет от 15 до 30 рабочих дней в зависимости от сложности проекта.",
    "faq_2": "Да, вы можете вызвать нашего замерщика бесплатно в пределах города. Выезд за город обсуждается индивидуально.",
    "faq_3": "Мы работаем с качественной фурнитурой (Blum, Hettich) и используем ЛДСП и МДФ от проверенных производителей."
}

FAQ_QUESTIONS = [
    ("faq_1", "Какие сроки изготовления?"),
    ("faq_2", "Есть ли бесплатный замер?"),
    ("faq_3", "Какие материалы вы используете?")
]

# Ключи БЕЗ префикса cat_
CATALOG = {
    "kitchen": {
        "title": "Кухни",
        "photos": [
            "https://deposite.pictures/p/790d5b706de34c15b1d8474465543882",
            "https://deposite.pictures/p/c663e4807bd2431b96b8e6092a274ce4",
            "https://deposite.pictures/p/36cc4ee7cc654105b72280a10624e611",
            "https://deposite.pictures/p/6824c31038454f5e8aee078a8aaa21af",
            "https://deposite.pictures/p/31ce85dc4c7f49f492874d176f2575f2",
            "https://deposite.pictures/p/dc63714e5c2f4c33bcdbf2499bc153c2",
            "https://deposite.pictures/p/6fa9af639f54403682443fde26301843",
            "https://deposite.pictures/p/1366ebca32214885af0198037dcaf91c",
            "https://deposite.pictures/p/686946eff5ba4917ab0123f527d2343c",
            "https://deposite.pictures/p/569999dff51344229d7236abd0cba371"
        ]
    },
    "wardrobe": {
        "title": "Системы хранения",
        "photos": [
            "https://deposite.pictures/p/64f08c1b9ec547038c112b28a4df2188",
            "https://deposite.pictures/p/9736ef4fd5b24381a03216db056af3f0",
            "https://deposite.pictures/p/827769caa92b481a9e76da3432aa80d4",
            "https://deposite.pictures/p/fb8649c494ed4c4db5e503694d1e4b82",
            "https://deposite.pictures/p/87cf268a1aa7496d8f807cc32a9d4c10"
        ]
    },
    "bath": {
        "title": "Ванные комнаты",
        "photos": [
            "https://deposite.pictures/p/6e79e53cfb684724afd9717e9a9b1d82",
            "https://deposite.pictures/p/ab9f5e62a6164b48bcca3a9fc2d3deb5",
            "https://deposite.pictures/p/9f21229b75b44ccf8ef3652fd25d9258",
            "https://deposite.pictures/p/1482149b5d184da38a04cf74ced715e5",
            "https://deposite.pictures/p/9a00d9d7e89b4556bca902a0f9586c78"
        ]
    },
    "ceil": {
        "title": "Натяжные потолки",
        "photos": [
            "https://images.unsplash.com/photo-1513694203232-719a280e022f?q=80&w=1200&auto=format&fit=crop",
            "https://images.unsplash.com/photo-1600585154340-be6161a56a0c?q=80&w=1200&auto=format&fit=crop",
            "https://images.unsplash.com/photo-1505691938895-1758d7feb511?q=80&w=1200&auto=format&fit=crop"
        ]
    }
}

REQUEST_TEXT = (
    "📏 <b>Запрос на замер</b>\n\n"
    "Оставьте свой номер телефона, и наш менеджер свяжется с вами в ближайшее время, "
    "чтобы согласовать удобное время для бесплатного замера."
)

REQUEST_SUCCESS = (
    "✅ <b>Спасибо!</b>\n\n"
    "Ваша заявка принята. Мы свяжемся с вами в течение 15 минут (в рабочее время)."
)

# --- АДМИНКА ---
ADMIN_PASSWORD = "admin"
ADMIN_ENTER_PASSWORD = "🔒 Введите пароль для доступа к панели администратора:"
ADMIN_WRONG_PASSWORD = "❌ Неверный пароль. Доступ запрещен."
ADMIN_NO_REQUESTS = "📭 На данный момент новых заявок нет."