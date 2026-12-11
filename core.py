# -*- coding: utf-8 -*-
import json
import os
from telebot import types
import data

LOGO_PATH = "source/logo.png"
REQUESTS_FILE = "requests.json"

user_favorites = {}


# --- РАБОТА С ЗАЯВКАМИ ---

def load_requests():
    """Загружает список заявок из JSON-файла."""
    if os.path.exists(REQUESTS_FILE):
        try:
            with open(REQUESTS_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception as e:
            print(f"Ошибка чтения {REQUESTS_FILE}: {e}")
            return []
    return []


def save_requests(requests_list):
    """Сохраняет список заявок в JSON-файл."""
    try:
        with open(REQUESTS_FILE, "w", encoding="utf-8") as f:
            json.dump(requests_list, f, ensure_ascii=False, indent=4)
    except Exception as e:
        print(f"Ошибка записи в {REQUESTS_FILE}: {e}")


# Загружаем заявки при старте
all_requests = load_requests()


def add_request(req_data):
    """Добавляет заявку и сохраняет изменения."""
    global all_requests
    all_requests.append(req_data)
    save_requests(all_requests)


def remove_request(req_index):
    """Удаляет заявку по индексу и сохраняет изменения."""
    global all_requests
    if 0 <= req_index < len(all_requests):
        all_requests.pop(req_index)
        save_requests(all_requests)
        return True
    return False


# --- КЛАВИАТУРЫ ---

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
    button_cancel = types.KeyboardButton(text="❌ Отмена")
    kb.add(button_phone)
    kb.add(button_cancel)
    return kb


def get_cancel_request_menu():
    kb = types.InlineKeyboardMarkup(row_width=1)
    kb.add(types.InlineKeyboardButton("⬅️ Отмена", callback_data="main_menu"))
    return kb


def get_admin_request_menu(req_idx):
    """Кнопка удаления для конкретной заявки."""
    kb = types.InlineKeyboardMarkup(row_width=1)
    kb.add(types.InlineKeyboardButton("❌ Удалить заявку", callback_data=f"del_req_{req_idx}"))
    return kb
