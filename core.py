# -*- coding: utf-8 -*-
from telebot import types
import data

LOGO_PATH = "source/logo.png"

# Хранилища в памяти
user_favorites = {}
all_requests = []  # Список для хранения заявок


def get_main_menu():
    kb = types.InlineKeyboardMarkup(row_width=2)
    kb.add(
        types.InlineKeyboardButton("Кухни", callback_data="cat_kitchen"),
        types.InlineKeyboardButton("Системы хранения", callback_data="cat_wardrobe"),
        types.InlineKeyboardButton("Ванные комнаты", callback_data="cat_bath"),
        types.InlineKeyboardButton("Натяжные потолки", callback_data="cat_ceil"),
        types.InlineKeyboardButton("Запрос на замер", callback_data="request_measure"),
        types.InlineKeyboardButton("Наши контакты", callback_data="contacts"),
        types.InlineKeyboardButton("Частые вопросы", callback_data="faq_menu"),
        types.InlineKeyboardButton("❤️ Избранное", callback_data="favorites")
    )
    return kb


def get_contacts_menu():
    kb = types.InlineKeyboardMarkup(row_width=1)
    kb.add(types.InlineKeyboardButton("⬅️ Назад", callback_data="main_menu"))
    return kb


def get_faq_menu():
    kb = types.InlineKeyboardMarkup(row_width=1)
    for cb, text in data.FAQ_QUESTIONS:
        kb.add(types.InlineKeyboardButton(text, callback_data=cb))
    kb.add(types.InlineKeyboardButton("⬅️ Назад", callback_data="main_menu"))
    return kb


def get_faq_answer_menu():
    kb = types.InlineKeyboardMarkup(row_width=1)
    kb.add(types.InlineKeyboardButton("⬅️ Назад к вопросам", callback_data="faq_menu"))
    return kb


def get_catalog_view_menu(cat_id, current_index, photo_url, is_fav):
    kb = types.InlineKeyboardMarkup(row_width=2)
    cat_len = len(data.CATALOG[cat_id]["photos"])

    if cat_len > 1:
        prev_idx = (current_index - 1) % cat_len
        next_idx = (current_index + 1) % cat_len
        kb.add(
            types.InlineKeyboardButton("⬅️", callback_data=f"view_{cat_id}_{prev_idx}"),
            types.InlineKeyboardButton("➡️", callback_data=f"view_{cat_id}_{next_idx}")
        )

    kb.add(types.InlineKeyboardButton("Показать 5 примеров", callback_data=f"show5_{cat_id}"))

    if is_fav:
        kb.add(types.InlineKeyboardButton("💔 Убрать из избранного", callback_data=f"unfav_{cat_id}_{current_index}"))
    else:
        kb.add(types.InlineKeyboardButton("❤️ В избранное", callback_data=f"fav_{cat_id}_{current_index}"))

    kb.add(types.InlineKeyboardButton("⬅️ Назад в меню", callback_data="main_menu"))
    return kb


def get_catalog_album_menu(cat_id):
    kb = types.InlineKeyboardMarkup(row_width=1)
    kb.add(types.InlineKeyboardButton("Показать следующие 5 примеров", callback_data=f"show5_{cat_id}"))
    kb.add(types.InlineKeyboardButton("⬅️ Назад в каталог", callback_data=f"cat_{cat_id}"))
    return kb


def get_favorites_empty_menu():
    kb = types.InlineKeyboardMarkup(row_width=1)
    kb.add(types.InlineKeyboardButton("⬅️ Назад", callback_data="main_menu"))
    return kb


def get_favorite_item_menu(photo_url, idx):
    kb = types.InlineKeyboardMarkup(row_width=1)
    kb.add(types.InlineKeyboardButton("❌ Убрать из избранного", callback_data=f"rm_fav_{idx}"))
    return kb


def get_request_phone_menu():
    """Клавиатура для запроса номера телефона."""
    kb = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
    button_phone = types.KeyboardButton(text="📱 Отправить мой номер", request_contact=True)
    kb.add(button_phone)
    return kb


def get_cancel_request_menu():
    """Кнопка Назад для отмены."""
    kb = types.InlineKeyboardMarkup(row_width=1)
    kb.add(types.InlineKeyboardButton("⬅️ Отмена", callback_data="main_menu"))
    return kb