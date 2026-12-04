
import streamlit as st
import textwrap

from auth.authentication import get_open_tickets


def render_html(content):
    st.html(textwrap.dedent(content).strip())


def render_dashboard(employee):

    open_tickets = get_open_tickets(employee["username"])

    # ==========================================
    # HEADER
    # ==========================================

    render_html(f"""
        <div style="margin-bottom:30px;">

            <div style="
                color:#829EFF;
                font-size:12px;
                font-weight:700;
                letter-spacing:2px;
            ">
                OVERVIEW
            </div>

            <div style="
                font-size:32px;
                font-weight:800;
                color:#FFFFFF;
                margin-top:8px;
            ">
                Good to see you, {employee['name']} 👋
            </div>

            <div style="
                color:#98A7C1;
                font-size:14px;
                margin-top:8px;
            ">
                Here's what's happening with your IT support.
            </div>

        </div>
    """)

    # ==========================================
    # METRICS
    # ==========================================

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Open Tickets", len(open_tickets))

    with col2:
        st.metric("Department", employee["department"])

    with col3:
        st.metric("Account", "Active")

    st.write("")

    # ==========================================
    # QUICK ACTIONS
    # ==========================================

    st.markdown("### Quick Actions")

    col1, col2 = st.columns(2)

    with col1:

        render_html("""
            <div style="
                background:linear-gradient(
                    145deg,
                    #192C50,
                    #111C32
                );
                border:1px solid rgba(130,158,255,0.18);
                border-radius:18px;
                padding:22px;
                min-height:145px;
            ">
                <div style="font-size:28px;">✦</div>

                <div style="
                    color:white;
                    font-size:18px;
                    font-weight:700;
                    margin-top:12px;
                ">
                    AI Assistant
                </div>

                <div style="
                    color:#9BAAC4;
                    font-size:13px;
                    margin-top:8px;
                ">
                    Get instant help with your IT issues.
                </div>
            </div>
        """)

        if st.button(
            "Start a conversation →",
            key="dashboard_chat",
            use_container_width=True
        ):
            st.session_state.current_page = "AI Assistant"
            st.rerun()

    with col2:

        render_html("""
            <div style="
                background:linear-gradient(
                    145deg,
                    #192C50,
                    #111C32
                );
                border:1px solid rgba(130,158,255,0.18);
                border-radius:18px;
                padding:22px;
                min-height:145px;
            ">
                <div style="font-size:28px;">▤</div>

                <div style="
                    color:white;
                    font-size:18px;
                    font-weight:700;
                    margin-top:12px;
                ">
                    My Tickets
                </div>

                <div style="
                    color:#9BAAC4;
                    font-size:13px;
                    margin-top:8px;
                ">
                    Track your existing IT support requests.
                </div>
            </div>
        """)

        if st.button(
            "View my tickets →",
            key="dashboard_tickets",
            use_container_width=True
        ):
            st.session_state.current_page = "My Tickets"
            st.rerun()

    # ==========================================
    # RECENT OPEN TICKETS
    # ==========================================

    st.write("")
    st.markdown("### Recent Open Tickets")

    if open_tickets:

        for ticket in open_tickets[:5]:

            with st.container(border=True):

                col1, col2 = st.columns([4, 1])

                with col1:

                    st.markdown(f"**{ticket['ticket_id']}**")
                    st.write(ticket["summary"])

                    st.caption(
                        f"Category: {ticket['category']}"
                    )

                with col2:

                    render_html("""
                        <div style="
                            background:rgba(235,181,85,0.12);
                            color:#EABB72;
                            border-radius:20px;
                            padding:7px 10px;
                            text-align:center;
                            font-size:12px;
                            font-weight:700;
                        ">
                            OPEN
                        </div>
                    """)

    else:

        render_html("""
            <div style="
                background:linear-gradient(
                    145deg,
                    #192C50,
                    #111C32
                );
                border:1px solid rgba(130,158,255,0.18);
                border-radius:18px;
                padding:35px;
                text-align:center;
            ">
                <div style="font-size:32px;">✓</div>

                <div style="
                    color:white;
                    font-size:17px;
                    font-weight:700;
                    margin-top:10px;
                ">
                    You're all caught up!
                </div>

                <div style="
                    color:#9BAAC4;
                    font-size:13px;
                    margin-top:7px;
                ">
                    You currently have no open support tickets.
                </div>
            </div>
        """)
