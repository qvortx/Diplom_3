import allure
from pages.base_page import BasePage
from locators.order_feed_locators import OrderFeedLocators


class OrderFeedPage(BasePage):

    @allure.step("Проверить отображение заголовка 'Лента заказов'")
    def is_order_feed_title_displayed(self):
        return self.is_element_visible(OrderFeedLocators.ORDER_FEED_TITLE)

    @allure.step("Получить значение счётчика 'Выполнено за всё время'")
    def get_total_orders_count(self):
        return int(self.get_text(OrderFeedLocators.TOTAL_ORDERS_COUNT))

    @allure.step("Получить значение счётчика 'Выполнено за сегодня'")
    def get_today_orders_count(self):
        return int(self.get_text(OrderFeedLocators.TODAY_ORDERS_COUNT))

    @allure.step("Дождаться обновления счётчика 'Выполнено за всё время' выше {previous_value}")
    def wait_total_orders_count_increased(self, previous_value, timeout=15):
        self.wait_until(
            lambda _: self.get_total_orders_count() > previous_value,
            timeout=timeout,
            ignore_timeout=True
        )
        return self.get_total_orders_count()

    @allure.step("Дождаться обновления счётчика 'Выполнено за сегодня' выше {previous_value}")
    def wait_today_orders_count_increased(self, previous_value, timeout=15):
        self.wait_until(
            lambda _: self.get_today_orders_count() > previous_value,
            timeout=timeout,
            ignore_timeout=True
        )
        return self.get_today_orders_count()

    @allure.step("Получить список номеров заказов в разделе 'В работе'")
    def _get_in_progress_order_numbers(self):
        items = self.find_elements(OrderFeedLocators.ORDERS_IN_PROGRESS_ITEMS)
        numbers = []
        for item in items:
            text = item.text.strip()
            if text.isdigit():
                numbers.append(text.lstrip("0"))
        return numbers

    @allure.step("Проверить наличие заказа {expected_number} в разделе 'В работе'")
    def _has_order_in_progress(self, expected_number):
        def check(_):
            return expected_number in self._get_in_progress_order_numbers()

        return check

    @allure.step("Дождаться появления заказа {order_number} в разделе 'В работе'")
    def wait_and_get_orders_in_progress(self, order_number, timeout=20):
        expected_number = str(order_number).lstrip("0")
        self.wait_until(
            self._has_order_in_progress(expected_number),
            timeout=timeout,
            ignore_timeout=True
        )
        return self._get_in_progress_order_numbers()
