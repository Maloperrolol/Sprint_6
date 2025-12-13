import allure
import pytest
from data.data import URLS, FAQ_ANSWERS
from pages.main_page import MainPage as MP  

# Тесты для раздела "Вопросы о важном" на главной странице
class TestFAQ:
    @allure.title("Проверка раздела 'Вопросы о важном' на главной странице")
    @allure.description("Проверка, что при клике на вопрос отображается правильный ответ.")
    @pytest.mark.parametrize("index, expected_text", list(enumerate(FAQ_ANSWERS)))
    def test_faq_answers(self, driver, index, expected_text):
        page = MP(driver)
        page.go_to_url(URLS.MAIN_PAGE)
        page.click_question(index)
        answer = page.get_answer_text(index)
        assert expected_text in answer, f"Ответ на вопрос {index + 1} не соответствует ожидаемому."

        