import allure
import pytest
from data.data import URLS, USERS
from pages.order_page import OrderPage as OP
from pages.main_page import MainPage as MP  
from locators.main_page_locators import MainPageLocators as MPL

class TestOrder:
    @allure.title("Проверка оформления заказа через кнопку 'Заказать' в шапке")
    @allure.description("Проверка успешного оформления заказа через кнопку 'Заказать' в шапке главной страницы.")
    @pytest.mark.parametrize("entry_point, user", [
        ("top", USERS.user_1),
        ("bottom", USERS.user_2),
    ])
    def test_order_flow(self, driver, entry_point, user):
        main_page = MP(driver)
        order_page = OP(driver) 

        main_page.go_to_url(URLS.MAIN_PAGE)

        if entry_point == "top":
            main_page.accept_cookies()
            main_page.click_order_button_top()
            order_page.fill_order_form_and_submit(user)
        else:
            main_page.accept_cookies()
            main_page.click_order_button_bottom()
            order_page.fill_order_form_and_submit_bottom(user)

        assert order_page.is_order_completed(), "Заказ не был оформлен успешно."
