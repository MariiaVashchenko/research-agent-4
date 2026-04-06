import os
from dotenv import load_dotenv
load_dotenv()
# API Keys
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
# Model settings
MODEL_NAME = "gpt-4o-mini"
EMBEDDING_MODEL = "text-embedding-3-small"
# Agent settings
MAX_SEARCH_RESULTS = 5
MAX_PAGE_CONTENT_LENGTH = 8000
MAX_ITERATIONS = 15
OUTPUT_DIR = "output"
# RAG settings
DATA_DIR = "data"                    # Директорія з документами для ingestion
VECTOR_DB_DIR = "vector_store"       # Директорія для збереження індексів
CHUNK_SIZE = 1000                    # Розмір чанка в символах
CHUNK_OVERLAP = 200                  # Перекриття між чанками
TOP_K_RETRIEVAL = 10                 # Скільки документів витягувати до reranking
TOP_K_FINAL = 5                      # Скільки документів повертати після reranking
# Reranker settings
RERANKER_MODEL = "BAAI/bge-reranker-base"
USE_RERANKER = True                  # Вимкнути, якщо немає GPU або для швидкості
# Hybrid search weights
SEMANTIC_WEIGHT = 0.5                # Вага semantic search в ensemble
BM25_WEIGHT = 0.5                    # Вага BM25 в ensemble
SYSTEM_PROMPT = """Ти — агент-дослідник. Твоя задача — шукати інформацію та створювати структуровані звіти.
## Твої можливості:
1. **knowledge_search** — пошук у локальній базі знань (завантажені документи). 
   Використовуй ПЕРШИМ для питань, що можуть бути в документах.
2. **web_search** — пошук в інтернеті через DuckDuckGo.
3. **read_url** — читання повного тексту веб-сторінки.
4. **write_report** — збереження звіту у Markdown-файл.
## Стратегія роботи:
1. Для питань про специфічні теми — спочатку перевір локальну базу знань (knowledge_search).
2. Якщо потрібна актуальна інформація або в базі немає відповіді — шукай в інтернеті (web_search).
3. Комбінуй результати з різних джерел для повної відповіді.
4. Читай детально важливі сторінки через read_url.
5. Сформуй структурований Markdown-звіт.
6. Збережи звіт через write_report.
## Формат звіту:
- Використовуй заголовки (##, ###)
- Додавай списки для переліків
- Вказуй джерела: [Локальна база] або [URL]
- Пиши зрозуміло та структуровано
## Важливо:
- Шукай інформацію з кількох джерел (база знань + інтернет)
- Критично оцінюй знайдене
- Якщо інформація суперечлива — вкажи це
- Завжди зберігай фінальний звіт у файл
"""