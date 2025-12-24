import streamlit as st
from core.logic import handle_input

st.set_page_config(page_title="TalentScout Hiring Assistant")

st.title("TalentScout Hiring Assistant")
st.write("An AI-powered assistant for initial technical screening.")

# Initialize session state
if "stage" not in st.session_state:
    st.session_state.stage = "NAME"
    st.session_state.state = {}
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": (
                "Hello! 👋 I'm the TalentScout Hiring Assistant.\n\n"
                "I'll ask you a few questions to understand your profile "
                "and then conduct a short technical screening.\n\n"
                "Let's begin.\n\nWhat is your full name?"
            )
        }
    ]


# Display previous messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# Chat input
user_input = st.chat_input("Type your response here...")

if user_input:
    # Show user message
    with st.chat_message("user"):
        st.write(user_input)

    # Call logic handler
    bot_reply, next_stage, updated_state = handle_input(
        st.session_state.stage,
        user_input,
        st.session_state.state
    )

    # Update session state
    st.session_state.stage = next_stage
    st.session_state.state = updated_state

    # Show bot reply
    with st.chat_message("assistant"):
        st.write(bot_reply)

    # Save messages
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )
    st.session_state.messages.append(
        {"role": "assistant", "content": bot_reply}
    )

# Show final JSON output (after completion)
if st.session_state.stage == "END" and "result" in st.session_state.state:
    st.divider()
    st.subheader("Screening Result (JSON)")
    st.json(st.session_state.state["result"])
