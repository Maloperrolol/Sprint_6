import allure   
from locators.order_page_locators import OrderPageLocators as OPL
from pages.base_page import BasePage as BP
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Класс страницы заказа наследует базовый класс страницы
class OrderPage(BP):
    @allure.step("Заполнить поле 'Имя'")
    def set_name(self, name):
        self.enter_text(OPL.NAME_FIELD, name)

    @allure.step("Заполнить поле 'Фамилия'")
    def set_surname(self, surname):
        self.enter_text(OPL.SURNAME_FIELD, surname)

    @allure.step("Заполнить поле 'Адрес'")
    def set_address(self, address):
        self.enter_text(OPL.ADDRESS_FIELD, address)

    @allure.step("Выбрать станцию метро")
    def set_metro_station(self, station_name):
        self.click(OPL.METRO_FIELD)
        self.enter_text(OPL.METRO_FIELD, station_name)
        self.click(OPL.METRO_STATION_1)
        

    @allure.step("Заполнить поле 'Телефон'")
    def set_phone(self, phone):
        self.click(OPL.PHONE_FIELD)
        self.enter_text(OPL.PHONE_FIELD, phone)

    @allure.step("Нажать кнопку 'Далее'")
    def click_next_button(self):
        self.click(OPL.NEXT_BUTTON)

    @allure.step("Заполнить поле 'Когда привезти самокат'")
    def set_date(self, date):
        self.enter_text(OPL.DATE_FIELD, date)
        self.click(OPL.SELECTED_DATE)

    @allure.step("Выбрать срок аренды")
    def set_rental_period(self, period):
        self.click(OPL.RENTAL_PERIOD_FIELD)
        self.click(OPL.RENTAL_PERIOD_1)

    @allure.step("Выбрать цвет самоката 'черный жемчуг'")
    def choose_black_color(self):
        self.click(OPL.BLACK_CHECK_BOX)

    @allure.step("Выбрать цвет самоката 'серая безысходность'")
    def choose_grey_color(self):
        self.click(OPL.GREY_CHECK_BOX)

    @allure.step("Заполнить поле 'Комментарий для курьера'")
    def set_comment(self, comment):
        self.enter_text(OPL.COMMENT_FIELD, comment)

    @allure.step("Нажать кнопку 'Заказать'")
    def click_order_button(self):
        self.click(OPL.ORDER_BUTTON)

    @allure.step("Подтвердить заказ")
    def confirm_order(self):
        self.click(OPL.CONFIRM_ORDER_BUTTON)

    @allure.step("Проверка что заказ оформлен")
    def is_order_completed(self):
        return self.find_and_wait(OPL.ORDER_COMPLETED).is_displayed()

    @allure.step("Заполнение формы и заказ самоката с шапки страницы")
    def fill_order_form_and_submit(self, user_data):
        self.set_name(user_data["name"])
        self.set_surname(user_data["surname"])
        self.set_address(user_data["address"])
        self.set_metro_station(user_data["metro_station"])
        self.set_phone(user_data["phone"])
        self.click_next_button()
        self.set_date(user_data["date"])
        self.set_rental_period(user_data["rental_period"])
        if user_data["color"] == "black":
            self.choose_black_color()
        elif user_data["color"] == "grey":
            self.choose_grey_color()
        self.set_comment(user_data["comment"])
        self.click_order_button()
        self.confirm_order()

    @allure.step("Заполнение формы и заказ самоката внизу страницы")
    def fill_order_form_and_submit_bottom(self, user_data):
        self.fill_order_form_and_submit(user_data)  # логика одинаковая

    @allure.step("Клик по логотипу 'Самокат'")
    def click_scooter_logo(self):
        self.click(OPL.SCOOTER_LOGO)

    @allure.step("Клик по логотипу 'Яндекс'")
    def click_yandex_logo(self):
        self.click(OPL.YANDEX_LOGO)