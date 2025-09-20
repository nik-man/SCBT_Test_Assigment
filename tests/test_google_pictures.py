import allure

from pages.pictures_page import PicturesPage
from pages.search_page import SearchPage
from pages.search_results_page import SearchResultsPage


@allure.description("Check google pictures functionality")
def test_google_pictures(driver, base_url, search_query):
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

    pictures_page = PicturesPage(driver)
    pictures_page.should_be_picture_button()
    pictures_page.click_pictures_button()
    pictures_page.click_picture_2_miniature()
    pictures_page.should_be_picture_2_opened_in_modal()
    pictures_page.should_image_changes_and_restores_by_buttons_forward_and_back()
