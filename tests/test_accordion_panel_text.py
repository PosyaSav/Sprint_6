import allure
import pytest
from data import Data
from pages.home_page import HomePage

@pytest.mark.parametrize('number', [0, 1, 2, 3, 4, 5, 6, 7])

class TestHomePageAccordionPanel:

    @allure.title('Проверка нажатия на стрелочку выпадающего списка в разделе «Вопросы о важном»')
    @allure.description(Data.TEST_CLICK_ACCORDION_ITEM)
    @allure.step('Параметр number выбирает соответсвующую кнопку стрелочки: 0-7 соответсвует 1-8 стрелочке')    
    def test_home_page_click_accordion_item_get_correct_text(self, driver, number):
        home_page = HomePage(driver)
        text_in_accordion_panel = home_page.get_text_accordion_panel(number)
        expected_text = home_page.get_expected_text_according_panel(number)
        assert text_in_accordion_panel == expected_text
