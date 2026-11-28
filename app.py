import streamlit as st

from groq import (
    Groq,
    AuthenticationError,
    RateLimitError,
    APIConnectionError,
    APIError
)

from prompts import SYSTEM_PROMPT

st.set_page_config(
    page_title="CS Mentor",
    page_icon="🖥️",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css/2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #0b1020;
    color: #e5e7eb;
}

/* Hide Streamlit branding */
#MainMenu, footer {
    visibility: hidden;
}

/* Main content */

.block-container {
    max-width: 1050px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Sidebar */

section[data-testid="stsidebar"] {
    background: #11182b;
    border-right: 1px solid #27314a;
}

section[data-testid="stSidebar"].block-container {
    padding-top: 2rem;
}

/* Brand */

.brand {
    font-size: 27px;
    font-weight: 800;
    letter-spacing: -1px;
    background: linear-gradient(
        90deg, #818cf8, #c084fc
    );
    .webkit-background-clip: text;
    webkit-text-fill-color: transparent;
}

.brand-subtitle {
    color: #94a368;
    font-size: 13px;
    margin-top: -5px;
}

/* Hero */

.hero {
    text-align: center;
    padding: 65px 20px 35px, 20px;
}

.hero-icon {
    font-size: 48px;
    margin-bottom: 15px;
}

.hero h1 {
    font-size: 43px;
    font-weight: 800;
    letter-spacing: -2px;
    color: #f8fafc;
    margin-bottom: 10px;
}

.hero p {
    font-size: 10px;
    color: #94a3b8;
}

/* Cards */

.info-card {
    background: #151e33;
    border: 1px solid #293651;
    padding: 20px;
    border-radius: 15px;
    min-height: 120px;
}

.info-card h4 {
    color: #c4b5fd;
    margin-bottom: 8px;
    font-size: 15px;
}

.info-card p {
    color: #a5b4cc;
    font-size: 13px;
}

/* Buttons */

.stButton > button {
    border-radius: 10px;
    border: 1px solid #33415f;
    background: #151e33;
    color: #e2e8f0;
    transition: all 0.2s ease;
}

.stButton > button:hover {
    border-color: #818cf8;
    color: #c4b5fd;
    background: #202b45;
}

/* Chat Input */

.stChatInput {
    border: 1px solid #374563;
    border-radius: 10px;
}

/* Dividers */
hr {
    border-color: #293651;
}

</style>
""", unsafe_allow_html=True)

st.title("🖥️ CS Mentor")

st.caption(
    "Your personal AI Computer Science Tutor"
)

try:
    api_key = st.secrets["GROQ_API_KEY"]
    model = st.secrets["GROQ_MODEL"]

    client = Groq(
        api_key=api_key,
        timeout=30.0,
        max_retries=2
    )
except Exception as e:
    st.error("API configuration is missing or invalid.")
    st.exception(e)
    st.stop()

if "messages" not in st.session_state:
    st.session_state.messages = []

if "pending_prompt" not in st.session_state:
    st.session_state.pending_prompt = None

def generate_response(messages):

    api_messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ] + messages

    completion = client.chat.completions.create(
        model=model,
        messages=api_messages,
        temperature=0.3,
        max_completion_tokens=2048
    )

    response = completion.choices[0].message.content

    if not response:
        raise ValueError("Empty model response")

    return response

with st.sidebar:

    st.markdown(
        '<div class="brand">✦ CS Mentor</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="brand-subtitle">YOUR AI LEARNING COMPANION</div>',
        unsafe_allow_html=True
    )

    st.divider()

    st.markdown("### Workspace")

    if st.button(
        "＋  New conversation",
        use_container_width=True
    ):
        st.session_state.messages = []
        st.session_state.pending_prompt = None
        st.rerun()

    st.divider()

    st.markdown("### About")

    st.caption(
        "An AI-powered Computer Science tutor "
        "designed to make complex concepts easier "
        "to understand."
    )

    st.divider()

    st.markdown("### Model information")

    st.markdown("**Provider**")
    st.caption("Groq API")

    st.markdown("**Language model**")
    st.caption(model)

    st.markdown("**Temperature**")
    st.caption("0.3")

    st.markdown("**Maximum completion tokens**")
    st.caption("2048")

    st.divider()

    st.markdown("### Specializations")

    subjects = [
        "Programming",
        "Data Structures",
        "Databases & SQL",
        "Artificial Intelligence",
        "Machine Learning",
        "Web Development"
    ]

    for subject in subjects:
        st.markdown(f"• {subject}")

    st.divider()

    st.caption("CS Mentor · Built with Python and Groq")

st.markdown(
    """
    <div style="
        display:flex;
        justify-content:space-between;
        align-items:center;
        padding-bottom:15px;
        border-bottom:1px solid #293651;
    ">
        <div>
            <span style="font-size:13px;color:#94a3b8;">
                LEARNING WORKSPACE
            </span>
            <div style="font-size:19px;font-weight:700;">
                Computer Science Tutor
            </div>
        </div>
        <div style="
            background:#142b2a;
            color:#6ee7b7;
            border:1px solid #22534a;
            padding:7px 12px;
            border-radius:20px;
            font-size:12px;
        ">
            ● AI Ready
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

if not st.session_state.messages:

    st.markdown(
        """
        <div class="hero">
            <div class="hero-icon">✦</div>
            <h1>Learn without limits.</h1>
            <p>
                Your personal AI Computer Science tutor.
                <br>
                Ask questions, explore ideas and master concepts.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("### Explore what you can learn")

    col1, col2, col3 = st.columns(3)

    suggestions = [
        ("💻", "Programming",
         "Explain object-oriented programming with Python examples."),

        ("🧠", "Artificial Intelligence",
         "How do neural networks learn from data?"),

        ("🗄️", "Databases",
         "Explain SQL joins with practical examples."),

        ("⚙️", "Algorithms",
         "Explain binary search and its time complexity."),

        ("🌐", "Web Development",
         "How do APIs work in web development?"),

        ("📊", "Machine Learning",
         "What is the difference between supervised and unsupervised learning?")
    ]

    columns = [col1, col2, col3]

    for i, (emoji, title, question) in enumerate(suggestions):

        with columns[i % 3]:

            st.markdown(
                f"""
                <div class="info-card">
                    <h4>{emoji} {title}</h4>
                    <p>{question}</p>
                </div>
                """,
                unsafe_allow_html=True
            )

            if st.button(
                "Explore →",
                key=f"suggestion_{i}",
                use_container_width=True
            ):
                st.session_state.pending_prompt = question
                st.rerun()

for message in st.session_state.messages:

    with st.chat_message(
        message["role"],
        avatar="🧑‍💻" if message["role"] == "user" else "🤖"
    ):

        st.markdown(message["content"])

prompt = st.chat_input(
    "Ask anything about Computer Science..."
)

if st.session_state.pending_prompt:

    prompt = st.session_state.pending_prompt
    st.session_state.pending_prompt = None

if prompt:

    user_message = {
        "role": "user",
        "content": prompt
    }

    st.session_state.messages.append(user_message)

    with st.chat_message("user", avatar="🧑‍💻"):
        st.markdown(prompt)

    with st.chat_message("assistant", avatar="🤖"):

        try:

            with st.spinner("Thinking..."):

                response = generate_response(
                    st.session_state.messages
                )

            st.markdown(response)

            st.session_state.messages.append({
                "role": "assistant",
                "content": response
            })

        except AuthenticationError:
            st.error("Invalid Groq API key. Check your credentials.")
            st.session_state.messages.pop()

        except RateLimitError:
            st.warning("API rate limit reached. Try again shortly.")
            st.session_state.messages.pop()

        except APIConnectionError:
            st.error("Connection failed. Check your internet.")
            st.session_state.messages.pop()

        except APIError as e:
            st.error("The Groq API encountered an error.")
            st.exception(e)
            st.session_state.messages.pop()

        except Exception as e:
            st.error("Something went wrong.")
            st.exception(e)
            st.session_state.messages.pop()
