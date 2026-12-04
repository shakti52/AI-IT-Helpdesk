
import streamlit as st
import textwrap
import html

from auth.authentication import revoke_login_session


def render_html(content):
    st.html(textwrap.dedent(content).strip())


def render_sidebar(employee, cookie_controller):

    if "current_page" not in st.session_state:
        st.session_state.current_page = "Dashboard"

    with st.sidebar:

        # Branding
        render_html("""
            <div style="
                padding:15px 5px 25px;
                border-bottom:1px solid rgba(255,255,255,0.1);
                margin-bottom:20px;
            ">
                <div style="
                    font-size:23px;
                    font-weight:800;
                    color:white;
                ">
                    <span style="color:#829EFF;">✦</span>
                    HelpDesk<span style="color:#829EFF;">AI</span>
                </div>

                <div style="
                    color:#8497B9;
                    font-size:10px;
                    letter-spacing:2px;
                    margin-top:7px;
                ">
                    INTELLIGENT IT SUPPORT
                </div>
            </div>
        """)

        # Navigation
        st.caption("WORKSPACE")

        pages = [
            ("Dashboard", "⌂"),
            ("AI Assistant", "✦"),
            ("My Tickets", "▤")
        ]

        for page, icon in pages:

            active = st.session_state.current_page == page

            if st.button(
                f"{icon}  {page}",
                key=f"nav_{page}",
                use_container_width=True,
                type="primary" if active else "secondary"
            ):
                st.session_state.current_page = page
                st.rerun()

        st.divider()

        # Employee profile
        st.caption("SIGNED IN AS")

        name = html.escape(str(employee["name"]))
        department = html.escape(str(employee["department"]))
        username = html.escape(str(employee["username"]))

        render_html(f"""
            <div style="
                background:rgba(130,158,255,0.10);
                border:1px solid rgba(130,158,255,0.18);
                border-radius:14px;
                padding:15px;
            ">
                <div style="
                    color:white;
                    font-size:15px;
                    font-weight:700;
                ">
                    {name}
                </div>

                <div style="
                    color:#9BAFD5;
                    font-size:12px;
                    margin-top:5px;
                ">
                    {department}
                </div>

                <div style="
                    color:#829EFF;
                    font-size:11px;
                    margin-top:8px;
                ">
                    {username}
                </div>
            </div>
        """)

        st.write("")

        # Logout
        if st.button(
            "↪  Sign out",
            key="logout_button",
            use_container_width=True
        ):

            session_token = st.session_state.get("session_token")

            if session_token:
                revoke_login_session(session_token)

            cookie_controller.remove("helpdesk_session")

            st.session_state.skip_cookie_restore = True

            st.session_state.authenticated = False
            st.session_state.employee_id = None
            st.session_state.session_token = None
            st.session_state.current_page = "Dashboard"
            st.session_state.login_mode = "login"
            st.session_state.login_message = None

            st.rerun()

    return st.session_state.current_page
