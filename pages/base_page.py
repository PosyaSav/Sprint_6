from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
import time

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.delay = 10

    # ВЫДЕЛИТЬ ЭЛЕМЕНТ
    def select_element_by_text(self, locator, text):
        elm = self.find_element_with_wait(locator)
        elm.click()
        elm.send_keys(text)
        time.sleep(0.5)  # Ожидание появления вариантов
        elm.send_keys(Keys.ARROW_DOWN)
        time.sleep(0.2)
        elm.send_keys(Keys.ENTER)

    # НАЙТИ ЭЛЕМЕНТ
    def find_element_with_wait(self, locator):
        WebDriverWait(self.driver, self.delay).until(EC.visibility_of_element_located(locator))
        return self.driver.find_element(*locator)

    # КЛИКНУТЬ ПО ЭЛЕМЕНТУ
    def click_element_with_wait(self, locator):
        WebDriverWait(self.driver, self.delay).until(EC.element_to_be_clickable(locator))
        self.driver.find_element(*locator).click()

    # ОТОБРАЖЕНИЕ ТЕКСТА ЛОКАТОРА
    def text_present(self, locator, text):
        WebDriverWait(self.driver, self.delay).until(EC.text_to_be_present_in_element(locator, text))

    # ПРОВЕРКА ТЕКУЩЕГО URL
    def check_url(self, url):
        WebDriverWait(self.driver, self.delay).until(EC.url_to_be(url))
        return self.driver.current_url

    # ПРОКРУТКА СТРАНИЦЫ ДО НУЖНОГО ЭЛЕМЕНТА
    def scroll_page_until_find_element(self, locator):
        element = self.driver.find_element(*locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element) 

    # ПЕРЕКЛЮЧЕНИЕ НА НОВОЕ ОКНО
    def switch_to_new_window(self):        
        windows = self.driver.window_handles
        self.driver.switch_to.window(windows[-1])
        return self
