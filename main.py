"""
Entry point для Research Agent з RAG.
"""
from langchain_core.messages import ToolMessage, AIMessage
from agent import create_research_agent
from retriever import get_retriever


def format_tool_call(tool_call: dict) -> str:
    """Форматує виклик інструменту для відображення."""
    name = tool_call.get("name", "unknown")
    args = tool_call.get("args", {})

    # Скорочуємо довгі аргументи
    formatted_args = []
    for key, value in args.items():
        if isinstance(value, str) and len(value) > 100:
            value = value[:100] + "..."
        formatted_args.append(f'{key}="{value}"')

    return f"{name}({', '.join(formatted_args)})"


def run_agent_with_logging(agent, user_input: str, thread_id: str = "default") -> str:
    """
    Запускає агента з детальним логуванням tool calls.
    """
    config = {
        "configurable": {"thread_id": thread_id},
        "recursion_limit": 15
    }

    print("\n" + "─" * 50)


    for event in agent.stream(
            {"messages": [("user", user_input)]},
            config=config,
            stream_mode="values"
    ):
        messages = event.get("messages", [])
        if not messages:
            continue

        last_msg = messages[-1]

        # Якщо це AI message з tool calls
        if isinstance(last_msg, AIMessage) and last_msg.tool_calls:
            for tc in last_msg.tool_calls:
                print(f"🔧 Tool call: {format_tool_call(tc)}")

        # Якщо це результат виконання tool
        elif isinstance(last_msg, ToolMessage):
            content = last_msg.content
            if len(content) > 200:
                content = content[:200] + "..."
            print(f"📎 Result: {content}\n")


    result = agent.invoke(
        {"messages": [("user", user_input)]},
        config=config
    )

    final_message = result["messages"][-1]
    return final_message.content


def main():
    print("=" * 60)
    print("🔍 Research Agent з RAG")
    print("=" * 60)
    print("\nЯ — дослідницький агент з доступом до:")
    print("  📚 Локальної бази знань (knowledge_search)")
    print("  🌐 Інтернету (web_search)")
    print("  📄 Веб-сторінок (read_url)")
    print("  💾 Збереження звітів (write_report)")
    print()
    print("Команди:")
    print("  'exit' — вийти")
    print("  'new'  — нова сесія")
    print("  'status' — перевірити стан бази знань")
    print("=" * 60)

    # Ініціалізація
    try:
        agent = create_research_agent()
        print("\n✅ Агент готовий!")

        # Перевіряємо стан бази знань
        retriever = get_retriever()
        if retriever.load_indices():
            print(f"✅ База знань завантажена ({len(retriever.chunks)} чанків)")
        else:
            print("⚠️  База знань порожня. Запустіть: python ingest.py")
        print()

    except Exception as e:
        print(f"❌ Помилка ініціалізації: {e}")
        return

    session_id = "session_1"
    session_counter = 1

    while True:
        try:
            user_input = input("📝 Ти: ").strip()

            if not user_input:
                continue

            if user_input.lower() in ["exit", "quit", "вихід"]:
                print("\n👋 До побачення!")
                break

            if user_input.lower() in ["new", "нова"]:
                session_counter += 1
                session_id = f"session_{session_counter}"
                print("🔄 Нова сесія розпочата.\n")
                continue

            if user_input.lower() == "status":
                retriever = get_retriever()
                if retriever._loaded:
                    print(f"📊 База знань: {len(retriever.chunks)} чанків")
                else:
                    print("📊 База знань не завантажена")
                continue

            print("\n🤖 Агент працює...")
            response = run_agent_with_logging(agent, user_input, session_id)

            print("\n" + "─" * 50)
            print("🤖 Відповідь:")
            print("─" * 50)
            print(response)
            print("─" * 50 + "\n")

        except KeyboardInterrupt:
            print("\n\n👋 До побачення!")
            break
        except Exception as e:
            print(f"\n❌ Помилка: {e}\n")


if __name__ == "__main__":
    main()