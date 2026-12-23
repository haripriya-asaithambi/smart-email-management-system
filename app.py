import os
from datetime import date

import pandas as pd
import requests
import streamlit as st
from dotenv import load_dotenv


# ==================================================
# CONFIGURATION
# ==================================================

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

load_dotenv(os.path.join(PROJECT_ROOT, ".env"))

API_URL = os.getenv(
    "API_BASE_URL",
    "http://127.0.0.1:8000"
).rstrip("/")

st.set_page_config(
    page_title="MailMind | Smart Email Workspace",
    page_icon="✉️",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ==================================================
# PREMIUM UI THEME
# ==================================================

st.markdown(
    """
    <style>

    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

    :root {
        --background: #F5F4FA;
        --surface: #FFFFFF;
        --primary: #7255D9;
        --primary-light: #EEE9FF;
        --navy: #191A35;
        --text: #252641;
        --muted: #777A95;
        --border: #E9E7F1;
        --green: #159B72;
        --red: #D94B62;
        --orange: #D88A32;
    }

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif !important;
    }

    .stApp {
        background: var(--background);
        color: var(--text);
    }

    [data-testid="stHeader"] {
        background: transparent;
    }

    .main .block-container {
        max-width: 1500px;
        padding: 2.2rem 3rem 3rem 3rem;
    }

    h1, h2, h3, h4 {
        font-family: 'Plus Jakarta Sans', sans-serif !important;
        color: var(--text) !important;
        font-weight: 800 !important;
    }

    h1 {
        font-size: 34px !important;
    }

    h2 {
        font-size: 27px !important;
    }

    h3 {
        font-size: 21px !important;
    }

    p, label, span, li {
        font-size: 14px;
    }

    [data-testid="stSidebar"] {
        background: var(--navy);
    }

    [data-testid="stSidebar"] * {
        color: #F5F3FF !important;
    }

    [data-testid="stSidebar"] [data-testid="stRadio"] label {
        font-size: 15px !important;
        font-weight: 600;
        padding: 5px 0;
    }

    [data-testid="stSidebar"] hr {
        border-color: #41415C;
    }

    .brand-box {
        padding: 22px 15px;
        margin-bottom: 20px;
        border-bottom: 1px solid #41415C;
    }

    .brand-name {
        color: #FFFFFF;
        font-family: 'Plus Jakarta Sans', sans-serif;
        font-size: 24px;
        font-weight: 800;
        letter-spacing: -1px;
    }

    .brand-subtitle {
        color: #B9B1DF;
        font-size: 12px;
        margin-top: 5px;
    }

    .page-caption {
        color: var(--muted);
        font-size: 15px;
        margin-top: -12px;
        margin-bottom: 27px;
        line-height: 1.7;
    }

    .hero-box {
        background: linear-gradient(120deg, #28264D, #5742A8);
        padding: 29px 32px;
        border-radius: 18px;
        margin-bottom: 27px;
        box-shadow: 0 9px 25px rgba(62, 49, 132, 0.16);
    }

    .hero-title {
        font-family: 'Plus Jakarta Sans', sans-serif;
        color: white;
        font-size: 27px;
        font-weight: 800;
        margin-bottom: 9px;
    }

    .hero-text {
        color: #E0DBFF;
        font-size: 14px;
        line-height: 1.7;
    }

    .metric-card {
        background: white;
        border: 1px solid var(--border);
        border-radius: 17px;
        padding: 23px;
        min-height: 153px;
        box-shadow: 0 5px 17px rgba(42, 37, 83, 0.045);
        border-bottom: 4px solid var(--accent);
        transition: 0.2s ease;
    }

    .metric-card:hover {
        transform: translateY(-4px);
        box-shadow: 0 10px 25px rgba(42, 37, 83, 0.09);
    }

    .metric-label {
        color: #777A95;
        font-size: 12px;
        font-weight: 800;
        letter-spacing: 1px;
        margin-bottom: 15px;
    }

    .metric-value {
        color: var(--accent);
        font-family: 'Plus Jakarta Sans', sans-serif;
        font-size: 38px;
        font-weight: 800;
        line-height: 1.2;
    }

    .metric-subtitle {
        color: #8B8DA3;
        font-size: 12px;
        margin-top: 10px;
    }

    .section-heading {
        font-family: 'Plus Jakarta Sans', sans-serif;
        color: var(--text);
        font-size: 20px;
        font-weight: 800;
        margin-top: 15px;
        margin-bottom: 16px;
    }

    .report-card {
        background: white;
        border: 1px solid var(--border);
        border-radius: 15px;
        padding: 23px;
        margin: 12px 0;
        box-shadow: 0 4px 15px rgba(42, 37, 83, 0.04);
    }

    .report-label {
        color: var(--primary);
        font-size: 11px;
        font-weight: 800;
        letter-spacing: 1px;
        margin-bottom: 10px;
    }

    .report-text {
        color: #333550;
        font-size: 15px;
        line-height: 1.8;
    }

    .status-connected {
        display: inline-block;
        background: #DDF8ED;
        color: #087B56;
        padding: 9px 15px;
        border-radius: 30px;
        font-size: 12px;
        font-weight: 800;
    }

    .status-pending {
        background: #FFF1D9;
        color: #A96610;
        padding: 6px 12px;
        border-radius: 20px;
        font-weight: 700;
        font-size: 12px;
    }

    .status-completed {
        background: #DDF8ED;
        color: #087B56;
        padding: 6px 12px;
        border-radius: 20px;
        font-weight: 700;
        font-size: 12px;
    }

    div.stButton > button {
        background: var(--primary);
        color: white;
        border: none;
        border-radius: 9px;
        min-height: 43px;
        font-size: 14px;
        font-weight: 700;
        transition: 0.2s;
    }

    div.stButton > button:hover {
        background: #5D42C2;
        color: white;
        border: none;
        transform: translateY(-1px);
    }

    div[data-testid="stFormSubmitButton"] button {
        background: var(--primary);
        color: white;
        border-radius: 9px;
        min-height: 48px;
        font-weight: 800;
        border: none;
    }

    input, textarea {
        background: white !important;
        color: #252641 !important;
        border-radius: 9px !important;
        font-size: 14px !important;
    }

    input::placeholder, textarea::placeholder {
        color: #999BB0 !important;
    }

    div[data-baseweb="select"] {
        background: white;
    }

    [data-testid="stExpander"] {
        background: white;
        border: 1px solid var(--border);
        border-radius: 13px;
        margin-bottom: 12px;
    }

    [data-testid="stDataFrame"] {
        border: 1px solid var(--border);
        border-radius: 12px;
        overflow: hidden;
    }

    [data-testid="stFileUploader"] {
        background: white;
        border: 1px dashed #B9A9F3;
        border-radius: 14px;
        padding: 20px;
    }

    hr {
        border-color: var(--border);
    }

    .footer {
        text-align: center;
        color: #9293A9;
        font-size: 12px;
        padding: 30px 0 10px;
    }

    </style>
    """,
    unsafe_allow_html=True,
)


# ==================================================
# API FUNCTIONS
# ==================================================

def api_request(method, endpoint, **kwargs):
    try:
        response = requests.request(
            method,
            f"{API_URL}{endpoint}",
            timeout=30,
            **kwargs
        )

        if response.status_code >= 400:
            try:
                detail = response.json().get(
                    "detail",
                    response.text
                )
            except Exception:
                detail = response.text

            return None, str(detail)

        if response.status_code == 204 or not response.content:
            return {}, None

        return response.json(), None

    except requests.exceptions.ConnectionError:
        return None, "Cannot connect to FastAPI backend."

    except requests.exceptions.Timeout:
        return None, "Backend request timed out."

    except requests.exceptions.RequestException as error:
        return None, str(error)

    except ValueError:
        return None, "Invalid backend response."


def extract_list(data):
    if isinstance(data, list):
        return data

    if isinstance(data, dict):
        for key in ("value", "items", "results", "data"):
            if isinstance(data.get(key), list):
                return data[key]

    return []


def load_emails():
    data, error = api_request("GET", "/emails")

    if error:
        st.error(error)
        return []

    return extract_list(data)


def load_tasks():
    data, error = api_request("GET", "/tasks")

    if error:
        st.error(error)
        return []

    return extract_list(data)


def display_dataframe(data):
    if data:
        st.dataframe(
            pd.DataFrame(data),
            use_container_width=True,
            hide_index=True,
        )
    else:
        st.info("No records available.")


def section_title(title, subtitle=None):
    st.markdown(
        f'<div class="section-heading">{title}</div>',
        unsafe_allow_html=True,
    )

    if subtitle:
        st.caption(subtitle)


# ==================================================
# HEADER
# ==================================================

header_left, header_right = st.columns([4, 1])

with header_left:
    st.markdown(
        """
        <div style="margin-bottom:8px;">
            <span style="
                color:#7255D9;
                font-size:12px;
                font-weight:800;
                letter-spacing:1.5px;">
                INTELLIGENT EMAIL WORKSPACE
            </span>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.title("MailMind")

    st.markdown(
        '<p class="page-caption">'
        'Your emails, priorities and action items — organized in one place.'
        '</p>',
        unsafe_allow_html=True,
    )

with header_right:
    st.write("")

    if st.button("↻ Refresh Data", use_container_width=True):
        st.rerun()


# ==================================================
# BACKEND STATUS
# ==================================================

health, health_error = api_request("GET", "/health")

if health_error:
    st.error(
        "Backend disconnected. Start your FastAPI server."
    )
    st.stop()

demo_mode = health.get("demo_mode", True)

if demo_mode:
    st.warning("Backend connected — Demo mode is active.")
else:
    st.markdown(
        '<span class="status-connected">'
        '● BACKEND CONNECTED'
        '</span>',
        unsafe_allow_html=True,
    )

st.write("")


# ==================================================
# SIDEBAR
# ==================================================

st.sidebar.markdown(
    """
    <div class="brand-box">
        <div class="brand-name">✉ MailMind</div>
        <div class="brand-subtitle">
            SMART EMAIL MANAGEMENT
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.sidebar.caption("WORKSPACE")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Inbox",
        "Tasks",
        "Add Email",
        "Upload Emails",
    ],
    label_visibility="collapsed",
)

st.sidebar.divider()

st.sidebar.caption("AI-POWERED EMAIL WORKSPACE")
st.sidebar.caption("Organize • Analyze • Execute")


# ==================================================
# LOAD DATA
# ==================================================

emails = load_emails()
tasks = load_tasks()


# ==================================================
# DASHBOARD
# ==================================================

if page == "Dashboard":

    st.markdown(
        """
        <div class="hero-box">
            <div class="hero-title">
                Your Email Command Center
            </div>
            <div class="hero-text">
                Monitor your inbox, discover important tasks
                and stay ahead of every deadline.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    total_emails = len(emails)
    total_tasks = len(tasks)

    high_priority = sum(
        1 for email in emails
        if str(email.get("priority", "")).lower() == "high"
    )

    pending_tasks = sum(
        1 for task in tasks
        if str(task.get("status", "")).lower() == "pending"
    )

    completed_tasks = sum(
        1 for task in tasks
        if str(task.get("status", "")).lower() == "completed"
    )

    metrics = [
        ("TOTAL EMAILS", total_emails, "Processed emails", "#7255D9"),
        ("TOTAL TASKS", total_tasks, "Extracted action items", "#2686C8"),
        ("HIGH PRIORITY", high_priority, "Requires attention", "#D94B62"),
        ("PENDING TASKS", pending_tasks, "Awaiting completion", "#D88A32"),
    ]

    columns = st.columns(4)

    for col, (label, value, subtitle, accent) in zip(columns, metrics):
        with col:
            st.markdown(
                f"""
                <div class="metric-card" style="--accent:{accent}">
                    <div class="metric-label">{label}</div>
                    <div class="metric-value">{value}</div>
                    <div class="metric-subtitle">{subtitle}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.write("")
    st.write("")

    left, right = st.columns(2)

    with left:
        section_title("Email Categories", "Distribution of processed emails")

        if emails:
            categories = {}

            for email in emails:
                category = email.get("category") or "Others"
                categories[category] = categories.get(category, 0) + 1

            category_df = pd.DataFrame(
                list(categories.items()),
                columns=["Category", "Emails"],
            )

            st.bar_chart(
                category_df.set_index("Category")
            )
        else:
            st.info("No category data available.")

    with right:
        section_title("Task Overview", "Track your task progress")

        if tasks:
            statuses = {}

            for task in tasks:
                status = task.get("status") or "Pending"
                statuses[status] = statuses.get(status, 0) + 1

            status_df = pd.DataFrame(
                list(statuses.items()),
                columns=["Status", "Tasks"],
            )

            st.bar_chart(
                status_df.set_index("Status")
            )
        else:
            st.info("No task data available.")

    st.divider()

    section_title("Recent Emails", "Your latest processed messages")

    if emails:
        recent = sorted(
            emails,
            key=lambda item: str(item.get("created_at", "")),
            reverse=True,
        )[:10]

        recent_data = [
            {
                "Sender": email.get("sender", ""),
                "Subject": email.get("subject", ""),
                "Category": email.get("category", ""),
                "Priority": email.get("priority", ""),
                "Status": email.get("processing_status", ""),
            }
            for email in recent
        ]

        display_dataframe(recent_data)

    else:
        st.info("Your inbox is currently empty.")


# ==================================================
# INBOX
# ==================================================

elif page == "Inbox":

    st.title("Your Inbox")

    st.markdown(
        '<p class="page-caption">'
        'Explore processed emails and inspect their analysis reports.'
        '</p>',
        unsafe_allow_html=True,
    )

    if not emails:
        st.info("No emails available. Add an email to get started.")

    else:
        search_text = st.text_input(
            "Search",
            placeholder="Search by sender or subject...",
        )

        categories = sorted({
            email.get("category") or "Others"
            for email in emails
        })

        selected_category = st.selectbox(
            "Category",
            ["All Categories"] + categories,
        )

        filtered_emails = []

        for email in emails:
            sender = str(email.get("sender", ""))
            subject = str(email.get("subject", ""))
            category = email.get("category") or "Others"

            matches_search = (
                search_text.lower() in sender.lower()
                or search_text.lower() in subject.lower()
            )

            matches_category = (
                selected_category == "All Categories"
                or category == selected_category
            )

            if matches_search and matches_category:
                filtered_emails.append(email)

        st.caption(f"{len(filtered_emails)} emails found")

        for email in filtered_emails:

            email_id = email.get("id")
            subject = email.get("subject") or "No Subject"
            sender = email.get("sender") or "Unknown Sender"
            priority = email.get("priority") or "Not assigned"

            with st.expander(
                f"✉  {subject}     |     {priority}"
            ):

                st.write(f"**From:** {sender}")
                st.write(f"**Category:** {email.get('category', 'Others')}")
                st.write(f"**Priority:** {priority}")

                if email.get("priority_reason"):
                    st.write(
                        f"**Priority Reason:** "
                        f"{email.get('priority_reason')}"
                    )

                st.divider()

                st.markdown("#### AI Analysis / Email Summary")

                if email.get("summary"):
                    st.markdown(
                        f"""
                        <div class="report-card">
                            <div class="report-label">
                                EMAIL SUMMARY
                            </div>
                            <div class="report-text">
                                {email.get("summary")}
                            </div>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )
                else:
                    st.info("No summary available.")

                if st.button(
                    "View Full Email & Tasks",
                    key=f"view_email_{email_id}",
                ):

                    details, error = api_request(
                        "GET",
                        f"/emails/{email_id}",
                    )

                    if error:
                        st.error(error)

                    elif details:

                        st.markdown("### Full Email Details")

                        st.write(f"**Sender:** {details.get('sender', '')}")
                        st.write(f"**Subject:** {details.get('subject', '')}")
                        st.write(f"**Received:** {details.get('received_date', '')}")

                        st.markdown("#### Original Message")

                        st.text_area(
                            "Email Content",
                            value=details.get("body", ""),
                            height=180,
                            disabled=True,
                            key=f"email_body_{email_id}",
                        )

                        st.markdown("#### Extracted Tasks")

                        extracted_tasks = details.get("tasks", [])

                        if extracted_tasks:
                            display_dataframe(extracted_tasks)
                        else:
                            st.info("No actionable tasks extracted.")


# ==================================================
# TASK MANAGEMENT
# ==================================================

elif page == "Tasks":

    st.title("Task Management")

    st.markdown(
        '<p class="page-caption">'
        'Manage extracted actions, deadlines and task progress.'
        '</p>',
        unsafe_allow_html=True,
    )

    if not tasks:
        st.info("No tasks available yet.")

    else:
        status_options = sorted({
            task.get("status") or "Pending"
            for task in tasks
        })

        selected_status = st.selectbox(
            "Filter tasks",
            ["All Tasks"] + status_options,
        )

        filtered_tasks = [
            task for task in tasks
            if selected_status == "All Tasks"
            or task.get("status") == selected_status
        ]

        st.caption(f"{len(filtered_tasks)} tasks found")

        for task in filtered_tasks:

            task_id = task.get("id")
            description = task.get("description") or "No description"
            status = task.get("status") or "Pending"

            with st.container(border=True):

                col1, col2 = st.columns([4, 1])

                with col1:
                    st.markdown(f"**{description}**")

                    st.caption(
                        f"Email ID: {task.get('email_id', 'N/A')}"
                    )

                    st.caption(
                        f"Responsible Person: "
                        f"{task.get('responsible_person') or 'Not specified'}"
                    )

                    st.caption(
                        f"Deadline: "
                        f"{task.get('deadline') or 'Not specified'}"
                    )

                with col2:

                    if status.lower() == "completed":
                        st.success("Completed")
                    else:
                        st.warning("Pending")

                        if st.button(
                            "Mark Completed",
                            key=f"complete_task_{task_id}",
                        ):

                            result, error = api_request(
                                "PATCH",
                                f"/tasks/{task_id}",
                                params={"status": "Completed"},
                            )

                            if error:
                                st.error(error)
                            else:
                                st.success("Task completed.")
                                st.rerun()


# ==================================================
# ADD EMAIL
# ==================================================

elif page == "Add Email":

    st.title("Add New Email")

    st.markdown(
        '<p class="page-caption">'
        'Submit an email for automatic analysis and task extraction.'
        '</p>',
        unsafe_allow_html=True,
    )

    with st.form("add_email_form", clear_on_submit=True):

        st.markdown("### Email Information")

        sender = st.text_input(
            "Sender Email",
            placeholder="manager@example.com",
        )

        subject = st.text_input(
            "Email Subject",
            placeholder="Enter email subject",
        )

        body = st.text_area(
            "Email Content",
            placeholder="Paste the complete email content here...",
            height=230,
        )

        received_date = st.date_input(
            "Received Date",
            value=date.today(),
        )

        submitted = st.form_submit_button(
            "Analyze Email",
            use_container_width=True,
        )

        if submitted:

            if not sender.strip() or not subject.strip() or not body.strip():
                st.warning("Please complete all required fields.")

            else:

                payload = {
                    "sender": sender.strip(),
                    "subject": subject.strip(),
                    "body": body.strip(),
                    "received_date": received_date.isoformat(),
                }

                with st.spinner("Processing your email..."):

                    result, error = api_request(
                        "POST",
                        "/emails",
                        json=payload,
                    )

                if error:
                    st.error(error)

                else:
                    st.success("Email analyzed and submitted successfully.")

                    st.markdown("### Analysis Report")

                    if isinstance(result, dict):

                        st.markdown(
                            f"""
                            <div class="report-card">
                                <div class="report-label">
                                    EMAIL CATEGORY
                                </div>
                                <div class="report-text">
                                    {result.get("category", "Not available")}
                                </div>
                            </div>
                            """,
                            unsafe_allow_html=True,
                        )

                        st.markdown(
                            f"""
                            <div class="report-card">
                                <div class="report-label">
                                    EMAIL SUMMARY
                                </div>
                                <div class="report-text">
                                    {result.get("summary", "Not available")}
                                </div>
                            </div>
                            """,
                            unsafe_allow_html=True,
                        )

                        st.write("**Priority:**", result.get("priority", "Not available"))

                        st.write(
                            "**Priority Reason:**",
                            result.get("priority_reason", "Not available")
                        )

                        st.write("**Extracted Tasks**")

                        extracted = result.get("tasks", [])

                        if extracted:
                            display_dataframe(extracted)
                        else:
                            st.info("No actionable tasks found.")

                    else:
                        st.json(result)


# ==================================================
# UPLOAD EMAILS
# ==================================================

elif page == "Upload Emails":

    st.title("Bulk Email Upload")

    st.markdown(
        '<p class="page-caption">'
        'Import multiple emails using CSV or JSON files.'
        '</p>',
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="report-card">
            <div class="report-label">
                SUPPORTED FILE FORMATS
            </div>
            <div class="report-text">
                Upload CSV or JSON files containing email records.
                Your backend will process the uploaded emails.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    uploaded_file = st.file_uploader(
        "Choose your email dataset",
        type=["csv", "json"],
    )

    if uploaded_file:

        st.success(f"Selected: {uploaded_file.name}")

        if st.button(
            "Upload and Analyze Emails",
            use_container_width=True,
        ):

            files = {
                "file": (
                    uploaded_file.name,
                    uploaded_file.getvalue(),
                    uploaded_file.type or "application/octet-stream",
                )
            }

            with st.spinner("Processing uploaded emails..."):

                result, error = api_request(
                    "POST",
                    "/emails/upload",
                    files=files,
                )

            if error:
                st.error(error)

            else:
                st.success("Upload completed successfully.")

                st.markdown("### Upload Report")
                st.json(result)


# ==================================================
# FOOTER
# ==================================================

st.divider()

st.markdown(
    """
    <div class="footer">
        MAILMIND · SMART EMAIL MANAGEMENT SYSTEM
        <br><br>
        Intelligent Email Analysis | Task Tracking | Productivity
    </div>
    """,
    unsafe_allow_html=True,
)