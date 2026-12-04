
import streamlit as st

from streamlit_cookies_controller import CookieController

from auth.authentication import (
    create_employee_table,
    seed_employee_directory,
    get_employee_profile,
    validate_login_session,
    revoke_login_session
)

from ui.styles import load_css
from ui.login import render_login
from ui.sidebar import render_sidebar
from ui.dashboard import render_dashboard
from ui.chat import render_chat
from ui.tickets import render_tickets


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="HelpDeskAI",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# INITIALIZATION
# ==========================================

load_css()

create_employee_table()
seed_employee_directory()

cookie_controller = CookieController(key="helpdesk_cookies")

if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

if "employee_id" not in st.session_state:
    st.session_state.employee_id = None

if "session_token" not in st.session_state:
    st.session_state.session_token = None

if "current_page" not in st.session_state:
    st.session_state.current_page = "Dashboard"

if "skip_cookie_restore" not in st.session_state:
    st.session_state.skip_cookie_restore = False


# ==========================================
# RESTORE LOGIN FROM BROWSER COOKIE
# ==========================================

cookie_token = st.context.cookies.get("helpdesk_session")

if not st.session_state.authenticated:

    if not st.session_state.skip_cookie_restore and cookie_token:

        employee_username = validate_login_session(cookie_token)

        if employee_username:

            st.session_state.authenticated = True
            st.session_state.employee_id = employee_username
            st.session_state.session_token = cookie_token

        else:

            cookie_controller.remove("helpdesk_session")

    # Keep skipping cookie restoration after logout
    # until a fresh login succeeds.


# ==========================================
# LOGIN PAGE
# ==========================================

if not st.session_state.authenticated:

    render_login(cookie_controller)
    st.stop()


# ==========================================
# LOAD EMPLOYEE PROFILE
# ==========================================

employee_username = st.session_state.employee_id

employee = get_employee_profile(employee_username)

if not employee:

    revoke_login_session(st.session_state.session_token)
    cookie_controller.remove("helpdesk_session")

    st.session_state.authenticated = False
    st.session_state.employee_id = None
    st.session_state.session_token = None

    st.error("Employee account not found. Please log in again.")
    st.rerun()


# ==========================================
# LOAD EMPLOYEE CONTEXT
# ==========================================

from services.chatbot_service import get_employee_context

employee, employee_context = get_employee_context(employee_username)

if not employee:

    revoke_login_session(st.session_state.session_token)
    cookie_controller.remove("helpdesk_session")

    st.session_state.authenticated = False
    st.session_state.employee_id = None
    st.session_state.session_token = None

    st.error("Unable to load employee profile.")
    st.rerun()


# ==========================================
# SIDEBAR
# ==========================================

current_page = render_sidebar(
    employee,
    cookie_controller
)


# ==========================================
# PAGE ROUTING
# ==========================================

if current_page == "Dashboard":

    render_dashboard(employee)

elif current_page == "AI Assistant":

    render_chat(
        employee=employee,
        employee_context=employee_context
    )

elif current_page == "My Tickets":

    render_tickets(employee)

else:

    st.session_state.current_page = "Dashboard"
    st.rerun()
