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
TOKEN = "7235350097:AAEbiFv6bhCq5ymsAqfDBUCftG4xH1poHXk"
MAIN_ADMIN_ID = 123456789  # Замените на ваш ID

bot = TeleBot(TOKEN, parse_mode="HTML")

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')

authorized_admins = {}

TEMP_DIR = "temp_photos"
if not os.path.exists(TEMP_DIR):
    os.makedirs(TEMP_DIR)


def download_image(url, filename):
    try:
        response = requests.get(url, stream=True, timeout=30)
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

    if message_id:
        try:
            with open(core.LOGO_PATH, 'rb') as photo:
                bot.edit_message_media(
                    chat_id=chat_id,
                    message_id=message_id,
                    media=types.InputMediaPhoto(media=photo, caption=data.WELCOME_TEXT, parse_mode="HTML"),
                    reply_markup=keyboard
                )
            return
        except ApiTelegramException as e:
            if "message is not modified" in str(e):
                return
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


def send_catalog_item(chat_id, cat_id, index, message_id=None, is_edit=False):
    if cat_id.startswith("cat_"):
        cat_id = cat_id[4:]

    if cat_id not in data.CATALOG:
        logging.error(f"Категория {cat_id} не найдена в CATALOG!")
        return

    cat_data = data.CATALOG[cat_id]
    photo_url = cat_data["photos"][index]
    caption = f"<b>{cat_data['title']}</b>\nФото {index + 1} из {len(cat_data['photos'])}"

    user_favs = core.user_favorites.get(chat_id, [])
    is_fav = photo_url in user_favs
    keyboard = core.get_catalog_view_menu(cat_id, index, photo_url, is_fav)

    try:
        if is_edit and message_id:
            bot.edit_message_media(chat_id=chat_id, message_id=message_id,
                                   media=types.InputMediaPhoto(media=photo_url, caption=caption, parse_mode="HTML"),
                                   reply_markup=keyboard)
        else:
            bot.send_photo(chat_id=chat_id, photo=photo_url, caption=caption, reply_markup=keyboard, parse_mode="HTML")
        return
    except ApiTelegramException as e:
        if "message is not modified" in str(e):
            return
        logging.warning(f"Не удалось отправить фото по URL, пробуем скачать: {e}")

    local_path = download_image(photo_url, f"{cat_id}_{index}.jpg")
    if local_path and os.path.exists(local_path):
        try:
            with open(local_path, 'rb') as photo_file:
                if is_edit and message_id:
                    bot.edit_message_media(chat_id=chat_id, message_id=message_id,
                                           media=types.InputMediaPhoto(media=photo_file, caption=caption,
                                                                       parse_mode="HTML"), reply_markup=keyboard)
                else:
                    bot.send_photo(chat_id=chat_id, photo=photo_file, caption=caption, reply_markup=keyboard,
                                   parse_mode="HTML")
        except Exception as e:
            logging.error(f"Ошибка отправки локального файла: {e}")
        finally:
            try:
                os.remove(local_path)
            except:
                pass
    else:
        bot.send_message(chat_id, f"Не удалось загрузить фото.\n\n{caption}", reply_markup=keyboard)


@bot.message_handler(commands=['start', 'menu'])
def cmd_start(message):
    send_main_menu(message.chat.id)


# --- АДМИНКА ---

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
    for i, req in enumerate(core.all_requests, 1):
        text = (
            f"<b>Заявка #{i}</b>\n"
            f"👤 Имя: {req['name']}\n"
            f"📞 Телефон: {req['phone']}\n"
            f"🆔 ID: <code>{req['user_id']}</code>\n"
            f"🔗 Username: {req['username']}\n"
            f"🕒 Время: {req['time']}"
        )
        bot.send_message(chat_id, text)


# --- ЗАЯВКА ---

@bot.message_handler(content_types=['contact'])
def handle_contact(message):
    if message.contact is not None:
        phone = message.contact.phone_number
        first_name = message.contact.first_name
        user_id = message.from_user.id
        username = f"@{message.from_user.username}" if message.from_user.username else "нет username"

        now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")

        request_data = {
            "name": first_name,
            "phone": phone,
            "user_id": user_id,
            "username": username,
            "time": now
        }
        core.all_requests.append(request_data)

        bot.send_message(
            message.chat.id,
            data.REQUEST_SUCCESS,
            reply_markup=types.ReplyKeyboardRemove()
        )
        send_main_menu(message.chat.id)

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


# --- ОСТАЛЬНОЕ ---

@bot.callback_query_handler(func=lambda call: True)
def handle_callback(call):
    chat_id = call.message.chat.id
    msg_id = call.message.message_id
    data_cb = call.data

    try:
        if data_cb == "main_menu":
            send_main_menu(chat_id, msg_id)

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
            bot.edit_message_text(f"<b>Ответ:</b>\n\n{data.FAQ_ANSWERS[data_cb]}", chat_id, msg_id,
                                  reply_markup=core.get_faq_answer_menu())

        elif data_cb == "request_measure":
            try:
                bot.delete_message(chat_id, msg_id)
            except:
                pass
            bot.send_message(chat_id, data.REQUEST_TEXT, reply_markup=core.get_request_phone_menu())
            bot.send_message(chat_id, "Или вернитесь в меню:", reply_markup=core.get_cancel_request_menu())

        elif data_cb.startswith("cat_"):
            real_cat = data_cb[4:]
            send_catalog_item(chat_id, real_cat, index=0, message_id=msg_id, is_edit=True)

        elif data_cb.startswith("view_"):
            parts = data_cb.split("_")
            idx = int(parts[-1])
            real_cat = "_".join(parts[1:-1])
            send_catalog_item(chat_id, real_cat, index=idx, message_id=msg_id, is_edit=True)

        elif data_cb.startswith("show5_"):
            real_cat = data_cb[6:]
            photos = data.CATALOG[real_cat]["photos"][:5]
            local_photos = []
            for i, url in enumerate(photos):
                local_path = download_image(url, f"album_{real_cat}_{i}.jpg")
                if local_path: local_photos.append(local_path)
            if local_photos:
                media_group = [types.InputMediaPhoto(media=open(p, 'rb')) for p in local_photos]
                bot.send_media_group(chat_id=chat_id, media=media_group)
                for media in media_group: media.media.close()
                for p in local_photos:
                    try:
                        os.remove(p)
                    except:
                        pass
                bot.send_message(chat_id, "Действия с подборкой:", reply_markup=core.get_catalog_album_menu(real_cat))
            else:
                bot.send_message(chat_id, "Не удалось загрузить примеры. Попробуйте позже.")
            try:
                bot.delete_message(chat_id, msg_id)
            except:
                pass

        elif data_cb.startswith("fav_"):
            parts = data_cb.split("_")
            idx = int(parts[-1])
            real_cat = "_".join(parts[1:-1])
            photo_url = data.CATALOG[real_cat]["photos"][idx]
            user_favs = core.user_favorites.setdefault(chat_id, [])
            if photo_url not in user_favs:
                user_favs.append(photo_url)
                bot.answer_callback_query(call.id, "❤️ Добавлено в избранное!")
            else:
                bot.answer_callback_query(call.id, "Уже в избранном")
            send_catalog_item(chat_id, real_cat, index=idx, message_id=msg_id, is_edit=True)

        elif data_cb.startswith("unfav_"):
            parts = data_cb.split("_")
            idx = int(parts[-1])
            real_cat = "_".join(parts[1:-1])
            photo_url = data.CATALOG[real_cat]["photos"][idx]
            user_favs = core.user_favorites.get(chat_id, [])
            if photo_url in user_favs:
                user_favs.remove(photo_url)
                bot.answer_callback_query(call.id, "💔 Удалено из избранного")
            send_catalog_item(chat_id, real_cat, index=idx, message_id=msg_id, is_edit=True)

        elif data_cb == "favorites":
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
                bot.send_message(chat_id, f"Ваше избранное ({len(user_favs)} шт.):")
                for idx, photo_url in enumerate(user_favs):
                    try:
                        bot.send_photo(chat_id=chat_id, photo=photo_url,
                                       reply_markup=core.get_favorite_item_menu(photo_url, idx))
                    except ApiTelegramException:
                        local_path = download_image(photo_url, f"fav_{idx}.jpg")
                        if local_path:
                            with open(local_path, 'rb') as f:
                                bot.send_photo(chat_id=chat_id, photo=f,
                                               reply_markup=core.get_favorite_item_menu(photo_url, idx))
                            try:
                                os.remove(local_path)
                            except:
                                pass
                bot.send_message(chat_id, "Управление:", reply_markup=core.get_favorites_empty_menu())

        elif data_cb.startswith("rm_fav_"):
            idx = int(data_cb.rsplit("_", 1)[1])
            user_favs = core.user_favorites.get(chat_id, [])
            if 0 <= idx < len(user_favs):
                user_favs.pop(idx)
                bot.answer_callback_query(call.id, "Удалено из избранного")
                try:
                    bot.delete_message(chat_id, msg_id)
                except:
                    pass
                if user_favs:
                    bot.send_message(chat_id, f"Ваше избранное ({len(user_favs)} шт.):")
                    for i, p_url in enumerate(user_favs):
                        try:
                            bot.send_photo(chat_id=chat_id, photo=p_url,
                                           reply_markup=core.get_favorite_item_menu(p_url, i))
                        except ApiTelegramException:
                            local_path = download_image(p_url, f"fav_{i}.jpg")
                            if local_path:
                                with open(local_path, 'rb') as f:
                                    bot.send_photo(chat_id=chat_id, photo=f,
                                                   reply_markup=core.get_favorite_item_menu(p_url, i))
                                try:
                                    os.remove(local_path)
                                except:
                                    pass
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


if __name__ == "__main__":
    logging.info("Бот MaxArt запущен...")
    bot.infinity_polling(skip_pending=True)