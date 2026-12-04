
import streamlit as st
import textwrap

from services.chatbot_service import (
    get_chat_response,
    get_session_history,
    clear_chat_history
)


def render_html(content):
    st.html(textwrap.dedent(content).strip())


def render_chat(employee, employee_context):

    employee_id = employee["username"]

    # ==========================================
    # HEADER
    # ==========================================

    col1, col2 = st.columns([5, 1])

    with col1:

        render_html("""
            <div style="margin-bottom:20px;">

                <div style="
                    color:#829EFF;
                    font-size:12px;
                    font-weight:700;
                    letter-spacing:2px;
                ">
                    AI POWERED SUPPORT
                </div>

                <div style="
                    color:white;
                    font-size:30px;
                    font-weight:800;
                    margin-top:6px;
                ">
                    IT Helpdesk Assistant
                </div>

                <div style="
                    color:#98A7C1;
                    font-size:14px;
                    margin-top:6px;
                ">
                    Ask questions and get help with your IT issues.
                </div>

            </div>
        """)

    with col2:

        if st.button(
            "＋ New Chat",
            key="clear_chat",
            use_container_width=True
        ):

            clear_chat_history(employee_id)
            st.session_state.pop("pending_question", None)
            st.rerun()

    # ==========================================
    # FETCH CHAT HISTORY
    # ==========================================

    chat_history = get_session_history(employee_id)
    messages = chat_history.messages

    # ==========================================
    # WELCOME SCREEN
    # ==========================================

    if not messages:

        render_html("""
            <div style="
                text-align:center;
                padding:35px 15px 20px;
            ">
                <div style="font-size:45px;">✦</div>

                <div style="
                    color:white;
                    font-size:23px;
                    font-weight:750;
                    margin-top:12px;
                ">
                    How can I help you today?
                </div>

                <div style="
                    color:#98A7C1;
                    font-size:14px;
                    margin-top:8px;
                ">
                    Describe your IT issue or choose a suggested question.
                </div>
            </div>
        """)

        st.markdown("#### Suggested questions")

        suggestions = [
            "My Outlook is not syncing",
            "I cannot connect to the office Wi-Fi",
            "How do I reset my password?",
            "My computer is running slowly"
        ]

        col1, col2 = st.columns(2)

        for index, suggestion in enumerate(suggestions):

            with (col1 if index % 2 == 0 else col2):

                if st.button(
                    suggestion,
                    key=f"suggestion_{index}",
                    use_container_width=True
                ):

                    st.session_state.pending_question = suggestion
                    st.rerun()

    # ==========================================
    # DISPLAY CHAT HISTORY
    # ==========================================

    for message in messages:

        if message.type == "human":

            with st.chat_message("user"):
                st.markdown(message.content)

        elif message.type == "ai":

            with st.chat_message(
                "assistant",
                avatar=":material/auto_awesome:"
            ):
                st.markdown(message.content)

    # ==========================================
    # CHAT INPUT
    # ==========================================

    pending_question = st.session_state.pop(
        "pending_question",
        None
    )

    question = st.chat_input(
        "Describe your IT issue..."
    )

    user_question = pending_question or question

    if user_question:

        with st.chat_message("user"):
            st.markdown(user_question)

        with st.chat_message(
            "assistant",
            avatar=":material/auto_awesome:"
        ):

            with st.spinner("Analyzing your request..."):

                try:

                    response = get_chat_response(
                        question=user_question,
                        employee_id=employee_id,
                        employee_context=employee_context
                    )

                    st.markdown(response)

                except Exception as error:

                    st.error(
                        "I couldn't process your request. "
                        "Please try again."
                    )

                    print(f"Chat error: {error}")
                    return

        st.rerun()
