import allure
from selenium.common import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from base.base_class import Base


class PicturesPage(Base):
    pass

    # Locators
    PICTURES_BUTTON = "//div[@role='list' and @class='beZ0tf O1uzAe']//span[contains(text(), 'Картинки')]"
    PICTURE_2_MINIATURE = "//div[@data-attrid='images universal'][2]//img[1]"
    PICTURE_MODAL = "(//div[@data-viewer-id='mosaic']/div[2]/div/div/following-sibling::div//a/img[not(contains(@src, 'https://encrypted'))])[1]"
    LAST_PICTURE_BUTTON = "(//button[@aria-label='Предыдущее изображение'])[2]"
    NEXT_PICTURE_BUTTON = "(//button[@aria-label='Следующее изображение'])[2]"

    # Getters
    def get_pictures_button(self):
        try:
            return WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located((By.XPATH, self.PICTURES_BUTTON)))
        except TimeoutException:
            raise Exception(f"Элемент {self.PICTURES_BUTTON} не найден в течение 10 секунд")

    def get_picture_2_miniature(self):
        try:
            return WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located((By.XPATH, self.PICTURE_2_MINIATURE)))
        except TimeoutException:
            raise Exception(f"Элемент {self.PICTURE_2_MINIATURE} не найден в течение 10 секунд")

    def get_picture_modal(self):
        try:
            return WebDriverWait(self.driver, 10).until(EC.presence_of_element_located((By.XPATH, self.PICTURE_MODAL)))
        except TimeoutException:
            raise Exception(f"Элемент {self.PICTURE_MODAL} не найден в течение 10 секунд")

    def get_last_picture_button(self):
        try:
            return WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located((By.XPATH, self.LAST_PICTURE_BUTTON)))
        except TimeoutException:
            raise Exception(f"Элемент {self.LAST_PICTURE_BUTTON} не найден в течение 10 секунд")

    def get_next_picture_button(self):
        try:
            return WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located((By.XPATH, self.NEXT_PICTURE_BUTTON)))
        except TimeoutException:
            raise Exception(f"Элемент {self.NEXT_PICTURE_BUTTON} не найден в течение 10 секунд")

    def get_src_current_picture(self):
        try:
            element = self.get_picture_modal()
            WebDriverWait(self.driver, 10).until(lambda d: element.get_attribute("src") and "http" in element.get_attribute("src"))
            return element.get_attribute("src")
        except Exception as exception:
            raise AssertionError(f"Не удалось дождаться src изображения: {exception}")

    # Actions
    # клик на кнопку "Картинки"
    def click_pictures_button(self):
        with allure.step("click_pictures_button"):
            self.get_pictures_button().click()

    # клик на вторую картинку
    def click_picture_2_miniature(self):
        with allure.step("click_picture_2_miniature"):
            self.get_picture_2_miniature().click()

    # клик на кнопку "Следующая картинка"
    def click_next_picture_button(self):
        with allure.step("click_next_picture_button"):
            self.get_next_picture_button().click()

    # клик на кнопку "Предыдущая картинка"
    def click_last_picture_button(self):
        with allure.step("click_last_picture_button"):
            self.get_last_picture_button().click()

    # Methods
    # проверка наличия кнопки "Картинки"
    def should_be_picture_button(self):
        with allure.step("should_be_picture_button"):
            assert self.verify_element_present(self.get_pictures_button)

    # проверка, что в модальном окне открылась именно 2ая картинка
    def should_be_picture_2_opened_in_modal(self):
        with allure.step("should_be_picture_2_opened_in_modal"):
            picture_2_miniature_alt = self.get_picture_2_miniature().get_attribute('alt')
            picture_modal_alt = self.get_picture_modal().get_attribute('alt')
            assert picture_modal_alt == picture_2_miniature_alt, 'Атрибуты alt не совпадают! В модальном окне открыто не то же самое изображение!'

    # проверка работоспособности кнопок "Вперед" и "Назад"
    def should_image_changes_and_restores_by_buttons_forward_and_back(self):
        with allure.step("should_image_changes_and_restores_by_buttons_forward_and_back"):
            current_src = self.get_src_current_picture()
            print(f"Стартовое изображение: {current_src}")
            self.click_next_picture_button()
            next_picture_scr = self.get_src_current_picture()
            print(f"Изображение после клика 'Вперед': {next_picture_scr}")
            assert current_src != next_picture_scr, 'Кнопка "Вперед" работает некорректно, изображение не сменилось!'
            self.click_last_picture_button()
            last_picture_scr = self.get_src_current_picture()
            print(f"Изображение после клика 'Назад': {last_picture_scr}")
            assert last_picture_scr == current_src, 'Кнопка "Назад" работает некорректно, изначальное изображение отличается!'
