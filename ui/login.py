
import streamlit as st
import textwrap

from auth.authentication import (
    login_employee,
    register_employee,
    create_login_session
)


SESSION_COOKIE = "helpdesk_session"
SESSION_MAX_AGE = 30 * 24 * 60 * 60


# ==========================================
# HTML RENDERING HELPER
# ==========================================

def render_html(content):
    html = textwrap.dedent(content).strip()
    st.html(html)


# ==========================================
# LOGIN PAGE
# ==========================================

def render_login(cookie_controller):

    if "login_mode" not in st.session_state:
        st.session_state.login_mode = "login"

    if "login_message" not in st.session_state:
        st.session_state.login_message = None

    if "session_token" not in st.session_state:
        st.session_state.session_token = None

    # ==========================================
    # PAGE LAYOUT
    # ==========================================

    left, right = st.columns([1.1, 1], gap="large")

    # ==========================================
    # LEFT BRANDING PANEL
    # ==========================================

    with left:

        render_html("""
            <div style="
                min-height:540px;
                padding:45px 35px;
                border-radius:24px;
                background:
                    radial-gradient(
                        circle at 90% 10%,
                        rgba(135,95,255,0.45),
                        transparent 35%
                    ),
                    linear-gradient(
                        145deg,
                        #172C55,
                        #10182D 75%
                    );
                border:1px solid rgba(255,255,255,0.10);
                display:flex;
                flex-direction:column;
                justify-content:space-between;
                box-sizing:border-box;
            ">

                <div>

                    <div style="
                        font-size:25px;
                        font-weight:800;
                        color:white;
                        letter-spacing:-1px;
                    ">
                        <span style="color:#829EFF;">✦</span>
                        HelpDesk<span style="color:#829EFF;">AI</span>
                    </div>

                    <div style="
                        color:#9BAFD5;
                        font-size:12px;
                        margin-top:8px;
                        letter-spacing:2px;
                    ">
                        INTELLIGENT IT SUPPORT
                    </div>

                </div>

                <div style="margin-top:90px; margin-bottom:70px;">

                    <div style="
                        color:#8EA9FF;
                        font-size:13px;
                        font-weight:600;
                        letter-spacing:2px;
                        margin-bottom:15px;
                    ">
                        YOUR DIGITAL IT COMPANION
                    </div>

                    <div style="
                        font-size:39px;
                        line-height:1.2;
                        font-weight:800;
                        color:#FFFFFF;
                        letter-spacing:-1.5px;
                    ">
                        IT support,<br>
                        <span style="color:#8EA9FF;">
                            reimagined.
                        </span>
                    </div>

                    <p style="
                        color:#AAB9D5;
                        font-size:14px;
                        line-height:1.8;
                        margin-top:20px;
                        max-width:390px;
                    ">
                        Resolve technical issues, get intelligent
                        troubleshooting assistance and track your
                        support requests — all in one place.
                    </p>

                </div>

                <div style="
                    border-top:1px solid rgba(255,255,255,0.12);
                    padding-top:20px;
                    color:#8798B8;
                    font-size:12px;
                ">
                    POWERED BY AI · BUILT FOR YOUR WORKPLACE
                </div>

            </div>
        """)

    # ==========================================
    # RIGHT LOGIN / REGISTRATION PANEL
    # ==========================================

    with right:

        render_html("""
            <div style="padding:35px 15px 5px 15px;">

                <div style="
                    color:#829EFF;
                    font-size:12px;
                    font-weight:700;
                    letter-spacing:2px;
                ">
                    EMPLOYEE PORTAL
                </div>

                <div style="
                    color:#FFFFFF;
                    font-size:30px;
                    font-weight:800;
                    margin-top:15px;
                ">
                    Welcome aboard.
                </div>

                <div style="
                    color:#929FB8;
                    font-size:14px;
                    margin-top:8px;
                ">
                    Access your personalized IT support workspace.
                </div>

            </div>
        """)

        st.write("")

        # ==========================================
        # DISPLAY LOGIN MESSAGES
        # ==========================================

        if st.session_state.login_message:

            message_type, message = st.session_state.login_message

            if message_type == "success":
                st.success(message)
            else:
                st.error(message)

            st.session_state.login_message = None

        # ==========================================
        # LOGIN FORM
        # ==========================================

        if st.session_state.login_mode == "login":

            st.markdown("#### Sign in to your account")

            with st.form("employee_login_form"):

                employee_username = st.text_input(
                    "Employee Username",
                    placeholder="e.g. amit.s"
                )

                password = st.text_input(
                    "Password",
                    type="password",
                    placeholder="Enter your password"
                )

                st.write("")

                submitted = st.form_submit_button(
                    "Sign in  →",
                    use_container_width=True
                )

                if submitted:

                    employee_username = employee_username.strip().lower()

                    if not employee_username or not password:

                        st.error(
                            "Please enter your employee username and password."
                        )

                    elif login_employee(employee_username, password):

                        # Create persistent database session
                        token = create_login_session(employee_username)

                        # Store token in browser cookie
                        cookie_controller.set(
                            SESSION_COOKIE,
                            token,
                            max_age=SESSION_MAX_AGE
                        )

                        # Restore current Streamlit session
                        st.session_state.authenticated = True
                        st.session_state.skip_cookie_restore = False
                        st.session_state.employee_id = employee_username
                        st.session_state.session_token = token
                        st.session_state.login_message = None
                        st.session_state.current_page = "Dashboard"

                        st.rerun()

                    else:

                        st.error(
                            "Invalid employee username or password. "
                            "Please try again."
                        )

            render_html("""
                <div style="
                    text-align:center;
                    color:#8491AA;
                    font-size:12px;
                    margin-top:20px;
                ">
                    Your workplace support, just one sign-in away.
                </div>
            """)

            if st.button(
                "New here? Create an account",
                use_container_width=True
            ):

                st.session_state.login_mode = "register"
                st.session_state.login_message = None
                st.rerun()

        # ==========================================
        # REGISTRATION FORM
        # ==========================================

        else:

            st.markdown("#### Create your employee account")

            st.caption(
                "Use your registered company employee username to get started."
            )

            with st.form("employee_registration_form"):

                employee_username = st.text_input(
                    "Employee Username",
                    placeholder="e.g. amit.s"
                )

                password = st.text_input(
                    "Create password",
                    type="password",
                    placeholder="Minimum 8 characters"
                )

                confirm_password = st.text_input(
                    "Confirm password",
                    type="password",
                    placeholder="Re-enter your password"
                )

                st.write("")

                submitted = st.form_submit_button(
                    "Create account  →",
                    use_container_width=True
                )

                if submitted:

                    employee_username = employee_username.strip().lower()

                    if not employee_username or not password or not confirm_password:

                        st.error("Please complete all fields.")

                    elif len(password) < 8:

                        st.error(
                            "Your password must contain at least 8 characters."
                        )

                    elif password != confirm_password:

                        st.error("Passwords do not match.")

                    else:

                        try:

                            registered = register_employee(
                                employee_username,
                                password
                            )

                            if registered:

                                st.session_state.login_mode = "login"

                                st.session_state.login_message = (
                                    "success",
                                    "Account created successfully! "
                                    "You can now sign in."
                                )

                                st.rerun()

                            else:

                                st.error(
                                    "Registration unsuccessful. "
                                    "Check your employee username or whether "
                                    "your account is already registered."
                                )

                        except Exception as error:

                            st.error(
                                "Unable to create your account. "
                                "Please try again."
                            )

                            print(f"Registration error: {error}")

            if st.button(
                "← Back to sign in",
                use_container_width=True
            ):

                st.session_state.login_mode = "login"
                st.session_state.login_message = None
                st.rerun()
