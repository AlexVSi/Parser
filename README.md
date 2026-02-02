# 🕷️ Website Contacts Parser

Консольный Python-парсер для обхода сайта **в пределах одного домена** и сбора контактных данных:
- 📞 номера телефонов  
- 📧 email-адреса  

Парсер автоматически переходит по внутренним ссылкам сайта, обрабатывает ошибки сети и защищён от зацикливания.

---

## 🚀 Возможности

- Обход сайта в ширину (BFS)
- Ограничение количества посещённых страниц
- Повторы запросов при сетевых ошибках
- Поиск телефонов
- Поиск email-адресов в тексте страницы
- Фильтрация внешних ссылок
- Защита от повторного парсинга страниц

---

## 🧩 Стек технологий

- Python 3.10+
- `requests`
- `urllib3`
- `BeautifulSoup4`
- `lxml`

---

## 📦 Испоользование

```bash
git clone <repo-url>
cd parser
python -m venv venv
source venv/bin/activate  # macOS / Linux
venv\Scripts\activate     # Windows
pip install -r requirements.txt
python main.py
Введите url: https://example.com
```