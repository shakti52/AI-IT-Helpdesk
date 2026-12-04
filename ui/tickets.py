
import streamlit as st
import textwrap
import html

from auth.authentication import get_open_tickets


# ==========================================
# HTML HELPERS
# ==========================================

def render_html(content):
    st.html(textwrap.dedent(content).strip())


def safe(value):
    return html.escape(
        str(value if value is not None else "Not specified")
    )


# ==========================================
# TICKETS PAGE
# ==========================================

def render_tickets(employee):

    # ==========================================
    # FETCH TICKETS
    # ==========================================

    tickets = get_open_tickets(employee["username"])

    employee_name = safe(employee["name"])
    department = safe(employee["department"])
    total_tickets = len(tickets)

    # ==========================================
    # PAGE HEADER
    # ==========================================

    render_html(f"""
        <div style="
            display:flex;
            justify-content:space-between;
            align-items:flex-end;
            flex-wrap:wrap;
            gap:16px;
            margin-bottom:30px;
        ">
            <div>
                <div style="
                    color:#829EFF;
                    font-size:11px;
                    font-weight:800;
                    letter-spacing:2px;
                    margin-bottom:9px;
                ">
                    IT SERVICE MANAGEMENT
                </div>

                <div style="
                    color:#F4F6FC;
                    font-size:30px;
                    font-weight:750;
                    letter-spacing:-0.8px;
                ">
                    My Support Tickets
                </div>

                <div style="
                    color:#929FB8;
                    font-size:13px;
                    margin-top:8px;
                ">
                    Track and manage your IT support requests.
                </div>
            </div>

            <div style="
                color:#9AA9C3;
                font-size:12px;
                padding:9px 14px;
                border:1px solid rgba(148,163,184,0.17);
                border-radius:9px;
                background:rgba(255,255,255,0.025);
            ">
                Signed in as
                <span style="color:#E5EAF5;font-weight:600;">
                    {employee_name}
                </span>
            </div>
        </div>
    """)

    # ==========================================
    # SUMMARY CARDS
    # ==========================================

    render_html(f"""
        <div style="
            display:grid;
            grid-template-columns:repeat(3,minmax(0,1fr));
            gap:14px;
            margin-bottom:30px;
        ">

            <div style="
                background:#151F33;
                border:1px solid #26334B;
                border-radius:13px;
                padding:19px 20px;
            ">
                <div style="
                    color:#93A2BD;
                    font-size:12px;
                    font-weight:600;
                ">
                    OPEN REQUESTS
                </div>

                <div style="
                    color:#F4F6FC;
                    font-size:29px;
                    font-weight:750;
                    margin-top:9px;
                ">
                    {total_tickets}
                </div>

                <div style="
                    color:#829EFF;
                    font-size:11px;
                    margin-top:5px;
                ">
                    Currently active
                </div>
            </div>

            <div style="
                background:#151F33;
                border:1px solid #26334B;
                border-radius:13px;
                padding:19px 20px;
            ">
                <div style="
                    color:#93A2BD;
                    font-size:12px;
                    font-weight:600;
                ">
                    DEPARTMENT
                </div>

                <div style="
                    color:#F4F6FC;
                    font-size:21px;
                    font-weight:700;
                    margin-top:13px;
                ">
                    {department}
                </div>

                <div style="
                    color:#829EFF;
                    font-size:11px;
                    margin-top:8px;
                ">
                    Employee department
                </div>
            </div>

            <div style="
                background:#151F33;
                border:1px solid #26334B;
                border-radius:13px;
                padding:19px 20px;
            ">
                <div style="
                    color:#93A2BD;
                    font-size:12px;
                    font-weight:600;
                ">
                    ACCOUNT STATUS
                </div>

                <div style="
                    color:#72D6A0;
                    font-size:21px;
                    font-weight:700;
                    margin-top:13px;
                ">
                    ● Active
                </div>

                <div style="
                    color:#8294AE;
                    font-size:11px;
                    margin-top:8px;
                ">
                    Support portal access
                </div>
            </div>

        </div>
    """)

    # ==========================================
    # TICKET SECTION HEADER
    # ==========================================

    col1, col2 = st.columns([4, 1])

    with col1:
        st.markdown("### Support Requests")
        st.caption(
            "Your submitted IT support requests and their current status."
        )

    with col2:
        st.markdown(
            f"""
            <div style="
                text-align:right;
                color:#9AA9C3;
                font-size:12px;
                padding-top:12px;
            ">
                {total_tickets} request(s)
            </div>
            """,
            unsafe_allow_html=True
        )

    st.write("")

    # ==========================================
    # TICKET CARDS
    # ==========================================

    if tickets:

        for ticket in tickets:

            ticket_id = safe(ticket.get("ticket_id", "N/A"))
            summary = safe(
                ticket.get("summary", "No description available")
            )
            category = safe(ticket.get("category", "General"))
            priority = safe(
                ticket.get("priority", "Not specified")
            )

            priority_value = priority.upper()

            # Priority styling
            if priority_value == "P1":

                priority_color = "#FF8585"
                priority_background = "rgba(255,133,133,0.12)"
                priority_label = "P1 - Critical"

            elif priority_value == "P2":

                priority_color = "#EABB72"
                priority_background = "rgba(235,181,85,0.12)"
                priority_label = "P2 - Medium"

            elif priority_value == "P3":

                priority_color = "#72D6A0"
                priority_background = "rgba(114,214,160,0.12)"
                priority_label = "P3 - Low"

            else:

                priority_color = "#AAB9D3"
                priority_background = "rgba(170,185,211,0.12)"
                priority_label = priority

            render_html(f"""
                <div style="
                    background:#141E31;
                    border:1px solid #29364E;
                    border-radius:14px;
                    padding:21px 23px;
                    margin-bottom:15px;
                ">

                    <div style="
                        display:flex;
                        justify-content:space-between;
                        align-items:center;
                        flex-wrap:wrap;
                        gap:12px;
                        margin-bottom:18px;
                    ">

                        <div style="
                            color:#91A8FF;
                            font-size:11px;
                            font-weight:800;
                            letter-spacing:1px;
                        ">
                            {ticket_id}
                        </div>

                        <div style="
                            background:rgba(114,214,160,0.10);
                            border:1px solid rgba(114,214,160,0.17);
                            color:#72D6A0;
                            border-radius:20px;
                            padding:6px 12px;
                            font-size:10px;
                            font-weight:800;
                            letter-spacing:0.6px;
                        ">
                            ● OPEN
                        </div>

                    </div>

                    <div style="
                        color:#F0F3FA;
                        font-size:16px;
                        font-weight:650;
                        line-height:1.55;
                        margin-bottom:22px;
                    ">
                        {summary}
                    </div>

                    <div style="
                        border-top:1px solid rgba(148,163,184,0.12);
                        padding-top:17px;
                        display:flex;
                        flex-wrap:wrap;
                        gap:55px;
                    ">

                        <div>
                            <div style="
                                color:#8292AE;
                                font-size:10px;
                                font-weight:700;
                                letter-spacing:1px;
                                margin-bottom:7px;
                            ">
                                CATEGORY
                            </div>

                            <div style="
                                color:#DCE4F2;
                                font-size:13px;
                                font-weight:500;
                            ">
                                {category}
                            </div>
                        </div>

                        <div>
                            <div style="
                                color:#8292AE;
                                font-size:10px;
                                font-weight:700;
                                letter-spacing:1px;
                                margin-bottom:7px;
                            ">
                                PRIORITY
                            </div>

                            <div style="
                                display:inline-block;
                                background:{priority_background};
                                color:{priority_color};
                                border-radius:6px;
                                padding:5px 10px;
                                font-size:11px;
                                font-weight:750;
                            ">
                                {priority_label}
                            </div>
                        </div>

                    </div>
                </div>
            """)

    else:

        # ==========================================
        # EMPTY STATE
        # ==========================================

        render_html("""
            <div style="
                background:#141E31;
                border:1px solid #29364E;
                border-radius:15px;
                padding:55px 20px;
                text-align:center;
            ">

                <div style="
                    width:58px;
                    height:58px;
                    display:flex;
                    align-items:center;
                    justify-content:center;
                    margin:0 auto 17px;
                    background:rgba(114,214,160,0.10);
                    border:1px solid rgba(114,214,160,0.16);
                    border-radius:50%;
                    color:#72D6A0;
                    font-size:26px;
                ">
                    ✓
                </div>

                <div style="
                    color:#F1F4FA;
                    font-size:19px;
                    font-weight:700;
                ">
                    No open support requests
                </div>

                <div style="
                    color:#929FB8;
                    font-size:13px;
                    margin-top:9px;
                ">
                    You don't have any active IT support tickets right now.
                </div>

            </div>
        """)

    # ==========================================
    # AI ASSISTANCE SECTION
    # ==========================================

    st.write("")
    st.write("")

    render_html("""
        <div style="
            background:linear-gradient(
                110deg,
                #192746,
                #201D3E
            );
            border:1px solid rgba(130,158,255,0.22);
            border-radius:14px;
            padding:22px 24px;
        ">

            <div style="
                color:#F2F4FB;
                font-size:16px;
                font-weight:700;
            ">
                Need help resolving an issue?
            </div>

            <div style="
                color:#A7B4CC;
                font-size:13px;
                line-height:1.6;
                margin-top:7px;
            ">
                Get troubleshooting guidance from your AI Helpdesk Assistant
                before raising a support request.
            </div>

        </div>
    """)

    st.write("")

    if st.button(
        "✦  Open AI Helpdesk Assistant",
        key="tickets_ai_assistance",
        type="primary",
        use_container_width=True
    ):

        st.session_state.current_page = "AI Assistant"
        st.rerun()
