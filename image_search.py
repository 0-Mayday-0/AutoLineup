import pickle as pkl
import pyperclip as ppc
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class Crawler:
    def __init__(self, filename: str):
        self._urls: dict[int, str] = {}

        self._options: webdriver.ChromeOptions = webdriver.ChromeOptions()
        self._options.page_load_strategy = 'none'

        self._start_at: int = 0

        with open(filename, 'rb') as forums:
            self._urls = pkl.load(forums)

        self._driver = webdriver.Chrome(options=self._options)

        self._wait = WebDriverWait(self._driver, 5)

    def find_image(self, country: str, year: str) -> None:
        found_image: bool = False

        year_key: int = int(year) % 100 - int(str(year)[-1])

        selector: str = f'{country} {year}'

        self._driver.get(url=self._urls[year_key])
        print("Searching page 1...")

        while not found_image and self._start_at < 90:
            try:

                forum_page = self._wait.until(EC.presence_of_element_located((By.LINK_TEXT, selector)))

                self._driver.execute_script("window.stop();")

                forum_page.click()

                forum_page = self._wait.until(EC.presence_of_element_located((By.CLASS_NAME, 'postbody')))

                lineup_image = forum_page.find_elements(By.TAG_NAME, 'img')

                ppc.copy(lineup_image[2].get_attribute('src'))
                print(f'Copied {lineup_image[2].get_attribute('src')}')

                found_image = True

            except Exception:
                self._start_at += 30
                print(f"Didn't find image, searching page {self._start_at % 29 + 1}...")
                self._driver.get(f'{self._urls[year_key]}&start={self._start_at}')


        if not found_image:
            print(f"No image found for {country} {year}")

        else:
            self._start_at = 0

        self._start_at = 0


def main() -> None:
    c: Crawler = Crawler("forums.pkl")

    c.find_image(country="Japan", year="2002")


if __name__ == '__main__':
    main()