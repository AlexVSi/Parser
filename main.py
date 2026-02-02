import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from bs4 import BeautifulSoup
import re
from urllib.parse import urljoin, urlparse
from collections import deque
import time


class Parcer:
    def __init__(self):
        self.BASE_URL = self.set_url()
        self.data = {
            'url': self.BASE_URL,
            'phones': [],
            'emails': []
        }
        self.session = self.create_session()
        self.visited = set()
        self.queue = deque([self.BASE_URL])
        self.main()
    
    def set_url(self):
        return input('Введите url: ')

    def create_session(self) -> requests.Session:
        session = requests.Session()

        retries = Retry(
            total=5,
            backoff_factor=0.5,
            status_forcelist=[500, 502, 503, 504],
            allowed_methods=["GET"]
        )

        adapter = HTTPAdapter(max_retries=retries)
        session.mount("http://", adapter)
        session.mount("https://", adapter)

        session.headers.update({
            "User-Agent": "Mozilla/5.0 (compatible; ParserBot/1.0)"
        })

        return session

    def fetch_html(self, session: requests.Session, url: str) -> str | None:
        try:
            response = session.get(url, timeout=10)
            response.raise_for_status()
            response.encoding = response.apparent_encoding
            return response.text

        except requests.exceptions.RequestException as e:
            print(f"[NETWORK ERROR] {url}: {e}")
            return None

    def parse_page(self, soup: BeautifulSoup) -> dict:

        text = soup.get_text()

        phones = set()
        for a in soup.find_all("a", href=True):
            if a["href"].startswith("tel:"):
                phones.add(a["href"].replace("tel:", ""))

        self.data["phones"] += re.findall(r"/^((8|\+374|\+994|\+995|\+375|\+7|\+380|\+38|\+996|\+998|\+993|\+373)[\- ]?)?\(?\d{3,5}\)?[\- ]?\d{1}[\- ]?\d{1}[\- ]?\d{1}[\- ]?\d{1}[\- ]?\d{1}(([\- ]?\d{1})?[\- ]?\d{1})?$/", text)
        self.data["phones"] += list(phones)
        self.data["emails"] += re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", text)

    def is_same_domain(self, url, base):
        return urlparse(url).netloc == urlparse(base).netloc
    
    def extract_links(self, soup, base_url):
        links = set()
        for a in soup.select("a[href]"):
            href = a["href"].strip()
            url = urljoin(base_url, href)
            if url.startswith("http"):
                links.add(url)
        return links

    def main(self):
        while self.queue:
            # time.sleep(0.5)
            url = self.queue.popleft()

            if url in self.visited:
                continue

            if len(self.visited) > 1000:
                break

            if any(x in url for x in [".jpg", ".png", ".pdf", ".webp"]):
                continue

            self.visited.add(url)
            print("Парсим:", url)

            html = self.fetch_html(self.session, url)
            if not html:
                continue

            soup = BeautifulSoup(html, "lxml")
            try:
                self.parse_page(soup)
            except Exception as e:
                print(f"[PARSE ERROR] {url}: {e}")
                return None

            for link in self.extract_links(soup, self.BASE_URL):
                if (self.is_same_domain(link, self.BASE_URL) and link not in self.visited):
                    self.queue.append(link)

        self.data['phones'] = list(set(self.data['phones']))
        self.data['emails'] = list(set(self.data['emails']))
        print(self.data)


if __name__ == '__main__':
    parc = Parcer()
