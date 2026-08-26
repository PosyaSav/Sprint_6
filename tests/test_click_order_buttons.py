import allure
import pytest
from data import Data
from pages.home_page import HomePage
from urls import Urls

@pytest.mark.parametrize('position', ['header', 'middle'])

class TestHomePageOrderButton:

    @allure.title('Проверка нажатия кнопки «Заказать», на странице две кнопки заказа.')
    @allure.description(Data.TEST_CLICK_ORDER)
    @allure.step('Параметр position выбирает кнопку заказать: "header" - шапке страницы, "middle" - на странице')
    def test_click_order_button(self, driver, position):
        home_page = HomePage(driver)
        home_page.click_button_order(position)

        assert home_page.check_url_to_be_order_url() == Urls.ORDER_URL
