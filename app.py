

import streamlit as st

from database import (
    create_tables,
    register_donor,
    search_donors,
    login_donor,
    get_donor_by_id,
    update_availability,
    create_admin_table,
    admin_exists,
    create_admin,
    login_admin,
    get_all_donors,
    delete_donor,
    create_request_table,
    add_blood_request,
    get_all_requests,
    update_request_status,
    track_blood_request
)

st.set_page_config(
    page_title="BloodMate",
    page_icon="🩸",
    layout="wide"
)

create_tables()

if "donor_id" not in st.session_state:
    st.session_state.donor_id = None

if "admin_id" not in st.session_state:
    st.session_state.admin_id = None


st.set_page_config(
    page_title="BloodMate",
    page_icon="🩸",
    layout="wide"
)

create_tables()

if "donor_id" not in st.session_state:
    st.session_state.donor_id = None

if "admin_id" not in st.session_state:
    st.session_state.admin_id = None


# ==========================================
# BLOODMATE - CUSTOM UI DESIGN
# ==========================================

st.markdown("""
<style>

/* Main application background */
.stApp {
    background: linear-gradient(135deg, #f7f9fc 0%, #edf2f8 100%);
    color: #17243a;
    font-family: 'Segoe UI', sans-serif;
}

/* Main content */
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1250px;
    animation: fadeIn 0.7s ease-in-out;
}

/* Navigation selected option */
[data-testid="stSidebar"] [data-testid="stSelectbox"] [data-baseweb="select"] * {
    color: #ff4b5c !important;
    -webkit-text-fill-color: #ff4b5c !important;
}

/* Navigation dropdown options */
[data-baseweb="popover"] [role="option"] {
    color: #ff4b5c !important;
    background-color: white !important;
}

/* Navigation dropdown option text */
[data-baseweb="popover"] [role="option"] * {
    color: #ff4b5c !important;
    -webkit-text-fill-color: #ff4b5c !important;
}

/* Keep sidebar blue */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #101d35, #192c49) !important;
}


[data-testid="stSidebar"] * {
    color: red !important;
}

[data-testid="stSidebar"] [data-baseweb="select"] {
    background: #263d5d;
    border-radius: 10px;
}

/* Headings */
h1, h2, h3 {
    color: #14243d !important;
    font-weight: 750 !important;
}

/* Buttons */
.stButton > button,
.stFormSubmitButton > button {
    background: linear-gradient(135deg, #e63946, #c91835);
    color: white !important;
    border: none;
    border-radius: 10px;
    padding: 0.65rem 1.3rem;
    font-weight: 650;
    transition: all 0.25s ease;
    box-shadow: 0 4px 12px rgba(201, 24, 53, 0.15);
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    transform: translateY(-3px);
    box-shadow: 0 8px 18px rgba(201, 24, 53, 0.25);
}

/* Input fields */
.stTextInput input,
.stNumberInput input,
.stSelectbox div[data-baseweb="select"] {
    border-radius: 9px;
}

/* Forms and containers */
[data-testid="stForm"],
[data-testid="stVerticalBlockBorderWrapper"] {
    background: white;
    border: 1px solid #e5eaf1;
    border-radius: 14px;
    padding: 12px;
    box-shadow: 0 4px 15px rgba(20, 36, 61, 0.045);
    transition: all 0.25s ease;
}

/* Metric cards */
[data-testid="stMetric"] {
    background: white;
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #e5eaf1;
    box-shadow: 0 4px 15px rgba(20, 36, 61, 0.06);
    transition: transform 0.25s ease;
}

[data-testid="stMetric"]:hover {
    transform: translateY(-4px);
}

/* Alerts */
[data-testid="stAlert"] {
    border-radius: 12px;
}

/* Tables */
[data-testid="stDataFrame"] {
    border-radius: 12px;
    overflow: hidden;
}

/* Dividers */
hr {
    border-color: #dfe5ed;
}

/* Animations */
@keyframes fadeIn {
    from {
        opacity: 0;
        transform: translateY(12px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@media (prefers-reduced-motion: reduce) {
    *, *::before, *::after {
        animation-duration: 0.01ms !important;
        transition-duration: 0.01ms !important;
    }
}

</style>
""", unsafe_allow_html=True)


st.markdown("""
<div style="
    background: linear-gradient(120deg, #101d35, #263e62);
    padding: 28px 32px;
    border-radius: 18px;
    margin-bottom: 25px;
    box-shadow: 0 8px 25px rgba(16,29,53,0.15);
">
    <h1 style="color: white !important; margin: 0;">
        🩸 BloodMate
    </h1>
    <p style="
        color: #e3eaf5;
        font-size: 17px;
        margin: 8px 0 0 0;
    ">
        Connecting Donors. Creating Hope. Saving Lives.
    </p>
</div>
""", unsafe_allow_html=True)


# NAVIGATION

if st.session_state.admin_id is not None:

    menu = st.sidebar.selectbox(
        "Admin Navigation",
        ["Home", "Admin Dashboard", "Blood Requests", "Admin Logout"]
    )

elif st.session_state.donor_id is not None:

    menu = st.sidebar.selectbox(
        "Donor Navigation",
        ["Home", "Search Donors", "Request Blood", "Track Request", "My Profile"]
    )

else:

    menu_options = [
        "Home",
        "Donor Registration",
        "Search Donors",
        "Request Blood",
        "Track Request",
        "Donor Login",
        "Admin Login"
    ]

    if not admin_exists():
        menu_options.append("Admin Setup")

    menu = st.sidebar.selectbox(
        "Navigation",
        menu_options
    )


# ==========================================
# HOME - PREMIUM BLOODMATE DASHBOARD
# ==========================================

if menu == "Home":

  
    # HERO BANNER
    with st.container(border=True):

        st.caption("🔴 WELCOME TO BLOODMATE")

        st.title("Every Drop Counts. Every Donor Matters.")

        st.subheader(
            "A platform connecting blood donors with people in need."
        )

        st.write(
            "Together, we can make a difference. "
            "Join our mission to connect donors with patients "
            "who need blood."
        )

        st.info("❤️ Donate Blood. Save Lives.")


    # INTRODUCTION
    st.markdown("## 🩸 Welcome to BloodMate")

    st.write(
        "BloodMate is a Blood Donor Management System designed "
        "to simplify donor registration, blood searches and "
        "blood request management."
    )

    st.markdown("---")

    # PLATFORM FEATURES
    st.markdown("## Our Platform")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div style="
            background:white;
            padding:22px;
            border-radius:15px;
            border:1px solid #e5eaf1;
            min-height:175px;
            box-shadow:0 4px 15px rgba(20,36,61,0.06);
        ">
            <h2 style="color:#e63946 !important;">🧑‍🤝‍🧑</h2>
            <h3>Donor Registration</h3>
            <p style="color:#596579;">
                Register as a blood donor and make yourself
                available to help others.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div style="
            background:white;
            padding:22px;
            border-radius:15px;
            border:1px solid #e5eaf1;
            min-height:175px;
            box-shadow:0 4px 15px rgba(20,36,61,0.06);
        ">
            <h2 style="color:#e63946 !important;">🔍</h2>
            <h3>Find Blood Donors</h3>
            <p style="color:#596579;">
                Search for available donors using blood group
                and city.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div style="
            background:white;
            padding:22px;
            border-radius:15px;
            border:1px solid #e5eaf1;
            min-height:175px;
            box-shadow:0 4px 15px rgba(20,36,61,0.06);
        ">
            <h2 style="color:#e63946 !important;">📋</h2>
            <h3>Blood Requests</h3>
            <p style="color:#596579;">
                Submit blood requests and track their
                progress through the platform.
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # HOW IT WORKS
    st.markdown("## How BloodMate Works")

    step1, step2, step3 = st.columns(3)

    with step1:
        st.info(
            "**01 — REGISTER**\n\n"
            "Donors create their accounts and provide their details."
        )

    with step2:
        st.info(
            "**02 — CONNECT**\n\n"
            "Search for available donors by blood group and city."
        )

    with step3:
        st.info(
            "**03 — TRACK**\n\n"
            "Submit blood requests and monitor their progress."
        )

    st.markdown("---")

    # FINAL MESSAGE
    st.markdown("""
    <div style="
        background:#fff0f1;
        padding:25px;
        border-radius:15px;
        text-align:center;
        border:1px solid #ffd5d9;
    ">
        <h2 style="color:#c91835 !important;">
            ❤️ Donate Blood. Save Lives.
        </h2>
        <p style="color:#596579; margin-bottom:0;">
            Be someone's reason to smile. Become a blood donor today.
        </p>
    </div>
    """, unsafe_allow_html=True)


    with col3:
        st.markdown("""
        <div style="
            background:white;
            padding:22px;
            border-radius:15px;
            border:1px solid #e5eaf1;
            min-height:175px;
            box-shadow:0 4px 15px rgba(20,36,61,0.06);
        ">
            <h2 style="color:#e63946 !important;">📋</h2>
            <h3>Blood Requests</h3>
            <p style="color:#596579;">
                Submit blood requests and track their
                progress through the platform.
            </p>
        </div>
        """, unsafe_allow_html=True)



# ==========================================
# DONOR REGISTRATION
# ==========================================

elif menu == "Donor Registration":

    st.title("📝 Donor Registration")

    st.write(
        "Join BloodMate and become a part of a life-saving community."
    )

    st.markdown("---")

    with st.container(border=True):

        st.subheader("Personal Information")

        with st.form("donor_registration"):

            col1, col2 = st.columns(2)

            with col1:
                name = st.text_input("Full Name")
                age = st.number_input(
                    "Age",
                    min_value=18,
                    max_value=100,
                    value=18
                )
                gender = st.selectbox(
                    "Gender",
                    ["Male", "Female", "Other"]
                )

            with col2:
                blood_group = st.selectbox(
                    "Blood Group",
                    ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"]
                )
                phone = st.text_input("Mobile Number")
                city = st.text_input("City")

            st.markdown("---")

            st.subheader("Account Information")

            email = st.text_input("Email Address")

            col3, col4 = st.columns(2)

            with col3:
                password = st.text_input(
                    "Create Password",
                    type="password"
                )

            with col4:
                confirm_password = st.text_input(
                    "Confirm Password",
                    type="password"
                )

            st.markdown("---")

            submit = st.form_submit_button(
                "🩸 Register as Donor",
                use_container_width=True
            )

            if submit:

                if not all([
                    name.strip(),
                    phone.strip(),
                    city.strip(),
                    email.strip(),
                    password
                ]):
                    st.error("Please fill in all required fields.")

                elif not phone.isdigit() or len(phone) != 10:
                    st.error("Enter a valid 10-digit mobile number.")

                elif "@" not in email or "." not in email:
                    st.error("Enter a valid email address.")

                elif len(password) < 8:
                    st.error(
                        "Password must contain at least 8 characters."
                    )

                elif password != confirm_password:
                    st.error("Passwords do not match.")

                else:

                    success = register_donor(
                        name.strip(),
                        age,
                        gender,
                        blood_group,
                        phone,
                        city.strip(),
                        email.strip().lower(),
                        password
                    )

                    if success:
                        st.success(
                            "Registration successful! Please log in."
                        )
                    else:
                        st.error(
                            "This email is already registered."
                        )


# ==========================================
# SEARCH BLOOD DONORS
# ==========================================

elif menu == "Search Donors":

    st.title("🔍 Find Blood Donors")

    st.write(
        "Search for available blood donors by selecting "
        "a blood group and entering a city."
    )

    st.markdown("---")

    with st.container(border=True):

        st.subheader("Search Donor Database")

        col1, col2 = st.columns(2)

        with col1:
            blood_group = st.selectbox(
                "Required Blood Group",
                ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"]
            )

        with col2:
            city = st.text_input(
                "City",
                placeholder="Enter city name (optional)"
            )

        search_clicked = st.button(
            "🔍 Search Available Donors",
            use_container_width=True
        )

    if search_clicked:

        donors = search_donors(blood_group, city.strip())

        st.markdown("---")
        st.subheader("Search Results")

        if donors:

            st.success(
                f"Found {len(donors)} matching donor(s)!"
            )

            for index, donor in enumerate(donors, start=1):

                with st.container(border=True):

                    st.markdown(f"### 🩸 {donor[0]}")

                    col1, col2, col3 = st.columns(3)

                    with col1:
                        st.metric("Blood Group", donor[3])

                    with col2:
                        st.metric("Age", donor[1])

                    with col3:
                        st.metric("Gender", donor[2])

                    st.markdown("---")

                    info1, info2 = st.columns(2)

                    with info1:
                        st.write("📍 **City:**", donor[5])

                    with info2:
                        st.write("📞 **Contact:**", donor[4])

        else:

            st.warning(
                "No matching available donors found. "
                "Try another blood group or city."
            )

    st.markdown("---")

    st.caption(
        "Note: Contact donors only after confirming their availability. "
        "Final donor suitability must be verified by the medical team."
    )


# ==========================================
# BLOOD REQUEST
# ==========================================

elif menu == "Request Blood":

    st.title("🩸 Request Blood")
    st.write(
        "Submit your blood requirement. BloodMate helps "
        "connect patients with potential blood donors."
    )

    st.markdown("---")

    with st.container(border=True):

        st.subheader("Patient & Blood Requirement Details")

        with st.form("blood_request_form"):

            col1, col2 = st.columns(2)

            with col1:
                patient_name = st.text_input(
                    "Patient Name",
                    placeholder="Enter patient's full name"
                )

            with col2:
                blood_group = st.selectbox(
                    "Required Blood Group",
                    ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"]
                )

            col3, col4 = st.columns(2)

            with col3:
                units = st.number_input(
                    "Required Units",
                    min_value=1,
                    max_value=10,
                    value=1
                )

            with col4:
                urgency = st.selectbox(
                    "Urgency Level",
                    ["Normal", "Urgent", "Emergency"]
                )

            st.markdown("---")
            st.subheader("Hospital & Contact Details")

            col5, col6 = st.columns(2)

            with col5:
                hospital = st.text_input(
                    "Hospital Name",
                    placeholder="Enter hospital name"
                )

            with col6:
                city = st.text_input(
                    "City",
                    placeholder="Enter city"
                )

            contact = st.text_input(
                "Contact Number",
                placeholder="Enter 10-digit mobile number"
            )

            st.markdown("---")

            submit = st.form_submit_button(
                "🩸 Submit Blood Request",
                use_container_width=True
            )

            if submit:

                if not all([
                    patient_name.strip(),
                    hospital.strip(),
                    city.strip(),
                    contact.strip()
                ]):
                    st.error("Please fill in all fields.")

                elif not contact.isdigit() or len(contact) != 10:
                    st.error("Enter a valid 10-digit contact number.")

                else:
                    add_blood_request(
                        patient_name.strip(),
                        blood_group,
                        int(units),
                        hospital.strip(),
                        city.strip(),
                        contact,
                        urgency
                    )

                    st.success(
                        "Blood request submitted successfully!"
                    )

    st.caption(
        "Note: BloodMate is a student project prototype. "
        "Actual blood availability and medical suitability "
        "must be confirmed by the hospital or blood bank."
    )


# ==========================================
# REQUEST TRACKING
# ==========================================

elif menu == "Track Request":

    st.title("📦 Track Blood Request")

    st.write(
        "Track your submitted blood request using "
        "your Request ID and registered contact number."
    )

    st.markdown("---")

    with st.container(border=True):

        st.subheader("Enter Tracking Details")

        with st.form("track_request_form"):

            request_id = st.number_input(
                "Request ID",
                min_value=1,
                step=1
            )

            contact = st.text_input(
                "Contact Number",
                placeholder="Enter your 10-digit contact number"
            )

            submit = st.form_submit_button(
                "🔍 Track My Request",
                use_container_width=True
            )

            if submit:

                if not contact.isdigit() or len(contact) != 10:

                    st.error(
                        "Please enter a valid 10-digit contact number."
                    )

                else:

                    request = track_blood_request(
                        int(request_id),
                        contact
                    )

                    if request:

                        st.success("Blood request found!")

                        st.markdown("---")
                        st.subheader("📋 Request Details")

                        col1, col2 = st.columns(2)

                        with col1:
                            st.metric(
                                "Request ID",
                                request[0]
                            )

                            st.write("**Patient Name:**", request[1])
                            st.write("**Hospital:**", request[4])
                            st.write("**City:**", request[5])

                        with col2:
                            st.metric(
                                "Blood Group",
                                request[2]
                            )

                            st.metric(
                                "Units Required",
                                request[3]
                            )

                            st.write("**Urgency:**", request[7])

                        st.markdown("---")
                        st.subheader("Current Request Status")

                        st.info(
                            f"📌 Status: {request[8]}"
                        )

                        st.caption(
                            "Submitted on: " + str(request[9])
                        )

                    else:

                        st.error(
                            "Request not found. Please check "
                            "your Request ID and contact number."
                        )

    st.caption(
        "For urgent medical requirements, contact the hospital "
        "or a blood bank directly. Do not rely solely on this "
        "student project for emergency assistance."
    )


# ==========================================
# DONOR LOGIN
# ==========================================

elif menu == "Donor Login":

    st.title("🔐 Donor Login")

    st.write(
        "Welcome back! Log in to access your donor account."
    )

    st.markdown("---")

    # LOGIN CARD
    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:

        with st.container(border=True):

            st.subheader("Welcome Back 🩸")

            st.caption(
                "Enter your registered email and password."
            )

            with st.form("login_form"):

                email = st.text_input(
                    "Email Address",
                    placeholder="example@email.com"
                )

                password = st.text_input(
                    "Password",
                    type="password",
                    placeholder="Enter your password"
                )

                login = st.form_submit_button(
                    "🔓 Login to BloodMate",
                    use_container_width=True
                )

                if login:

                    if not email.strip() or not password:

                        st.error(
                            "Please enter both email and password."
                        )

                    else:

                        donor = login_donor(
                            email.strip().lower(),
                            password
                        )

                        if donor:

                            st.session_state.donor_id = donor[0]

                            st.success(
                                "Login successful! Welcome to BloodMate."
                            )

                            st.rerun()

                        else:

                            st.error(
                                "Invalid email or password."
                            )

            st.markdown("---")

            st.caption(
                "Your contribution can help save someone's life. ❤️"
            )



# ==========================================
# MY DONOR PROFILE
# ==========================================

elif menu == "My Profile":

    st.title("👤 My Donor Profile")

    donor = get_donor_by_id(st.session_state.donor_id)

    if donor:

        st.subheader("Welcome, " + donor[1])

        st.write(
            "Manage your donor information and donation availability."
        )

        st.markdown("---")

        # PROFILE INFORMATION
        with st.container(border=True):

            st.subheader("🩸 Personal Information")

            col1, col2 = st.columns(2)

            with col1:
                st.write("**Donor ID:**", donor[0])
                st.write("**Full Name:**", donor[1])
                st.write("**Age:**", donor[2])
                st.write("**Gender:**", donor[3])

            with col2:
                st.metric("Blood Group", donor[4])
                st.write("**Phone:**", donor[5])
                st.write("**City:**", donor[6])

        st.markdown("---")

        # AVAILABILITY SETTINGS
        with st.container(border=True):

            st.subheader("❤️ Donation Availability")

            if donor[7] == "Yes":
                st.success("You are currently available to be contacted.")
            else:
                st.warning("You are currently unavailable for donation requests.")

            availability = st.selectbox(
                "Are you currently available to be contacted?",
                ["Yes", "No"],
                index=0 if donor[7] == "Yes" else 1
            )

            if st.button(
                "💾 Update Availability",
                use_container_width=True
            ):

                update_availability(
                    st.session_state.donor_id,
                    availability
                )

                st.success("Availability updated successfully!")
                st.rerun()

        st.markdown("---")

        # LOGOUT
        with st.container(border=True):

            st.subheader("Account Settings")

            st.write(
                "Log out of your BloodMate donor account."
            )

            if st.button(
                "🚪 Logout",
                use_container_width=True
            ):

                st.session_state.donor_id = None
                st.rerun()

    else:

        st.error("Donor profile not found.")
        st.session_state.donor_id = None


# ==========================================
# ADMIN SETUP
# ==========================================

elif menu == "Admin Setup":

    st.title("⚙️ Admin Account Setup")

    st.write(
        "Create the administrator account to manage the BloodMate platform."
    )

    st.markdown("---")

    if admin_exists():

        st.warning(
            "An administrator account already exists. "
            "Please use Admin Login."
        )

    else:

        col1, col2, col3 = st.columns([1, 2, 1])

        with col2:

            with st.container(border=True):

                st.subheader("🔐 Create Admin Account")

                st.caption(
                    "Set up your administrator login credentials."
                )

                with st.form("admin_setup_form"):

                    username = st.text_input(
                        "Admin Username",
                        placeholder="Create a username"
                    )

                    password = st.text_input(
                        "Admin Password",
                        type="password",
                        placeholder="Create a secure password"
                    )

                    confirm_password = st.text_input(
                        "Confirm Password",
                        type="password",
                        placeholder="Re-enter your password"
                    )

                    submit = st.form_submit_button(
                        "Create Admin Account",
                        use_container_width=True
                    )

                    if submit:

                        if not username.strip() or not password:

                            st.error(
                                "Please fill in all fields."
                            )

                        elif len(password) < 8:

                            st.error(
                                "Password must contain at least 8 characters."
                            )

                        elif password != confirm_password:

                            st.error(
                                "Passwords do not match."
                            )

                        else:

                            create_admin(
                                username.strip(),
                                password
                            )

                            st.success(
                                "Admin account created successfully!"
                            )

                            st.info(
                                "You can now log in through Admin Login."
                            )

            st.caption(
                "⚠️ Keep administrator credentials private."
            )




# ==========================================
# ADMIN LOGIN
# ==========================================

elif menu == "Admin Login":

    st.title("🛡️ Administrator Login")

    st.write(
        "Authorized access to the BloodMate administration panel."
    )

    st.markdown("---")

    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:

        with st.container(border=True):

            st.subheader("🔐 Admin Portal")

            st.caption(
                "Please enter your administrator credentials."
            )

            with st.form("admin_login_form"):

                username = st.text_input(
                    "Admin Username",
                    placeholder="Enter admin username"
                )

                password = st.text_input(
                    "Admin Password",
                    type="password",
                    placeholder="Enter admin password"
                )

                login = st.form_submit_button(
                    "🛡️ Login as Administrator",
                    use_container_width=True
                )

                if login:

                    if not username.strip() or not password:

                        st.error(
                            "Please enter both username and password."
                        )

                    else:

                        admin = login_admin(
                            username.strip(),
                            password
                        )

                        if admin:

                            st.session_state.admin_id = admin[0]

                            st.success(
                                "Admin login successful!"
                            )

                            st.rerun()

                        else:

                            st.error(
                                "Invalid administrator credentials."
                            )

            st.markdown("---")

            st.caption(
                "Restricted access • BloodMate Administration"
            )



# ==========================================
# ADMIN DASHBOARD
# ==========================================

elif menu == "Admin Dashboard":

    st.title("🛡️ Admin Dashboard")

    st.write(
        "Monitor donor registrations and manage the BloodMate donor database."
    )

    st.markdown("---")

    donors = get_all_donors()

    total_donors = len(donors)

    available_donors = sum(
        1 for donor in donors if donor[7] == "Yes"
    )

    unavailable_donors = total_donors - available_donors

    # DASHBOARD STATISTICS
    st.subheader("📊 Donor Statistics")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Total Donors",
            total_donors,
            help="Total registered donors"
        )

    with col2:
        st.metric(
            "Available Donors",
            available_donors,
            help="Donors marked available for contact"
        )

    with col3:
        st.metric(
            "Unavailable Donors",
            unavailable_donors,
            help="Donors currently unavailable"
        )

    st.markdown("---")

    # DONOR DATABASE
    st.subheader("👥 Registered Donor Database")

    if donors:

        donor_data = [
            {
                "Donor ID": donor[0],
                "Name": donor[1],
                "Age": donor[2],
                "Gender": donor[3],
                "Blood Group": donor[4],
                "Phone": donor[5],
                "City": donor[6],
                "Availability": donor[7]
            }
            for donor in donors
        ]

        st.dataframe(
            donor_data,
            use_container_width=True,
            hide_index=True
        )

        st.caption(
            f"Showing {total_donors} registered donor(s)."
        )

    else:

        st.info("No donors have registered yet.")

    st.markdown("---")

    # DELETE DONOR
    with st.container(border=True):

        st.subheader("🗑️ Donor Management")

        st.write(
            "Remove a donor record from the database when necessary."
        )

        if donors:

            donor_options = {
                f"{donor[0]} - {donor[1]} ({donor[4]})": donor[0]
                for donor in donors
            }

            selected_donor = st.selectbox(
                "Select Donor to Remove",
                list(donor_options.keys())
            )

            confirm_delete = st.checkbox(
                "I confirm that I want to permanently delete this donor."
            )

            if st.button(
                "🗑️ Delete Selected Donor",
                use_container_width=True
            ):

                if confirm_delete:

                    delete_donor(
                        donor_options[selected_donor]
                    )

                    st.success(
                        "Donor record deleted successfully."
                    )

                    st.rerun()

                else:

                    st.warning(
                        "Please confirm before deleting a donor."
                    )

        else:

            st.info("There are no donor records to manage.")



# ==========================================
# ADMIN BLOOD REQUEST MANAGEMENT
# ==========================================

elif menu == "Blood Requests":

    st.title("🩸 Blood Request Management")

    st.write(
        "View patient blood requests, find potential donor matches "
        "and manage request statuses."
    )

    st.markdown("---")

    requests = get_all_requests()

    # REQUEST STATISTICS
    st.subheader("📊 Request Overview")

    total_requests = len(requests)

    pending_requests = sum(
        1 for request in requests if request[8] == "Pending"
    )

    completed_requests = sum(
        1 for request in requests if request[8] == "Completed"
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total Requests", total_requests)

    with col2:
        st.metric("Pending Requests", pending_requests)

    with col3:
        st.metric("Completed Requests", completed_requests)

    st.markdown("---")

    # REQUEST DATABASE
    st.subheader("📋 All Blood Requests")

    if requests:

        request_data = [
            {
                "Request ID": request[0],
                "Patient Name": request[1],
                "Blood Group": request[2],
                "Units": request[3],
                "Hospital": request[4],
                "City": request[5],
                "Contact": request[6],
                "Urgency": request[7],
                "Status": request[8],
                "Submitted": request[9]
            }
            for request in requests
        ]

        st.dataframe(
            request_data,
            use_container_width=True,
            hide_index=True
        )

        st.caption(
            f"Showing {total_requests} blood request(s)."
        )

    else:

        st.info("No blood requests have been submitted yet.")

    st.markdown("---")

    if requests:

        # MATCHING DONORS
        with st.container(border=True):

            st.subheader("🔍 Find Matching Donors")

            st.write(
                "Select a blood request to find potential donors "
                "based on blood group and city."
            )

            request_options = {
                f"Request #{request[0]} - {request[1]} "
                f"({request[2]}, {request[5]})": request[0]
                for request in requests
            }

            selected_request_label = st.selectbox(
                "Select Blood Request",
                list(request_options.keys())
            )

            selected_request_id = request_options[
                selected_request_label
            ]

            selected_request = next(
                request for request in requests
                if request[0] == selected_request_id
            )

            if st.button(
                "🔍 Search Matching Donors",
                use_container_width=True
            ):

                matching_donors = search_donors(
                    selected_request[2],
                    selected_request[5]
                )

                st.markdown("---")
                st.subheader("Potential Donor Matches")

                if matching_donors:

                    st.success(
                        f"Found {len(matching_donors)} potential donor(s)."
                    )

                    for donor in matching_donors:

                        with st.container(border=True):

                            st.markdown(
                                f"### 🩸 {donor[0]}"
                            )

                            col1, col2, col3 = st.columns(3)

                            with col1:
                                st.write(
                                    "**Blood Group:**",
                                    donor[3]
                                )

                            with col2:
                                st.write(
                                    "**Age:**",
                                    donor[1]
                                )

                            with col3:
                                st.write(
                                    "**City:**",
                                    donor[5]
                                )

                            st.write(
                                "**Contact:**",
                                donor[4]
                            )

                else:

                    st.warning(
                        "No matching available donors found."
                    )

        st.markdown("---")

        # UPDATE REQUEST STATUS
        with st.container(border=True):

            st.subheader("⚙️ Update Request Status")

            status_request_id = st.selectbox(
                "Select Request ID to Update",
                [request[0] for request in requests],
                key="status_request_id"
            )

            new_status = st.selectbox(
                "Select New Status",
                ["Pending", "In Progress", "Completed", "Rejected"],
                key="new_request_status"
            )

            if st.button(
                "💾 Update Request Status",
                use_container_width=True
            ):

                update_request_status(
                    status_request_id,
                    new_status
                )

                st.success(
                    "Request status updated successfully."
                )

                st.rerun()

# ADMIN LOGOUT
elif menu == "Admin Logout":

    st.session_state.admin_id = None
    st.success("Admin logged out successfully.")
    st.rerun()


st.markdown("---")
st.caption("BloodMate | Developed by Team BloodMate")
