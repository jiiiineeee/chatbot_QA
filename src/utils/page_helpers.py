import time
from selenium.common.exceptions import NoSuchElementException, StaleElementReferenceException, IndexError

def find_agent_card_link_by_title(driver, agent_title, wrappers_locator, card_link_locator, card_title_locator):
    collected_indices = set()
    retries = 3

    while retries > 0:
        last_count = len(collected_indices)
        current_wrappers = driver.find_elements(*wrappers_locator)

        if not current_wrappers:
            break

        for wrapper in current_wrappers:
            try:
                index_str = wrapper.get_attribute("data-index")
                if not index_str or index_str in collected_indices:
                    continue
                collected_indices.add(index_str)

                card_link = wrapper.find_element(*card_link_locator)
                title_element = card_link.find_element(*card_title_locator)

                if title_element.text == agent_title:
                    return card_link

            except (NoSuchElementException, StaleElementReferenceException):
                pass

        try:
            last_element_in_dom = current_wrappers[-1]
            driver.execute_script("arguments[0].scrollIntoView();", last_element_in_dom)
            time.sleep(1.0)
        except (IndexError, StaleElementReferenceException):
            pass

        new_count = len(collected_indices)
        if new_count == last_count:
            retries -= 1
        else:
            retries = 3

    raise Exception(f"'{agent_title}' 에이전트를 목록에서 찾을 수 없습니다.")
