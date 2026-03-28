
from image_search import Crawler

class Menu:
    def __init__(self) -> None:
        self.crawler: Crawler = Crawler("forums.pkl")

    def mainloop(self):
        while True:
            user_input = input("Enter the country and year to search for: ")

            sanitized: list[str] = user_input.split(sep=' ')

            to_join: list[str] = []

            if len(sanitized) > 2:

                for i, v in enumerate(sanitized):
                    if i < len(sanitized)-1 and i < len(sanitized)-2 and v.isalpha():
                        to_join.append(f'{v} ')
                    elif i == len(sanitized)-2 and v.isalpha():
                        to_join.append(f'{v}')

            else:
                to_join.append(sanitized[0])

            joined: str = ''.join(to_join)

            self.crawler.find_image(joined, sanitized[-1])



def main():
    menu: Menu = Menu()

    menu.mainloop()

if __name__ == "__main__":
    main()