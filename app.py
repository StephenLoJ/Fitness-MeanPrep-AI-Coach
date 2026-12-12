import streamlit as st
from fitness_agent_logic import ask_flex_agent
from langchain_core.messages import HumanMessage, AIMessage

# Page Configuration
st.set_page_config(
    page_title="Fitness & Meal Prep Coach",
    page_icon="🏋️",
    layout="wide"
)

st.title("🏋️ Flex - Fitness & Custom Meal Prep AI Coach")
st.write("Welcome! Ask me anything about setting workout routines, calculating macros, or prepping healthy meals.")

# Sidebar for User Profile Stats
st.sidebar.header("📋 Your Profile & Stats")

age = st.sidebar.number_input("Age", min_value=15, max_value=100, value=25)
gender = st.sidebar.selectbox("Gender", ["Male", "Female"])
weight = st.sidebar.number_input("Weight (lbs)", min_value=70.0, max_value=400.0, value=170.0)
height = st.sidebar.number_input("Height (inches)", min_value=48.0, max_value=96.0, value=70.0)
activity = st.sidebar.selectbox("Activity Level", ["Sedentary", "Lightly Active", "Moderately Active", "Very Active"])
goal = st.sidebar.selectbox("Fitness Goal", ["Weight Loss", "Maintenance", "Muscle Gain"])

if st.sidebar.button("Calculate TDEE & Macros"):
    profile_query = (
        f"Calculate my TDEE and daily macros. I am a {age} year old {gender}, "
        f"weighing {weight} lbs, {height} inches tall, "
        f"activity level is {activity}, and my goal is {goal}."
    )

    with st.spinner("Calculating nutritional profile..."):
        response = ask_flex_agent(profile_query, [])

    st.sidebar.markdown(response)

# Initialize Chat Memory in Streamlit Session State
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Hey! I'm **Flex**, your AI Fitness & Custom Meal Prep Coach. Ask me about your calorie/macro targets, workout form cues, or recipe meal prep ideas!"
        }
    ]

# Display prior chat messages
for message in st.session_state.messages:
    avatar = "🧑" if message["role"] == "user" else "🏋️"

    with st.chat_message(message["role"], avatar=avatar):
        st.markdown(message["content"])

# User Chat Input Box
user_input = st.chat_input("Ask about workout plans, macro targets, or meal prep ideas...")

if user_input:

    # Display user input in UI
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user", avatar="🧑"):
        st.markdown(user_input)

    # Format history for LangChain agent
    history_langchain = []

    for m in st.session_state.messages[:-1]:
        if m["role"] == "user":
            history_langchain.append(HumanMessage(content=m["content"]))
        elif m["role"] == "assistant":
            history_langchain.append(AIMessage(content=m["content"]))

    # Get assistant response from logic file
    with st.chat_message("assistant", avatar="🏋️"):

        with st.spinner("Flex is thinking and checking reference guides..."):
            assistant_response = ask_flex_agent(user_input, history_langchain)

        st.markdown(assistant_response)

        # Download button if CSV shopping list is generated
        if "GROCERY_LIST_CSV_START" in assistant_response:
            try:
                csv_part = assistant_response.split("GROCERY_LIST_CSV_START")[1].split("GROCERY_LIST_CSV_END")[0].strip()
                label="📥 Download Shopping List CSV",
                data=csv_part,
                file_name="weekly_grocery_list.csv",
                mime="text/csv"

            except Exception:
                pass

            st.session_state.messages.append({"role": "assistant", "content": assistant_response})
