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

CATALOG = {
    "kitchen": {
        "title": "Кухня",
        "projects": [
            # Кухня 1
            [
                "https://i.imgur.com/mMLkNHD.jpeg",
                "https://i.imgur.com/ugWwPAQ.jpeg"
            ],
            # Кухня 2
            [
                "https://i.imgur.com/PAQZArA.jpeg",
                "https://i.imgur.com/ot6rqSv.jpeg"
            ],
            # Кухня 3
            [
                "https://i.imgur.com/SuallYK.jpeg",
                "https://i.imgur.com/KeLhBQ9.jpeg",
                "https://i.imgur.com/DswZRpk.jpeg",
                "https://i.imgur.com/ftZf4yA.jpeg"
            ],
            # Кухня 4
            ["https://i.imgur.com/1bl6CVp.jpeg"],
            # Кухня 5
            ["https://i.imgur.com/o8hq55H.jpeg"],
            # Кухня 6
            [
                "https://i.imgur.com/SjhA7mK.jpeg",
                "https://i.imgur.com/bbFUWSs.jpeg"
            ],
            # Кухня 7
            ["https://i.imgur.com/HwSXkJP.jpeg"],
            # Кухня 8
            [
                "https://i.imgur.com/qSQFcR4.jpeg",
                "https://i.imgur.com/chNGzNE.jpeg",
                "https://i.imgur.com/B3jY0bu.jpeg"
            ],
            # Кухня 9
            [
                "https://i.imgur.com/e6X47Fk.jpeg",
                "https://i.imgur.com/EOn55Md.jpeg"
            ],
            # Кухня 10
            [
                "https://i.imgur.com/NUM7TAl.jpeg",
                "https://i.imgur.com/nsrsKJR.jpeg",
                "https://i.imgur.com/ADAJRfA.jpeg",
                "https://i.imgur.com/Tzaghrg.jpeg"
            ]
        ]
    },
    "wardrobe": {
        "title": "Система хранения",
        "projects": [
            # Шкаф 1
            [
                "https://i.imgur.com/kvXUsnv.jpeg",
                "https://i.imgur.com/B2W6ECu.jpeg"
            ],
            # Шкаф 2
            [
                "https://i.imgur.com/Nqy1KFU.jpeg",
                "https://i.imgur.com/K4FtuTD.jpeg"
            ],
            # Шкаф 3
            [
                "https://i.imgur.com/50syJOs.jpeg",
                "https://i.imgur.com/9Re0KId.jpeg"
            ]
        ]
    },
    "bath": {
        "title": "Ванная",
        "projects": [
            # Ванная 1
            [
                "https://i.imgur.com/aKqj93s.jpeg",
                "https://i.imgur.com/2GNlq44.jpeg"
            ],
            # Ванная 2
            [
                "https://i.imgur.com/fkabORV.jpeg",
                "https://i.imgur.com/Gle22qy.jpeg",
                "https://i.imgur.com/nRJL1oL.jpeg"
            ],
            # Ванная 3
            [
                "https://i.imgur.com/JMjWQjC.jpeg",
                "https://i.imgur.com/uLmuGW2.jpeg"
            ]
        ]
    },
    "ceil": {
        "title": "Потолки",
        "projects": [
            # Потолки 1
            ["https://i.imgur.com/24zzVll.jpeg"],
            # Потолки 2
            ["https://i.imgur.com/oQ1XKCj.jpeg"],
            # Потолки 3
            ["https://i.imgur.com/1rGkBMR.jpeg"]
        ]
    }
}

REQUEST_TEXT = (
    "📏 <b>Запрос на замер</b>\n\n"
    "Вы можете отправить свой номер автоматически или ввести данные вручную.\n\n"
    "Нажмите кнопку ниже, чтобы поделиться контактом, или введите <b>ФИО</b> вручную:"
)

REQUEST_ENTER_NAME = (
    "✍️ Пожалуйста, введите ваше <b>ФИО</b> (или как к вам обращаться):"
)

REQUEST_ENTER_PHONE = (
    "📱 Теперь введите ваш <b>номер телефона</b> (например, +79991234567):"
)

REQUEST_SUCCESS = (
    "✅ <b>Спасибо!</b>\n\n"
    "Ваша заявка принята. Мы свяжемся с вами в течение 15 минут (в рабочее время)."
)

ADMIN_PASSWORD = "admin"
ADMIN_ENTER_PASSWORD = "🔒 Введите пароль для доступа к панели администратора:"
ADMIN_WRONG_PASSWORD = "❌ Неверный пароль. Доступ запрещен."
ADMIN_NO_REQUESTS = "📭 На данный момент новых заявок нет."
