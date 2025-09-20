import allure
from selenium.common import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver import Keys

from base.base_class import Base


class SearchPage(Base):
    pass

    # Locators
    SEARCH_FIELD = "//textarea[@id='APjFqb']"
    AUTOCOMPLETE_PREDICTION_TABLE = "//li[@data-attrid='AutocompletePrediction']/parent::ul"
    AUTOCOMPLETE_PREDICTION = "//ul/li[@data-attrid='AutocompletePrediction']"
    SEARCH_IN_GOOGLE_BUTTON = "(//input[@role='button' and @name='btnK'])[1]"

    # Getters
    def get_search_field(self):
        try:
            return WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable((By.XPATH, self.SEARCH_FIELD)))
        except TimeoutException:
            raise Exception(f"Поле поиска {self.SEARCH_FIELD} не найдено в течение 10 секунд")

    def get_autocomplete_prediction_table(self):
        try:
            return WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located((By.XPATH, self.AUTOCOMPLETE_PREDICTION_TABLE)))
        except TimeoutException:
            raise Exception(f"Таблица с подсказками {self.AUTOCOMPLETE_PREDICTION_TABLE} не найдена в течение 10 секунд")

    def get_search_in_google_button(self):
        try:
            return WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable((By.XPATH, self.SEARCH_IN_GOOGLE_BUTTON)))
        except TimeoutException:
            raise Exception(f"Кнопка 'Поиск в Google' {self.SEARCH_IN_GOOGLE_BUTTON} не найдена в течение 10 секунд")

    # Actions
    # вставляем поисковый запрос в поле поиска
    def input_data_in_search_field(self, search_query):
        with allure.step("input_data_in_search_field"):
            self.get_search_field().send_keys(search_query)

    # клик по кнопке "Поиск в Google
    def click_search_in_google_button(self):
        with allure.step("click_search_in_google_button"):
            self.get_search_in_google_button().click()

    # Methods
    # проверка наличия поле поиска
    def should_be_search_field(self):
        with allure.step("should_be_search_field"):
            assert self.verify_element_present(self.get_search_field), 'Поле поиска не представлено на странице!'

    # проверка наличия таблицы с подсказками
    def should_be_autocomplete_prediction_table(self):
        with allure.step("should_be_autocomplete_prediction_table"):
            assert self.verify_element_present(self.get_autocomplete_prediction_table), 'Таблицы с подсказками для поиска нет на странице!'

    # проверка, что слово есть в вариантах подсказок
    def should_be_search_query_in_autocomplete_prediction_table(self, search_query):
        with allure.step("should_be_search_query_in_autocomplete_prediction_table"):
            autocomplete_prediction_results = self.driver.find_elements(By.XPATH, self.AUTOCOMPLETE_PREDICTION)
            for autocomplete_prediction_result in autocomplete_prediction_results:
                assert search_query.lower() in autocomplete_prediction_result.text.lower(), 'Введенного слова нет в подсказке в таблице!'

    # клик ENTER
    def press_enter(self):
        with allure.step("press_enter"):
            self.get_search_field().send_keys(Keys.RETURN)

