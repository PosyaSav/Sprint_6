import pytest
import allure
from data import Data
from pages.home_page import HomePage
from pages.order_page import OrderPage

@pytest.mark.parametrize('position, number', [['header', 0] , ['middle', 1]])

class TestOrderPageLogoScooter:

    @allure.title('Проверка позитивного сценария заказа самоката')
    @allure.description(Data.TEST_FILLING_ORDER)
    @allure.step("""
                Параметр position выбирает кнопку заказать: "header" - шапке страницы, "middle" - на странице
                Параметр number выбирает набор тестовых данных: 0 - первый набор, 1 - второй набор
                """)
    def test_click_logo_scooter(self, driver, position, number):
        home_page = HomePage(driver)
        order_page = OrderPage(driver)
        home_page.click_button_order(position)
        status_button_text = order_page.filling_order_form_check_status(*Data.FILLING_ORDER_DATA[number])
        expected_text = 'Посмотреть статус'
        assert status_button_text == expected_text
