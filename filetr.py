import json
import os
import re
from my_trans_pack import mod_gtrans4, mod_gtrans3, mod_deeptr
import asyncio

async def main():
    # Читання конфігураційного файлу
    try:
        with open("config.json", "r", encoding="utf-8") as f:
            config = json.load(f)
    except FileNotFoundError:
        print("Помилка: Файл config.json не знайдено.")
        return

    file_name = config.get("file_name")
    target_lang = config.get("target_language")
    module_name = config.get("module")
    output = config.get("output")
    max_sentences = config.get("max_sentences")

    # Перевірка наявності файлу з текстом
    if not os.path.exists(file_name):
        print(f"Помилка: Файл {file_name} не знайдено.")
        return

    with open(file_name, "r", encoding="utf-8") as f:
        text = f.read()

    # Статистика файлу
    size = os.path.getsize(file_name)
    chars = len(text)
    # Розбиваємо на речення
    sentences = [s.strip() for s in re.split(r'(?<=[.!?»])\s+', text) if s.strip()]
    num_sentences = len(sentences)
    
    # Визначаємо мову оригіналу залежно від обраного модуля
    if module_name == "gtrans4":
        lang_orig = await mod_gtrans4.LangDetect(text, "lang")
    elif module_name == "gtrans3":
        lang_orig = mod_gtrans3.LangDetect(text, "lang")
    else:
        lang_orig = mod_deeptr.LangDetect(text, "lang")

    # Виводимо статистику на екран
    print(f"Файл: {file_name}")
    print(f"Розмір: {size} байт")
    print(f"Символів: {chars}")
    print(f"Речень: {num_sentences}")
    print(f"Мова тексту: {lang_orig}")
    print("-" * 40)

    # Відбираємо вказану кількість речень для перекладу
    text_to_translate = " ".join(sentences[:max_sentences])

    # Виконуємо переклад залежно від обраного модуля
    if module_name == "gtrans4":
        translated = await mod_gtrans4.TransLate(text_to_translate, "auto", target_lang)
    elif module_name == "gtrans3":
        translated = mod_gtrans3.TransLate(text_to_translate, "auto", target_lang)
    else:
        translated = mod_deeptr.TransLate(text_to_translate, "auto", target_lang)

    # Вивід результатів
    if output == "screen":
        print(f"Мова перекладу: {target_lang}")
        print(f"Використаний модуль: {module_name}")
        print(f"Переклад:\n{translated}")
    elif output == "file":
        name, ext = os.path.splitext(file_name)
        new_file_name = f"{name}_{target_lang}{ext}"
        try:
            with open(new_file_name, "w", encoding="utf-8") as f:
                f.write(translated)
            print("Ok")
        except Exception as e:
            print(f"Помилка запису в файл: {e}")

if __name__ == "__main__":
    asyncio.run(main())