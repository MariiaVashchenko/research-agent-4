1. Налаштування
bash
# Створіть .env файл
echo "OPENAI_API_KEY=your-key-here" > .env
# Встановіть залежності
pip install -r requirements.txt
2. Завантаження документів
bash
# Додайте документи у папку data/
# Запустіть ingestion
python ingest.py
3. Запуск агента
bash
python main.py
Приклад діалогу


📝 Ти: Що таке RAG і які є методи retrieval?
🤖 Агент працює...
──────────────────────────────────────────────────
🔧 Tool call: knowledge_search(query="RAG retrieval methods")
📎 Result: [Результат 1] (Джерело: rag_overview.txt)
Retrieval-Augmented Generation (RAG) is a technique that combines...
🔧 Tool call: web_search(query="RAG retrieval methods 2024")
📎 Result: [1] Advanced RAG Techniques - A Complete Guide
    URL: [example.com](https://example.com/rag-guide)
🔧 Tool call: write_report(filename="rag_methods.md", content="# RAG Methods...")
📎 Result: ✅ Звіт збережено: output/rag_methods.md
──────────────────────────────────────────────────
🤖 Відповідь:
──────────────────────────────────────────────────
## RAG (Retrieval-Augmented Generation)
RAG — це техніка, що поєднує LLM з зовнішнім пошуком інформації...
### Методи Retrieval:
1. **Semantic Search** — пошук за смисловою схожістю
2. **BM25 (Lexical)** — класичний пошук за ключовими словами
3. **Hybrid Search** — комбінація обох підходів
[Джерела: Локальна база знань, web search]