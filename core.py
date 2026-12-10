# -*- coding: utf-8 -*-
from telebot import types
import data

LOGO_PATH = "source/logo.png"
user_favorites = {}
all_requests = []


def get_main_menu():
    kb = types.InlineKeyboardMarkup(row_width=1)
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


def get_catalog_view_menu(cat_id, project_index, is_fav=False):
    """Динамическая клавиатура для просмотра проекта."""
    kb = types.InlineKeyboardMarkup(row_width=2)
    proj_count = len(data.CATALOG[cat_id]["projects"])

    if proj_count > 1:
        prev_idx = (project_index - 1) % proj_count
        next_idx = (project_index + 1) % proj_count
        kb.add(
            types.InlineKeyboardButton("⬅️", callback_data=f"view_{cat_id}_{prev_idx}"),
            types.InlineKeyboardButton("➡️", callback_data=f"view_{cat_id}_{next_idx}")
        )

    kb.add(types.InlineKeyboardButton("Показать 5 примеров", callback_data=f"show5_{cat_id}"))

    # Меняем текст в зависимости от того, в избранном ли проект
    if is_fav:
        kb.add(types.InlineKeyboardButton("💔 Убрать из избранного", callback_data=f"unfav_{cat_id}_{project_index}"))
    else:
        kb.add(types.InlineKeyboardButton("❤️ В избранное", callback_data=f"fav_{cat_id}_{project_index}"))

    kb.add(types.InlineKeyboardButton("⬅️ Назад в меню", callback_data="main_menu"))
    return kb


def get_catalog_album_menu(cat_id):
    kb = types.InlineKeyboardMarkup(row_width=1)
    kb.add(types.InlineKeyboardButton("Показать следующие 5 примеров", callback_data=f"show5_{cat_id}"))
    kb.add(types.InlineKeyboardButton("⬅️ Назад в каталог", callback_data=f"cat_{cat_id}"))
    return kb


def get_show5_item_menu(cat_id, project_index):
    """Клавиатура под каждым из 5 альбомов."""
    kb = types.InlineKeyboardMarkup(row_width=1)
    kb.add(types.InlineKeyboardButton("❤️ В избранное", callback_data=f"fav_{cat_id}_{project_index}"))
    return kb


def get_favorites_empty_menu():
    kb = types.InlineKeyboardMarkup(row_width=1)
    kb.add(types.InlineKeyboardButton("⬅️ Назад", callback_data="main_menu"))
    return kb


def get_favorite_item_menu(project_urls, idx):
    kb = types.InlineKeyboardMarkup(row_width=1)
    kb.add(types.InlineKeyboardButton("❌ Убрать из избранного", callback_data=f"rm_fav_{idx}"))
    return kb


def get_request_phone_menu():
    kb = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
    button_phone = types.KeyboardButton(text="📱 Отправить мой номер", request_contact=True)
    kb.add(button_phone)
    return kb


def get_cancel_request_menu():
    kb = types.InlineKeyboardMarkup(row_width=1)
    kb.add(types.InlineKeyboardButton("⬅️ Отмена", callback_data="main_menu"))
    return kb
