import allure

from pages.search_page import SearchPage
from pages.search_results_page import SearchResultsPage


@allure.description("Search in Google by search button")
def test_google_search_by_search_button(driver, base_url, search_query):
    search_page = SearchPage(driver)
    search_page.open_page(base_url)
    search_page.should_be_search_field()
    search_page.input_data_in_search_field(search_query)
    search_page.should_be_autocomplete_prediction_table()
    search_page.should_be_search_query_in_autocomplete_prediction_table(search_query)
    search_page.click_search_in_google_button()

    search_results_page = SearchResultsPage(driver)
    search_results_page.should_be_link_sovcombank_in_search_results_links()
    search_results_page.should_be_search_results_table()
    search_results_page.should_be_search_result_link_in_table()


@allure.description("Search in Google by press enter")
def test_google_search_by_press_enter(driver, base_url, search_query):
    search_page = SearchPage(driver)
    search_page.open_page(base_url)
    search_page.should_be_search_field()
    search_page.input_data_in_search_field(search_query)
    search_page.should_be_autocomplete_prediction_table()
    search_page.should_be_search_query_in_autocomplete_prediction_table(search_query)
    search_page.press_enter()

    search_results_page = SearchResultsPage(driver)
    search_results_page.should_be_link_sovcombank_in_search_results_links()
    search_results_page.should_be_search_results_table()
    search_results_page.should_be_search_result_link_in_table()
