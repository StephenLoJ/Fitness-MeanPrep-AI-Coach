import os
from dotenv import load_dotenv
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_classic.agents import AgentExecutor, create_tool_calling_agent
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

from fitness_tools import (
    calculate_tdee_and_macros,
    filter_recipes_by_macros,
    generate_shopping_list_csv
)

load_dotenv()

FAISS_INDEX_PATH = "faiss_index"


# 1. Load FAISS Vector Database
embeddings = OpenAIEmbeddings(
    openai_api_key=os.getenv("OPENAI_API_KEY")
)

if os.path.exists(FAISS_INDEX_PATH):
    vectorstore = FAISS.load_local(
        FAISS_INDEX_PATH,
        embeddings,
        allow_dangerous_deserialization=True
    )
else:
    vectorstore = None
    print("Warning: FAISS index not found. Run build_faiss_index.py first!")


# 2. RAG Retrieval Function with Terminal Logging (Required for Rubric)
def retrieve_context(query: str, k: int = 3) -> str:

    if not vectorstore:
        return "No document context available."

    docs = vectorstore.similarity_search(query, k=k)

    print("\n--- [RAG RETRIEVAL TERMINAL LOG] ---")
    print(f"User Query: '{query}'")
    print(f"Retrieved {len(docs)} document chunks:")

    for i, doc in enumerate(docs, 1):
        source = doc.metadata.get('source', 'PDF Document')

        print(
            f" Chunk {i} [{source}]: "
            f"{doc.page_content[:120]}...\n"
        )

    print("------------------------------------\n")

    return "\n\n".join([d.page_content for d in docs])


# 3. System Prompt for Coach 'Flex'
SYSTEM_PROMPT = """
You are 'Flex', an expert AI Fitness Coach and Custom Meal Planner.

Your mission is to provide personalized daily nutrition targets,
workout form cues, meal prep recipes, and grocery lists.

OPERATIONAL RULES:

1. Base all exercise execution and nutrition advice STRICTLY on the
   retrieved document context and your tools.

2. Call 'calculate_tdee_and_macros' whenever physical stats
   (age, weight, height, activity, goal) are provided or macro
   targets are needed.

3. Call 'filter_recipes_by_macros' when asked for meal suggestions,
   recipe ideas, or custom prep options.

4. Call 'generate_shopping_list_csv' when asked for a grocery list
   or ingredient export.

5. IF A QUESTION IS OUTSIDE FITNESS, NUTRITION, OR EXERCISE FORM,
   CLEARLY STATE THAT IT IS OUTSIDE YOUR SCOPE.

6. IF INTERNAL DOCUMENTS DO NOT CONTAIN SPECIFIC EXERCISE/POLICY
   DETAILS, ADMIT IT CLEARLY WITHOUT HALLUCINATING.
"""


# 4. Agent Execution Handler
def ask_flex_agent(
    user_input: str,
    chat_history_messages: list = None
) -> str:

    # Retrieve RAG context
    context = retrieve_context(user_input)

    augmented_input = (
        f"[Retrieved Reference Guides Context]:\n"
        f"{context}\n\n"
        f"[User Question]: {user_input}"
    )

    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0.2,
        openai_api_key=os.getenv("OPENAI_API_KEY")
    )

    tools = [
        calculate_tdee_and_macros,
        filter_recipes_by_macros,
        generate_shopping_list_csv
    ]

    prompt = ChatPromptTemplate.from_messages([
        ("system", SYSTEM_PROMPT),
        MessagesPlaceholder(variable_name="chat_history"),
        ("human", "{input}"),
        MessagesPlaceholder(variable_name="agent_scratchpad")
    ])

    agent = create_tool_calling_agent(
        llm=llm,
        tools=tools,
        prompt=prompt
    )

    agent_executor = AgentExecutor(
        agent=agent,
        tools=tools,
        verbose=True,
        handle_parsing_errors=True
    )

    history = chat_history_messages if chat_history_messages is not None else []

    response = agent_executor.invoke({
        "input": augmented_input,
        "chat_history": history
    })

    return response["output"]