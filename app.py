import email

import streamlit as st
import base64
import smtplib
from email.mime.text import MIMEText
from supabase import create_client

url = "https://sqtlyekepwiakzvafmfh.supabase.co"
key = "sb_publishable_PYSlprV7h-8hpk0vjwuhyg_sZQDbMqP"

supabase = create_client(url, key)




# ---------------- PAGE CONFIG ---------------- #

st.set_page_config(
    page_title="Hackfest 2K26",
    page_icon="🚀",
    layout="wide"
)



# ---------------- BACKGROUND IMAGE ---------------- #

def add_bg(image_file):
    with open(image_file, "rb") as img:
        encoded = base64.b64encode(img.read()).decode()

    st.markdown(
        f"""
        <style>

        .stApp {{
            background-image: url("data:image/jpg;base64,{encoded}");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
            background-attachment: fixed;
        }}

        #MainMenu {{
            visibility: hidden;
        }}

        footer {{
            visibility: hidden;
        }}

        header {{
            visibility: hidden;
        }}

        div[data-testid="stSidebar"] {{
            display: none;
        }}

        </style>
        """,
        unsafe_allow_html=True
    )

# Background image path
add_bg("assets/background.jpg")




# ---------------- SESSION STATE ---------------- #

if "page" not in st.session_state:
    st.session_state.page = "Home"



# ---------------- MAIL PAGE ---------------- #

def send_confirmation_email(receiver_email, student_name):

    sender_email = "habibunissa2005@gmail.com"
    app_password = "rvxh kyol tqez nxsu"

    subject = "HackFest 2K26 Registration Confirmation"

    body = f"""
Hello {student_name},

Thank you for registering for HackFest 2K26!

📅 Event Date: 16 August 2026
📍 Venue: College Auditorium

Your registration has been successfully received.

We look forward to your participation.

Best Regards,
HackFest Team
"""

    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = sender_email
    msg["To"] = receiver_email

    try:
        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login(sender_email, app_password)
            server.send_message(msg)

        return True

    except Exception as e:
        print(e)
        return False



# ---------------- NAVBAR ---------------- #

col1, col2, col3, col4, col5, col6 = st.columns([4,1,1,1,1,1])

with col1:
    st.markdown(
        """
        <h2 style="
        color:#ff4fd8;
        margin-top:10px;
        ">
        HackFest
        </h2>
        """,
        unsafe_allow_html=True
    )

with col2:
    if st.button("Home"):
        st.session_state.page = "Home"

with col3:
    if st.button("About"):
        st.session_state.page = "About"

with col4:
    if st.button("Events"):
        st.session_state.page = "Events"

with col5:
    if st.button("Register"):
        st.session_state.page = "Register"



# ---------------- HOME PAGE ---------------- #

if st.session_state.page == "Home":

    st.markdown("<br><br><br>", unsafe_allow_html=True)

    st.markdown(
        """
        <h1 style="
        text-align:center;
        color:white;
        font-size:65px;
        ">
        Welcome To Hackfest 2K26!
        </h1>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <p style="
        text-align:center;
        color:white;
        font-size:24px;
        ">
        Join students, innovators and developers
        from different colleges.
        <br><br>
        Build amazing projects, solve real-world
        problems and compete for exciting prizes.
        </p>
        """,
        unsafe_allow_html=True
    )

# ---------------- ABOUT PAGE ---------------- #

elif st.session_state.page == "About":

    st.markdown("""
    <h1 style='text-align:center;color:white;'>
        About HackFest 2K26
    </h1>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style="
        background: rgba(255,255,255,0.15);
        padding:25px;
        border-radius:15px;
        color:white;
        font-size:20px;
        text-align:center;
    ">
    HackFest 2K26 is a national-level hackathon that brings together
    innovators, developers, designers, and problem-solvers from across
    colleges to create impactful solutions for real-world challenges.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div style="
            background: rgba(255,255,255,0.15);
            padding:20px;
            border-radius:15px;
            color:white;
            text-align:center;
        ">
        <h3>🏆 Prize Pool</h3>
        <h2>₹50,000+</h2>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div style="
            background: rgba(255,255,255,0.15);
            padding:20px;
            border-radius:15px;
            color:white;
            text-align:center;
        ">
        <h3>👥 Participants</h3>
        <h2>500+</h2>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div style="
            background: rgba(255,255,255,0.15);
            padding:20px;
            border-radius:15px;
            color:white;
            text-align:center;
        ">
        <h3>💡 Challenges</h3>
        <h2>10+</h2>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br><br>", unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div style="
            background: rgba(255,255,255,0.15);
            padding:25px;
            border-radius:15px;
            color:white;
        ">
        <h2>📜 Rules</h2>
        <ul>
            <li>Team size: 2 - 4 members</li>
            <li>Original projects only</li>
            <li>No plagiarism allowed</li>
            <li>Submit before deadline</li>
            <li>Follow ethical coding practices</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div style="
            background: rgba(255,255,255,0.15);
            padding:25px;
            border-radius:15px;
            color:white;
        ">
        <h2>📋 Instructions</h2>
        <ul>
            <li>Register your team online</li>
            <li>Bring your own laptop</li>
            <li>Internet will be provided</li>
            <li>Present project during final demo</li>
            <li>Judges' decision is final</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br><br>", unsafe_allow_html=True)

    st.markdown("""
    <div style="
        background: linear-gradient(90deg,#ff4fd8,#7c4dff);
        padding:30px;
        border-radius:20px;
        color:white;
        text-align:center;
    ">
        <h1>🚀 Event Date: 15 August 2026</h1>
        <h2>📍 Venue: Main Auditorium</h2>
        <h2>🎯 Theme: Innovation for Tomorrow</h2>
    </div>
    """, unsafe_allow_html=True)
# ---------------- EVENTS PAGE ---------------- #
elif st.session_state.page == "Events":

    st.markdown("""
    <h1 style='text-align:center;color:white;'>
        🚀 HackFest Events
    </h1>
    <p style='text-align:center;color:white;font-size:20px;'>
        Choose your challenge and showcase your skills.
    </p>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div style="
            background: rgba(255,255,255,0.15);
            padding:25px;
            border-radius:15px;
            color:white;
            min-height:250px;
        ">
        <h2>💻 Web Development Challenge</h2>
        <p>
        Build a modern, responsive and user-friendly web application
        that solves a real-world problem.
        </p>
        <h4>Prize: ₹10,000</h4>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div style="
            background: rgba(255,255,255,0.15);
            padding:25px;
            border-radius:15px;
            color:white;
            min-height:250px;
        ">
        <h2>🤖 AI Innovation Challenge</h2>
        <p>
        Develop an AI-powered solution using Machine Learning,
        NLP or Computer Vision.
        </p>
        <h4>Prize: ₹15,000</h4>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    col3, col4 = st.columns(2)

    with col3:
        st.markdown("""
        <div style="
            background: rgba(255,255,255,0.15);
            padding:25px;
            border-radius:15px;
            color:white;
            min-height:250px;
        ">
        <h2>🔐 Cyber Security Challenge</h2>
        <p>
        Identify vulnerabilities and design secure solutions
        for modern applications.
        </p>
        <h4>Prize: ₹12,000</h4>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown("""
        <div style="
            background: rgba(255,255,255,0.15);
            padding:25px;
            border-radius:15px;
            color:white;
            min-height:250px;
        ">
        <h2>🎨 UI/UX Design Challenge</h2>
        <p>
        Design visually appealing and intuitive interfaces
        for web and mobile applications.
        </p>
        <h4>Prize: ₹8,000</h4>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br><br>", unsafe_allow_html=True)

    st.markdown("""
    <div style="
        background: linear-gradient(90deg,#ff4fd8,#7c4dff);
        padding:25px;
        border-radius:20px;
        text-align:center;
        color:white;
    ">
        <h2>🏆 Total Prize Pool: ₹50,000+</h2>
        <p>Compete, Innovate and Win Big!</p>
    </div>
    """, unsafe_allow_html=True)




# ---------------- REGISTER PAGE ---------------- #
elif st.session_state.page == "Register":

    st.markdown("<h1 style='text-align:center;'>📝 HackFest Registration</h1>", unsafe_allow_html=True)

    full_name = st.text_input("Full Name")
    college = st.text_input("College Name")
    email = st.text_input("Email")
    phone = st.text_input("Phone Number")
    team_name = st.text_input("Team Name")

    event = st.selectbox(
        "Select Event",
        [
            "",
            "Web Development Challenge",
            "AI Innovation Challenge",
            "Cyber Security Challenge",
            "UI/UX Design Challenge"
        ]
    )

    members = st.selectbox(
        "Team Size",
        ["", "1", "2", "3", "4"]
    )

    if st.button("Register Now"):

        if (
            full_name and
            college and
            email and
            phone and
            team_name and
            event != "" and
            members != ""
        ):

            supabase.table("registrations").insert({
                "full_name": full_name,
                "college": college,
                "email": email,
                "phone": phone,
                "team_name": team_name,
                "event_name": event,
                "team_size": members
            }).execute()

            email_sent = send_confirmation_email(
                email,
                full_name
            )

            if email_sent:
                st.success("Confirmation email sent!")

            st.session_state.team_name = team_name
            st.session_state.event_name = event
            st.session_state.page = "Success"

            st.rerun()

        else:
            st.warning("Please fill all fields.")
# ---------------- SUCCESS PAGE ---------------- #

elif st.session_state.page == "Success":

    st.markdown("""
    <div style='
        background:rgba(0,0,0,0.6);
        padding:50px;
        border-radius:15px;
        text-align:center;
        color:white;
        margin-top:100px;
    '>

     <h1 style='text-align:center;color:#00ff88;'>
        🎉 Registration Successful!
    </h1>

    <h2 style='text-align:center;color:white;'>
        Your registration is recorded 
    </h2>


    <p style='text-align:center;color:white;font-size:20px;'>
        Thank you for registering for HackFest 2K26.
    </p>

    </div>
    """, unsafe_allow_html=True)

    st.write("")

    if st.button("🏠 Back To Home"):
       st.session_state.page = "Home"
       st.rerun()