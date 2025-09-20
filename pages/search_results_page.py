import allure
from selenium.common import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from base.base_class import Base


class SearchResultsPage(Base):
    pass

    # Locators
    SEARCH_RESULTS_LINKS = "//span[@class='V9tjod']//a"
    SEARCH_RESULTS_TABLE = "//table[@class='jmjoTe wHYlTd']"
    SEARCH_RESULT_LINK_IN_TABLE = "//table[@class='jmjoTe wHYlTd']//td//a"

    # Getters
    def get_search_results_links(self):
        try:
            return WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located((By.XPATH, self.SEARCH_RESULTS_LINKS)))
        except TimeoutException:
            raise Exception(f"Элемент {self.SEARCH_RESULTS_LINKS} не найден в течение 10 секунд")

    def get_search_results_table(self):
        try:
            return WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located((By.XPATH, self.SEARCH_RESULTS_TABLE)))
        except TimeoutException:
            raise Exception(f"Элемент {self.SEARCH_RESULTS_TABLE} не найден в течение 10 секунд")

    def get_search_result_in_table(self):
        try:
            return WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located((By.XPATH, self.SEARCH_RESULT_LINK_IN_TABLE)))
        except TimeoutException:
            raise Exception(f"Элемент {self.SEARCH_RESULT_LINK_IN_TABLE} не найден в течение 10 секунд")

    # Methods
    # проверка наличия ссылки на sovcombank.ru хотя бы в одном из результатов выдачи
    def should_be_link_sovcombank_in_search_results_links(self):
        with allure.step("should_be_link_sovcombank_in_search_results_links"):
            search_results_links = WebDriverWait(self.driver, 40).until(EC.presence_of_all_elements_located((By.XPATH, self.SEARCH_RESULTS_LINKS)))
            assert any('sovcombank.ru' in link.get_attribute('href') for link in search_results_links), 'В поисковой выдаче нет результатов, ведущих на sovcombank.ru!'

    # проверка наличия таблицы c ссылками на sovcombank.ru
    def should_be_search_results_table(self):
        with allure.step("should_be_search_results_table"):
            assert self.verify_element_present(
                self.get_search_results_table), 'Таблица с выдачей отсутствует на странице!'

    # проверка наличия ссылки на sovcombank.ru в первых 5 строках таблицы
    def should_be_search_result_link_in_table(self):
        with allure.step("should_be_search_result_link_in_table"):
            result_links = self.driver.find_elements(By.XPATH, self.SEARCH_RESULT_LINK_IN_TABLE)
            first_five_results = result_links[:5]
            assert all('sovcombank.ru' in link.get_attribute('href') for link in first_five_results), 'Не все результаты выдачи в таблице содержат "sovcombank.ru"'