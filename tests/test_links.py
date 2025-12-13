import allure
import pytest
from pages.main_page import MainPage as MP
from data.data import URLS
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
class TestLinks:
    @allure.title("Проверка перехода на главную страницуу через логотип Самоката")
    def test_click_scooter_logo(self, driver):
        main_page = MP(driver)
        driver.get(URLS.MAIN_PAGE)
        main_page.click_scooter_logo()
        assert URLS.MAIN_PAGE in driver.current_url, "Не произошел переход на главную страницу по клику на логотип Самоката"

    @allure.title("Проверка перехода на страницу Яндекс.Дзен через логотип Яндекс")
    def test_click_yandex_logo(self, driver):
        main_page = MP(driver)
        driver.get(URLS.MAIN_PAGE)
        original_window = driver.current_window_handle
        main_page.click_yandex_logo()
        WebDriverWait(driver, 10).until(EC.number_of_windows_to_be(2))
        for window in driver.window_handles:
            if window != original_window:
                driver.switch_to.window(window)
                break
        WebDriverWait(driver, 10).until(EC.url_contains("dzen.ru"))
        assert "dzen.ru" in driver.current_url    
        