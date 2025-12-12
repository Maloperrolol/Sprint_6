import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

# Базовый класс страницы
class BasePage:
    def __init__(self, driver):
        self.driver = driver

    @allure.step("Переход на страницу")
    def go_to_url(self, url):
        self.driver.get(url)

    @allure.step("Поиск и ожидание элемента")
    def find_and_wait(self, locator):
        return WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(locator))
    
    @allure.step("Клик по элементу")
    def click(self, locator):
        self.find_and_wait(locator).click()

    @allure.step("Ожидание появления элемента")
    def wait_for_element(self, locator, timeout=10):
        return WebDriverWait(self.driver, 10).until(EC.presence_of_all_elements_located(locator))
    
    @allure.step("Ввод текста в поле")
    def enter_text(self, locator, text):
        self.find_and_wait(locator).send_keys(text)

    @allure.step("Получение текста элемента")
    def get_text(self, locator):
        return self.find_and_wait(locator).text
    
    @allure.step("Скролл к элементу")
    def scroll_to_element(self, locator):
        element = self.find_and_wait(locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)
