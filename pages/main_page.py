from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators as MPL
from locators.order_page_locators import OrderPageLocators as OPL
import allure


# Page Object главной страницы
class MainPage(BasePage):

    @allure.step("Нажатие кнопки 'Заказать' в шапке страницы")
    def click_order_button_top(self):
        self.click(MPL.ORDER_BUTTON_TOP)

    @allure.step("Нажатие кнопки 'Заказать' внизу страницы")
    def click_order_button_bottom(self):
        self.scroll_to_locator(MPL.ORDER_BUTTON_BOTTOM)
        self.click(MPL.ORDER_BUTTON_BOTTOM)

    @allure.step("Клик по вопросу №{index}")
    def click_question(self, index):
        questions = [
            MPL.QUESTION_1, MPL.QUESTION_2, MPL.QUESTION_3, MPL.QUESTION_4,
            MPL.QUESTION_5, MPL.QUESTION_6, MPL.QUESTION_7, MPL.QUESTION_8
        ]
        self.scroll_to_locator(questions[index])
        self.click(questions[index])

    @allure.step("Получение текста ответа на вопрос №{index}")
    def get_answer_text(self, index):
        answers = [
            MPL.ANSWER_1, MPL.ANSWER_2, MPL.ANSWER_3, MPL.ANSWER_4,
            MPL.ANSWER_5, MPL.ANSWER_6, MPL.ANSWER_7, MPL.ANSWER_8
        ]
        return self.get_text(answers[index])

    @allure.step("Клик по логотипу 'Самокат'")
    def click_scooter_logo(self):
        self.click(OPL.SCOOTER_LOGO)

    @allure.step("Клик по логотипу 'Яндекс'")
    def click_yandex_logo(self):
        self.click(OPL.YANDEX_LOGO)

    @allure.step("Принятие cookies")
    def accept_cookies(self):
        try:
            self.click(MPL.COOKIES_BUTTON)
        except Exception:
            pass