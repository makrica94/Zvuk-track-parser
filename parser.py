import requests
import pyperclip
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.firefox import GeckoDriverManager
from urllib.parse import urljoin
import time

def parse_zvuk_track_links_dynamic(url):
    """Извлекает URL-адреса треков Zvuk, используя Selenium для динамической загрузки."""

    track_links = []
    base_url = "https://zvuk.com"

    # Настройка браузера в невидимом режиме (headless)
    options = Options()
    options.add_argument("--headless")
    options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/100.0.4896.127 Safari/537.36")

    driver = None

    try:
        print("⌛ Запуск браузера и ожидание контента...")

        # Автоматическая загрузка geckodriver и инициализация
        service = FirefoxService(GeckoDriverManager().install())
        driver = webdriver.Firefox(service=service, options=options)
        driver.get(url)

        # Ожидание появления контейнера трека с уникальным атрибутом
        wait = WebDriverWait(driver, 20)
        wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "div.ContentItem_wrapper__dQusH[data-entity-id]"))
        )

        # Получение HTML-кода после загрузки JavaScript
        soup = BeautifulSoup(driver.page_source, 'html.parser')

    except Exception as e:
        print(f"❌ Критическая ошибка при парсинге страницы: {e}")
        return []

    finally:
        # Важно: всегда закрывать браузер
        if driver:
            driver.quit()
            print("✅ Браузер закрыт.")

    # Поиск всех контейнеров треков и извлечение ID
    track_containers = soup.find_all('div',
                                     class_='ContentItem_wrapper__dQusH',
                                     attrs={'data-entity-id': True})

    if track_containers:
        for container in track_containers:
            track_id = container.get('data-entity-id')
            if track_id:
                track_links.append(f"{base_url}/track/{track_id}")

    return sorted(list(set(track_links)))

# --- Главная функция и запуск ---

def main():
    """Главная функция для взаимодействия с пользователем и вывода результатов."""

    print("\n--- Zvuk Track Link Grabber (v2.0) ---")

    user_url = input("Пожалуйста, введите полный URL страницы Zvuk (плейлист, альбом): ")

    if not user_url:
        print("⚠️ Ввод ссылки отменен. Завершение работы.")
        return

    links = parse_zvuk_track_links_dynamic(user_url)

    if links:
        formatted_links_string = 'zvuk-grabber ' + ' '.join(links)

        # Попытка копирования в буфер
        try:
            pyperclip.copy(formatted_links_string)
            print("\n✅ УСПЕХ! Найдено {} ссылок.".format(len(links)))
            print("---")
            print("📋 **Строка с командой СКОПИРОВАНА в буфер обмена!**")
            print("---")

        except pyperclip.PyperclipException:
            print("\n✅ УСПЕХ! Найдено {} ссылок.".format(len(links)))
            print("---")
            print("⚠️ **Автоматическое копирование не удалось.** Установите 'xclip' или 'xsel'.")

        # Вывод полной команды для ручного копирования
        print("\n**Полная команда для ручного копирования (CTRL+C):**")
        print(formatted_links_string)
        print("\nСписок ссылок (для проверки):")
        for link in links:
            print(f"- {link}")

    else:
        print(f"\n⚠️ Ссылки не найдены на странице {user_url} или произошла ошибка.")

if __name__ == "__main__":
    main()
