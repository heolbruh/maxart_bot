# -*- coding: utf-8 -*-
import logging
import os
import requests
import datetime
from telebot import TeleBot, types
from telebot.apihelper import ApiTelegramException
import core
import data

#TOKEN = os.getenv("MAXART_BOT_TOKEN", "ВАШ_ТОКЕН_ЗДЕСЬ")
TOKEN = "8533200799:AAFoaFuMqjY9lQqdYgohhtpT4R4wppH9wnE"
MAIN_ADMIN_ID = 123456789  # Замените на ваш ID

bot = TeleBot(TOKEN, parse_mode="HTML")
try:
    bot.set_chat_menu_button(
        menu_button=types.MenuButtonCommands()
    )
    logging.info("Кнопка меню успешно настроена.")
except Exception as e:
    logging.error(f"Не удалось настроить кнопку меню: {e}")

try:
    bot.set_my_commands([
        types.BotCommand("start", "Запустить бота и открыть меню"),

    ])
except Exception as e:
    logging.error(f"Не удалось установить команды: {e}")

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')

authorized_admins = {}
user_last_album_ids = {}
user_show5_messages = {}
user_temp_request = {}

TEMP_DIR = "temp_photos"
if not os.path.exists(TEMP_DIR):
    os.makedirs(TEMP_DIR)


def download_image(url, filename):
    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        }
        response = requests.get(url, headers=headers, stream=True, timeout=30, verify=False)
        response.raise_for_status()
        filepath = os.path.join(TEMP_DIR, filename)
        with open(filepath, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
        return filepath
    except Exception as e:
        logging.error(f"Не удалось скачать {url}: {e}")
        return None


def send_main_menu(chat_id, message_id=None):
    keyboard = core.get_main_menu()
    if chat_id in user_show5_messages:
        for mid in user_show5_messages[chat_id]:
            try:
                bot.delete_message(chat_id, mid)
            except:
                pass
        user_show5_messages[chat_id] = []

    if message_id:
        try:
            with open(core.LOGO_PATH, 'rb') as photo:
                bot.edit_message_media(
                    chat_id=chat_id, message_id=message_id,
                    media=types.InputMediaPhoto(media=photo, caption=data.WELCOME_TEXT, parse_mode="HTML"),
                    reply_markup=keyboard
                )
            return
        except ApiTelegramException as e:
            if "message is not modified" in str(e): return
            try:
                bot.delete_message(chat_id, message_id)
            except:
                pass

    try:
        with open(core.LOGO_PATH, 'rb') as photo:
            bot.send_photo(chat_id=chat_id, photo=photo, caption=data.WELCOME_TEXT, reply_markup=keyboard,
                           parse_mode="HTML")
    except Exception as e:
        logging.error(f"Не удалось загрузить логотип: {e}")
        bot.send_message(chat_id=chat_id, text=data.WELCOME_TEXT, reply_markup=keyboard)


def send_catalog_project(chat_id, cat_id, project_index, message_id=None, is_edit=False):
    # ... (код функции send_catalog_project без изменений) ...
    if cat_id.startswith("cat_"): cat_id = cat_id[4:]
    if cat_id not in data.CATALOG: return

    cat_data = data.CATALOG[cat_id]
    project_urls = cat_data["projects"][project_index]
    caption = f"<b>{cat_data['title']} вариант {project_index + 1}</b>"

    user_favs = core.user_favorites.get(chat_id, [])
    is_fav = project_urls[0] in [p[0] for p in user_favs] if user_favs else False
    keyboard = core.get_catalog_view_menu(cat_id, project_index, is_fav)

    if is_edit:
        old_album_ids = user_last_album_ids.get(chat_id, [])
        for old_id in old_album_ids:
            try:
                bot.delete_message(chat_id, old_id)
            except:
                pass
        user_last_album_ids[chat_id] = []
        if message_id:
            try:
                bot.delete_message(chat_id, message_id)
            except:
                pass
        if chat_id in user_show5_messages:
            for mid in user_show5_messages[chat_id]:
                try:
                    bot.delete_message(chat_id, mid)
                except:
                    pass
            user_show5_messages[chat_id] = []

    media_group_urls = []
    for i, url in enumerate(project_urls):
        cap = caption if i == 0 else ""
        media_group_urls.append(types.InputMediaPhoto(media=url, caption=cap, parse_mode="HTML"))

    try:
        sent_messages = bot.send_media_group(chat_id=chat_id, media=media_group_urls)
        if sent_messages:
            user_last_album_ids[chat_id] = [msg.message_id for msg in sent_messages]
        bot.send_message(chat_id, "Управление:", reply_markup=keyboard)
        return
    except Exception as e:
        logging.warning(f"Telegram не смог скачать фото напрямую: {e}. Пробуем локально...")

    local_photos = []
    for i, url in enumerate(project_urls):
        local_path = download_image(url, f"{cat_id}_{project_index}_{i}.jpg")
        if local_path: local_photos.append(local_path)

    if local_photos:
        media_group_files = []
        for i, p in enumerate(local_photos):
            cap = caption if i == 0 else ""
            media_group_files.append(types.InputMediaPhoto(media=open(p, 'rb'), caption=cap, parse_mode="HTML"))

        sent_messages = bot.send_media_group(chat_id=chat_id, media=media_group_files)
        if sent_messages:
            user_last_album_ids[chat_id] = [msg.message_id for msg in sent_messages]

        for media in media_group_files: media.media.close()
        for p in local_photos:
            try:
                os.remove(p)
            except:
                pass

        bot.send_message(chat_id, "Управление:", reply_markup=keyboard)
    else:
        bot.send_message(chat_id, "Не удалось загрузить проект. Попробуйте позже.")


@bot.message_handler(commands=['start', 'menu'])
def cmd_start(message):
    user_temp_request.pop(message.chat.id, None)
    send_main_menu(message.chat.id)


@bot.message_handler(commands=['admin'])
def cmd_admin(message):
    bot.send_message(message.chat.id, data.ADMIN_ENTER_PASSWORD)
    bot.register_next_step_handler(message, check_admin_password)


def check_admin_password(message):
    if message.text and message.text.strip().lower() == data.ADMIN_PASSWORD:
        authorized_admins[message.from_user.id] = True
        bot.send_message(message.chat.id, "✅ Доступ разрешен.")
        show_requests_menu(message.chat.id)
    else:
        bot.send_message(message.chat.id, data.ADMIN_WRONG_PASSWORD)


def show_requests_menu(chat_id):
    if not core.all_requests:
        bot.send_message(chat_id, data.ADMIN_NO_REQUESTS)
        return

    bot.send_message(chat_id, f"📋 <b>Список заявок ({len(core.all_requests)} шт.):</b>")
    for i, req in enumerate(core.all_requests):
        text = (
            f"<b>Заявка #{i + 1}</b>\n"
            f"👤 Имя: {req['name']}\n"
            f"📞 Телефон: {req['phone']}\n"
            f"🆔 ID: <code>{req['user_id']}</code>\n"
            f"🔗 Username: {req['username']}\n"
            f"🕒 Время: {req['time']}"
        )
        bot.send_message(chat_id, text, reply_markup=core.get_admin_request_menu(i))


@bot.message_handler(content_types=['contact'])
def handle_contact(message):
    if message.contact is not None:
        phone = message.contact.phone_number
        first_name = message.contact.first_name
        user_id = message.from_user.id
        username = f"@{message.from_user.username}" if message.from_user.username else "нет username"
        now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")

        request_data = {
            "name": first_name, "phone": phone, "user_id": user_id, "username": username, "time": now
        }
        core.add_request(request_data)

        bot.send_message(
            message.chat.id, data.REQUEST_SUCCESS, reply_markup=types.ReplyKeyboardRemove()
        )
        user_temp_request.pop(message.chat.id, None)
        #send_main_menu(message.chat.id)

        admin_text = (
            "🔔 <b>НОВАЯ ЗАЯВКА НА ЗАМЕР!</b>\n\n"
            f"👤 Имя: {first_name}\n"
            f"📞 Телефон: {phone}\n"
            f"🆔 User ID: <code>{user_id}</code>\n"
            f"🔗 Username: {username}\n"
            f"🕒 Время: {now}"
        )
        try:
            bot.send_message(MAIN_ADMIN_ID, admin_text)
        except Exception as e:
            logging.error(f"Не удалось отправить заявку админу: {e}")


def process_request_name(message):
    chat_id = message.chat.id
    text = message.text
    if text and (text.lower() in ["отмена", "❌ отмена", "/cancel"] or text == "❌ Отмена"):
        user_temp_request.pop(chat_id, None)
        bot.send_message(chat_id, "Запрос на замер отменен.", reply_markup=types.ReplyKeyboardRemove())
        send_main_menu(chat_id)
        return
    if not text:
        bot.send_message(chat_id, "Пожалуйста, введите ФИО текстом.")
        bot.register_next_step_handler(message, process_request_name)
        return

    user_temp_request[chat_id]["name"] = text.strip()
    bot.send_message(chat_id, data.REQUEST_ENTER_PHONE, reply_markup=core.get_request_phone_menu())
    bot.register_next_step_handler(message, process_request_phone)


def process_request_phone(message):
    chat_id = message.chat.id
    text = message.text
    if text and (text.lower() in ["отмена", "❌ отмена", "/cancel"] or text == "❌ Отмена"):
        user_temp_request.pop(chat_id, None)
        bot.send_message(chat_id, "Запрос на замер отменен.", reply_markup=types.ReplyKeyboardRemove())
        send_main_menu(chat_id)
        return
    if not text or len(text) < 5:
        bot.send_message(chat_id, "Пожалуйста, введите корректный номер телефона (например, +79991234567).")
        bot.register_next_step_handler(message, process_request_phone)
        return

    phone = text.strip()
    name = user_temp_request[chat_id].get("name", "Не указано")
    user_id = message.from_user.id
    username = f"@{message.from_user.username}" if message.from_user.username else "нет username"
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")

    request_data = {"name": name, "phone": phone, "user_id": user_id, "username": username, "time": now}
    core.add_request(request_data)

    bot.send_message(message.chat.id, data.REQUEST_SUCCESS, reply_markup=types.ReplyKeyboardRemove())
    user_temp_request.pop(chat_id, None)
    #send_main_menu(chat_id)

    admin_text = (
        "🔔 <b>НОВАЯ ЗАЯВКА НА ЗАМЕР (Ручной ввод)!</b>\n\n"
        f"👤 Имя: {name}\n"
        f"📞 Телефон: {phone}\n"
        f"🆔 User ID: <code>{user_id}</code>\n"
        f"🔗 Username: {username}\n"
        f"🕒 Время: {now}"
    )
    try:
        bot.send_message(MAIN_ADMIN_ID, admin_text)
    except Exception as e:
        logging.error(f"Не удалось отправить заявку админу: {e}")


@bot.callback_query_handler(func=lambda call: True)
def handle_callback(call):
    chat_id = call.message.chat.id
    msg_id = call.message.message_id
    data_cb = call.data

    try:
        if data_cb == "main_menu":
            user_temp_request.pop(chat_id, None)
            send_main_menu(chat_id, msg_id)

        elif data_cb.startswith("del_req_"):
            idx = int(data_cb.rsplit("_", 1)[1])
            if core.remove_request(idx):
                bot.answer_callback_query(call.id, "✅ Заявка удалена")
                try:
                    bot.delete_message(chat_id, msg_id)
                except:
                    pass
                # Опционально: обновить список
                # show_requests_menu(chat_id)
            else:
                bot.answer_callback_query(call.id, "Ошибка: заявка не найдена")

        elif data_cb == "contacts":
            bot.send_contact(chat_id=chat_id, phone_number="+79991234567", first_name="MaxArt",
                             last_name="Студия мебели")
            bot.send_message(chat_id, data.CONTACTS_TEXT + "\n\n<i>Нажмите на контакт выше, чтобы позвонить.</i>",
                             reply_markup=core.get_contacts_menu())
            try:
                bot.delete_message(chat_id, msg_id)
            except:
                pass

        elif data_cb == "faq_menu":
            bot.send_message(chat_id, "Выберите интересующий вас вопрос:", reply_markup=core.get_faq_menu())
            try:
                bot.delete_message(chat_id, msg_id)
            except:
                pass

        elif data_cb in data.FAQ_ANSWERS:
            try:
                bot.edit_message_text(f"<b>Ответ:</b>\n\n{data.FAQ_ANSWERS[data_cb]}", chat_id, msg_id,
                                      reply_markup=core.get_faq_answer_menu())
            except ApiTelegramException:
                pass

        elif data_cb == "request_measure":
            try:
                bot.delete_message(chat_id, msg_id)
            except:
                pass
            user_temp_request[chat_id] = {}
            bot.send_message(chat_id, data.REQUEST_TEXT, reply_markup=core.get_request_phone_menu())
            bot.send_message(chat_id, data.REQUEST_ENTER_NAME)
            bot.register_next_step_handler(call.message, process_request_name)

        elif data_cb.startswith("cat_"):
            send_catalog_project(chat_id, data_cb[4:], project_index=0, message_id=msg_id, is_edit=True)

        elif data_cb.startswith("view_"):
            parts = data_cb.split("_")
            idx = int(parts[-1])
            real_cat = "_".join(parts[1:-1])
            send_catalog_project(chat_id, real_cat, project_index=idx, message_id=msg_id, is_edit=True)

        elif data_cb.startswith("show5_"):
            # ... (код show5 без изменений) ...
            real_cat = data_cb[6:]
            projects = data.CATALOG[real_cat]["projects"]
            cat_title = data.CATALOG[real_cat]['title']

            try:
                bot.delete_message(chat_id, msg_id)
            except:
                pass
            if chat_id in user_show5_messages:
                for mid in user_show5_messages[chat_id]:
                    try:
                        bot.delete_message(chat_id, mid)
                    except:
                        pass
            user_show5_messages[chat_id] = []

            msg_ids = []
            msg = bot.send_message(chat_id, f"<b>Подборка 5 примеров ({cat_title}):</b>")
            msg_ids.append(msg.message_id)

            for i, project_urls in enumerate(projects[:5]):
                media_group_urls = [
                    types.InputMediaPhoto(media=url, caption=(f"<b>{cat_title} вариант {i + 1}</b>" if j == 0 else ""),
                                          parse_mode="HTML") for j, url in enumerate(project_urls)]
                try:
                    sent_msgs = bot.send_media_group(chat_id=chat_id, media=media_group_urls)
                    msg_ids.extend([m.message_id for m in sent_msgs])
                except Exception:
                    local_photos = [download_image(url, f"album_{real_cat}_{i}_{j}.jpg") for j, url in
                                    enumerate(project_urls)]
                    local_photos = [p for p in local_photos if p]
                    if local_photos:
                        media_group_files = [types.InputMediaPhoto(media=open(p, 'rb'), caption=(
                            f"<b>{cat_title} вариант {i + 1}</b>" if j == 0 else ""), parse_mode="HTML") for j, p in
                                             enumerate(local_photos)]
                        sent_msgs = bot.send_media_group(chat_id=chat_id, media=media_group_files)
                        msg_ids.extend([m.message_id for m in sent_msgs])
                        for m in media_group_files: m.media.close()
                        for p in local_photos:
                            try:
                                os.remove(p)
                            except:
                                pass
                btn_msg = bot.send_message(chat_id, f"Действия с вариантом {i + 1}:",
                                           reply_markup=core.get_show5_item_menu(real_cat, i))
                msg_ids.append(btn_msg.message_id)

            msg = bot.send_message(chat_id, "Действия с подборкой:", reply_markup=core.get_catalog_album_menu(real_cat))
            msg_ids.append(msg.message_id)
            user_show5_messages[chat_id] = msg_ids

        elif data_cb.startswith("fav_"):
            # ... (код fav_ без изменений) ...
            parts = data_cb.split("_")
            idx = int(parts[-1])
            real_cat = "_".join(parts[1:-1])
            project_urls = data.CATALOG[real_cat]["projects"][idx]

            user_favs = core.user_favorites.setdefault(chat_id, [])
            if project_urls[0] not in [p[0] for p in user_favs]:
                user_favs.append(project_urls)
                bot.answer_callback_query(call.id, "❤️ Проект добавлен в избранное!")
            else:
                bot.answer_callback_query(call.id, "Уже в избранном")

            if "Действия с вариантом" in call.message.text:
                variant_idx = int(call.message.text.split()[-1].replace(":", "")) - 1
                new_kb = types.InlineKeyboardMarkup().add(types.InlineKeyboardButton("💔 Убрать из избранного",
                                                                                     callback_data=f"unfav_{real_cat}_{variant_idx}"))
                bot.edit_message_reply_markup(chat_id, msg_id, reply_markup=new_kb)
            else:
                send_catalog_project(chat_id, real_cat, project_index=idx, message_id=msg_id, is_edit=True)

        elif data_cb.startswith("unfav_"):
            # ... (код unfav_ без изменений) ...
            parts = data_cb.split("_")
            idx = int(parts[-1])
            real_cat = "_".join(parts[1:-1])
            project_urls = data.CATALOG[real_cat]["projects"][idx]

            core.user_favorites[chat_id] = [p for p in core.user_favorites.get(chat_id, []) if p[0] != project_urls[0]]
            bot.answer_callback_query(call.id, "💔 Проект удален из избранного")

            if "Действия с вариантом" in call.message.text:
                variant_idx = int(call.message.text.split()[-1].replace(":", "")) - 1
                new_kb = types.InlineKeyboardMarkup().add(
                    types.InlineKeyboardButton("❤️ В избранное", callback_data=f"fav_{real_cat}_{variant_idx}"))
                bot.edit_message_reply_markup(chat_id, msg_id, reply_markup=new_kb)
            else:
                send_catalog_project(chat_id, real_cat, project_index=idx, message_id=msg_id, is_edit=True)

        elif data_cb == "favorites":
            # ... (код favorites без изменений) ...
            user_favs = core.user_favorites.get(chat_id, [])
            if not user_favs:
                try:
                    bot.edit_message_text("Ваш список избранного пуст.", chat_id, msg_id,
                                          reply_markup=core.get_favorites_empty_menu())
                except:
                    bot.send_message(chat_id, "Ваш список избранного пуст.",
                                     reply_markup=core.get_favorites_empty_menu())
                    try:
                        bot.delete_message(chat_id, msg_id)
                    except:
                        pass
            else:
                try:
                    bot.delete_message(chat_id, msg_id)
                except:
                    pass
                bot.send_message(chat_id, f"Ваше избранное ({len(user_favs)} проектов):")
                for idx, project_urls in enumerate(user_favs):
                    media_group_urls = [
                        types.InputMediaPhoto(media=url, caption=(f"Избранное #{idx + 1}" if j == 0 else ""),
                                              parse_mode="HTML") for j, url in enumerate(project_urls)]
                    try:
                        bot.send_media_group(chat_id=chat_id, media=media_group_urls)
                    except Exception:
                        local_photos = [download_image(url, f"fav_{idx}_{j}.jpg") for j, url in enumerate(project_urls)]
                        local_photos = [p for p in local_photos if p]
                        if local_photos:
                            media_group_files = [types.InputMediaPhoto(media=open(p, 'rb'), caption=(
                                f"Избранное #{idx + 1}" if j == 0 else ""), parse_mode="HTML") for j, p in
                                                 enumerate(local_photos)]
                            bot.send_media_group(chat_id=chat_id, media=media_group_files)
                            for m in media_group_files: m.media.close()
                            for p in local_photos:
                                try:
                                    os.remove(p)
                                except:
                                    pass
                    bot.send_message(chat_id, f"Проект #{idx + 1}",
                                     reply_markup=core.get_favorite_item_menu(project_urls, idx))
                bot.send_message(chat_id, "Управление:", reply_markup=core.get_favorites_empty_menu())

        elif data_cb.startswith("rm_fav_"):
            # ... (код rm_fav_ без изменений) ...
            idx = int(data_cb.rsplit("_", 1)[1])
            user_favs = core.user_favorites.get(chat_id, [])
            if 0 <= idx < len(user_favs):
                user_favs.pop(idx)
                bot.answer_callback_query(call.id, "Проект удален из избранного")
                try:
                    bot.delete_message(chat_id, msg_id)
                except:
                    pass
                if user_favs:
                    bot.send_message(chat_id, f"Ваше избранное ({len(user_favs)} проектов):")
                    for i, project_urls in enumerate(user_favs):
                        media_group_urls = [
                            types.InputMediaPhoto(media=url, caption=(f"Избранное #{i + 1}" if j == 0 else ""),
                                                  parse_mode="HTML") for j, url in enumerate(project_urls)]
                        try:
                            bot.send_media_group(chat_id=chat_id, media=media_group_urls)
                        except Exception:
                            local_photos = [download_image(url, f"fav_{i}_{j}.jpg") for j, url in
                                            enumerate(project_urls)]
                            local_photos = [p for p in local_photos if p]
                            if local_photos:
                                media_group_files = [types.InputMediaPhoto(media=open(p, 'rb'), caption=(
                                    f"Избранное #{i + 1}" if j == 0 else ""), parse_mode="HTML") for j, p in
                                                     enumerate(local_photos)]
                                bot.send_media_group(chat_id=chat_id, media=media_group_files)
                                for m in media_group_files: m.media.close()
                                for p in local_photos:
                                    try:
                                        os.remove(p)
                                    except:
                                        pass
                        bot.send_message(chat_id, f"Проект #{i + 1}",
                                         reply_markup=core.get_favorite_item_menu(project_urls, i))
                    bot.send_message(chat_id, "Управление:", reply_markup=core.get_favorites_empty_menu())
                else:
                    bot.send_message(chat_id, "Ваш список избранного пуст.",
                                     reply_markup=core.get_favorites_empty_menu())

        bot.answer_callback_query(call.id)
    except ApiTelegramException as e:
        if "message is not modified" not in str(e):
            logging.error(f"API Error: {e}")
            bot.answer_callback_query(call.id, "Ошибка обновления сообщения")
    except Exception as e:
        logging.error(f"Error: {e}")
        bot.answer_callback_query(call.id, "Произошла ошибка")


@bot.message_handler(func=lambda message: True, content_types=['text'])
def handle_text_fallback(message):
    bot.send_message(message.chat.id, "Пожалуйста, используйте кнопки меню или начните с /start",
                     reply_markup=core.get_main_menu())


if __name__ == "__main__":
    logging.info("Бот MaxArt запущен...")
    bot.infinity_polling(skip_pending=True)
