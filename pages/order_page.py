from locators.order_page_locators import OrderPageLocators
from pages.base_page import BasePage
from urls import Urls

class OrderPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    # ЗАПОЛНИТЬ ФОРМУ ЗАКАЗА
    def filling_order_form_check_status(self, first_name, last_name, address, metro, phone, date, number=0, color=0):
        self.find_element_with_wait(OrderPageLocators.INPUT_FIELD_FIRST_NAME).send_keys(first_name)
        self.find_element_with_wait(OrderPageLocators.INPUT_FIELD_LAST_NAME).send_keys(last_name)
        self.find_element_with_wait(OrderPageLocators.INPUT_FIELD_ADDRESS).send_keys(address)
        self.select_metro_station(metro)
        self.find_element_with_wait(OrderPageLocators.INPUT_FIELD_PHONE).send_keys(phone)
        self.click_element_with_wait(OrderPageLocators.BUTTON_NEXT)
        self.select_date(date)
        self.click_element_with_wait(OrderPageLocators.RENTAL_PERIOD)
        self.scroll_page_until_find_element(OrderPageLocators.period(number))
        self.click_element_with_wait(OrderPageLocators.period(number))
        self.click_element_with_wait(OrderPageLocators.scooter_color(color))        
        self.click_element_with_wait(OrderPageLocators.BUTTON_ORDER)
        self.click_element_with_wait(OrderPageLocators.BUTTON_YES)
        elm = self.find_element_with_wait(OrderPageLocators.BUTTON_STATUS)
        return elm.text

    # НАЖАТЬ ЛОГО САМОКАТА, ПРОВЕРИТЬ ЧТО ПЕРЕКИНУЛО НА ГЛАВНУЮ
    def click_logo_scooter(self):
        self.click_element_with_wait(OrderPageLocators.LOGO_SCOOTER)

    # ПРОВЕРИТЬ URL СТРАНИЦЫ ГЛАВНОЙ
    def check_url_to_be_home_page_url(self):
        return self.check_url(Urls.HOME_URL)

    def select_metro_station(self, text):
        elm1 = self.find_element_with_wait(OrderPageLocators.INPUT_FIELD_METRO)
        elm1.click()
        elm1.send_keys(text)
        elm2 = self.find_element_with_wait(OrderPageLocators.metro_station(text))
        elm2.click()

    def select_date(self, text):
        elm1 = self.find_element_with_wait(OrderPageLocators.INPUT_FIELD_DATE)
        elm1.click()
        elm1.send_keys(text)
        elm2 = self.find_element_with_wait(OrderPageLocators.date(text))
        elm2.click()
