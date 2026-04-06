"""
Інструменти для Research Agent:
- web_search: пошук в інтернеті
- read_url: читання веб-сторінок
- write_report: збереження звітів
- knowledge_search: пошук у локальній базі знань (RAG)
"""
import os
from langchain_core.tools import tool
from ddgs import DDGS
import trafilatura
from config import OUTPUT_DIR, MAX_PAGE_CONTENT_LENGTH, MAX_SEARCH_RESULTS
from retriever import search_knowledge_base


@tool
def knowledge_search(query: str) -> str:
    """
    Пошук у локальній базі знань.
    Використовуй для питань про завантажені документи (PDF, TXT, MD).
    Шукає семантично схожі та лексично релевантні фрагменти.

    Args:
        query: Пошуковий запит (наприклад, 'що таке RAG' або 'методи retrieval')

    Returns:
        Знайдені фрагменти документів з джерелами
    """
    try:
        result = search_knowledge_base(query)
        return result
    except Exception as e:
        return f"Помилка пошуку в базі знань: {e}. Спробуйте web_search."


@tool
def web_search(query: str) -> str:
    """
    Пошук в інтернеті через DuckDuckGo.
    Використовуй для актуальної інформації, новин, або коли база знань не має відповіді.

    Args:
        query: Пошуковий запит (наприклад, 'останні новини про AI')

    Returns:
        Список результатів пошуку з заголовками, URL та описами
    """
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=MAX_SEARCH_RESULTS))

            if not results:
                return "Нічого не знайдено. Спробуйте інший запит."

            formatted = []
            for i, r in enumerate(results, 1):
                formatted.append(
                    f"[{i}] {r.get('title', 'Без заголовка')}\n"
                    f"    URL: {r.get('href', 'N/A')}\n"
                    f"    {r.get('body', 'Без опису')}"
                )

            return "\n\n".join(formatted)
    except Exception as e:
        return f"Помилка пошуку: {e}"


@tool
def read_url(url: str) -> str:
    """
    Отримує повний текст веб-сторінки за URL.
    Використовуй для детального вивчення знайдених джерел.

    Args:
        url: Повна адреса веб-сторінки (наприклад, '[example.com](https://example.com/article)')

    Returns:
        Текстовий вміст сторінки (до 8000 символів)
    """
    try:
        downloaded = trafilatura.fetch_url(url)
        if not downloaded:
            return f"Не вдалося завантажити сторінку: {url}"

        text = trafilatura.extract(downloaded)
        if not text:
            return "Не вдалося витягти текст зі сторінки."

        if len(text) > MAX_PAGE_CONTENT_LENGTH:
            text = text[:MAX_PAGE_CONTENT_LENGTH] + "\n\n[... текст обрізано ...]"

        return text
    except Exception as e:
        return f"Помилка читання сторінки: {e}"


@tool
def write_report(filename: str, content: str) -> str:
    """
    Зберігає фінальний Markdown-звіт у файл.
    Використовуй після завершення дослідження.

    Args:
        filename: Назва файлу (наприклад, 'rag_report.md')
        content: Повний текст звіту у форматі Markdown

    Returns:
        Підтвердження збереження з шляхом до файлу
    """
    try:

        os.makedirs(OUTPUT_DIR, exist_ok=True)


        if not filename.endswith('.md'):
            filename += '.md'

        filepath = os.path.join(OUTPUT_DIR, filename)

        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)

        return f"✅ Звіт збережено: {filepath}"
    except Exception as e:
        return f"Помилка збереження: {e}"



all_tools = [knowledge_search, web_search, read_url, write_report]