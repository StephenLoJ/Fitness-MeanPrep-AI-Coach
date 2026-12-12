# Flex - AI Fitness & Meal Prep Coach
Project Overview
For this project, I created an AI fitness and meal prep chatbot called Flex using Python, LangChain, and Streamlit. My goal was to build an agent that could help users with workout recommendations, nutrition goals, and meal preparation.

I also incorporated Retrieval-Augmented Generation (RAG), which allows Flex to retrieve information from fitness and nutrition documents to help answer questions.

Features
I designed Flex to have several features, including:

TDEE and Macro Calculator: Calculates daily calories, protein, carbs, and fats based on personal information and fitness goals.
Workout Recommendations: Provides workout suggestions and exercise tips using reference documents.
Meal Prep Ideas: Recommends recipes based on nutritional goals and dietary preferences.
Grocery Lists: Generates downloadable CSV shopping lists for meal preparation.
RAG Integration: Uses FAISS to retrieve information from fitness and nutrition PDFs.
Streamlit Interface: Allows users to interact with Flex through a chatbot.

Technologies Used
Throughout this project, I worked with:

Python
Streamlit
LangChain
OpenAI API
FAISS
RAG
PyCharm
GitHub

Project Files
app.py - Streamlit chatbot interface.
fitness_agent_logic.py - AI agent logic and RAG retrieval.
fitness_tools.py - Custom tools for calculations, recipes, and grocery lists.
build_faiss_index.py - Creates the FAISS database from PDF documents.
rag_files/ - Contains my fitness and nutrition reference documents.
faiss_index/ - Stores the FAISS vector database.
requirements.txt - Lists the required Python libraries.

How to Run Flex
Download or clone this repository.

Install the required libraries:

pip install -r requirements.txt

Create a .env file and add your OpenAI API key:

OPENAI_API_KEY=your_api_key_here

If needed, rebuild the FAISS database:

python build_faiss_index.py

Start the chatbot:

streamlit run app.py

Once Streamlit opens, you can begin asking Flex questions.

Testing
To test my agent, I used five different scenarios:

Calculating daily calories and macros using a tool.
Answering a workout question using RAG.
Combining RAG and a tool in the same response.
Asking a question outside the agent's intended purpose.
Testing a situation where the agent provided an incomplete answer.
These tests helped me understand what worked well and where my agent could still improve.

Limitations and Future Improvements
One issue I noticed was that Flex struggled to create an accurate grocery list for a specific meal plan. This happened because my grocery list tool uses a predetermined list of ingredients instead of generating one based on the meals requested.

If I continued developing this project, I would focus on improving the grocery list feature and adding more recipes for users to choose from.

AI Assistance
I used Microsoft Copilot and Gemini Notebook to help me with certain parts of this project, mainly debugging Python files, troubleshooting errors, and working with GitHub. I tried to complete as much as possible independently and used AI as a guide whenever I needed additional help.
