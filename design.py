"""
Design and UI Components for Streamlit App
This file contains all styling, header, footer, and UI elements
"""

import streamlit as st

# ==================== CUSTOM CSS & STYLING ====================
def inject_css():
    """Inject custom CSS styling into the Streamlit app with dark mode support"""
    custom_css = """
    <style>
        /* Main background and colors */
        :root {
            --primary-color: #6366f1;
            --secondary-color: #8b5cf6;
            --accent-color: #ec4899;
            --success-color: #10b981;
            --warning-color: #f59e0b;
            --error-color: #ef4444;
            --text-primary: #1f2937;
            --text-secondary: #4b5563;
        }
        
        /* Dark mode colors */
        @media (prefers-color-scheme: dark) {
            :root {
                --text-primary: #f3f4f6;
                --text-secondary: #d1d5db;
            }
        }
        
        /* Overall page styling */
        .main {
            background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        }
        
        /* Dark mode background */
        @media (prefers-color-scheme: dark) {
            .main {
                background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
            }
        }
        
        /* Header styling */
        .header-container {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 2.5rem;
            border-radius: 15px;
            color: white;
            margin-bottom: 2rem;
            box-shadow: 0 10px 30px rgba(102, 126, 234, 0.3);
            animation: slideDown 0.6s ease-out;
        }
        
        .header-container h1 {
            font-size: 2.5rem;
            margin: 0;
            font-weight: 800;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.2);
            color: #ffffff;
        }
        
        .header-container p {
            font-size: 1.1rem;
            margin: 0.5rem 0 0 0;
            opacity: 0.95;
            color: #ffffff;
        }
        
        /* Feature badges */
        .badge {
            display: inline-block;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 0.5rem 1rem;
            border-radius: 20px;
            font-size: 0.85rem;
            font-weight: 600;
            margin-right: 0.5rem;
            margin-bottom: 0.5rem;
            box-shadow: 0 4px 12px rgba(102, 126, 234, 0.2);
            transition: transform 0.3s ease;
        }
        
        .badge:hover {
            transform: translateY(-2px);
        }
        
        /* Sidebar styling */
        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #f5f7fa 0%, #e0e7ff 100%);
        }
        
        @media (prefers-color-scheme: dark) {
            [data-testid="stSidebar"] {
                background: linear-gradient(180deg, #2d2d44 0%, #1a1a2e 100%);
            }
        }
        
        /* Button styling */
        .stButton > button {
            background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            border-radius: 8px;
            padding: 12px 24px;
            font-weight: bold;
            transition: all 0.3s ease;
            box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }
        
        .stButton > button:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4);
        }
        
        .stButton > button:active {
            transform: translateY(0);
        }
        
        /* Container styling */
        .container-section {
            background: white;
            border-radius: 12px;
            padding: 1.5rem;
            margin: 1.5rem 0;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
            border-left: 5px solid #667eea;
            transition: all 0.3s ease;
        }
        
        @media (prefers-color-scheme: dark) {
            .container-section {
                background: #2d2d44;
                color: #f3f4f6;
                border-left-color: #8b5cf6;
            }
        }
        
        .container-section:hover {
            box-shadow: 0 8px 25px rgba(0, 0, 0, 0.15);
            transform: translateY(-2px);
        }
        
        /* Section headers */
        .section-header {
            color: #667eea;
            font-size: 1.5rem;
            font-weight: 700;
            margin-bottom: 1rem;
            display: flex;
            align-items: center;
            gap: 0.5rem;
        }
        
        @media (prefers-color-scheme: dark) {
            .section-header {
                color: #a78bfa;
            }
        }
        
        /* General text color fix for dark mode */
        body, .main-text, .stMarkdown {
            color: var(--text-primary);
        }
        
        @media (prefers-color-scheme: dark) {
            body, .main-text, .stMarkdown {
                color: #f3f4f6;
            }
            
            h1, h2, h3, h4, h5, h6 {
                color: #f3f4f6;
            }
            
            p {
                color: #d1d5db;
            }
        }
        
        /* Spinner styling */
        .stSpinner {
            color: #667eea;
        }
        
        /* Message styling */
        .stError {
            background: linear-gradient(90deg, #fff5f5 0%, #ffe0e6 100%);
            border-left: 4px solid #ef4444;
            border-radius: 8px;
            color: #991b1b;
        }
        
        @media (prefers-color-scheme: dark) {
            .stError {
                background: linear-gradient(90deg, #7f1d1d 0%, #5f0f0f 100%);
                color: #fca5a5;
            }
        }
        
        .stSuccess {
            background: linear-gradient(90deg, #f0fdf4 0%, #e0f7e4 100%);
            border-left: 4px solid #10b981;
            border-radius: 8px;
            color: #065f46;
        }
        
        @media (prefers-color-scheme: dark) {
            .stSuccess {
                background: linear-gradient(90deg, #064e3b 0%, #022c1d 100%);
                color: #86efac;
            }
        }
        
        .stWarning {
            background: linear-gradient(90deg, #fffbeb 0%, #fef3c7 100%);
            border-left: 4px solid #f59e0b;
            border-radius: 8px;
            color: #92400e;
        }
        
        @media (prefers-color-scheme: dark) {
            .stWarning {
                background: linear-gradient(90deg, #78350f 0%, #451a03 100%);
                color: #fcd34d;
            }
        }
        
        /* Footer styling */
        .footer {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%, #5a67d8 100%);
            color: white;
            text-align: center;
            padding: 3rem;
            margin-top: 3rem;
            border-radius: 12px;
            font-size: 0.95rem;
            box-shadow: 0 10px 30px rgba(102, 126, 234, 0.4);
            animation: slideUp 0.6s ease-out;
            border-top: 3px solid rgba(255, 255, 255, 0.2);
        }
        
        .footer h3 {
            font-size: 1.8rem;
            margin: 0 0 0.5rem 0;
            font-weight: 800;
            color: #ffffff;
            text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.2);
        }
        
        .footer p {
            margin: 0.75rem 0;
            color: rgba(255, 255, 255, 0.95);
            font-size: 0.95rem;
        }
        
        .footer-divider {
            opacity: 0.4;
            margin: 1.5rem 0;
            border: none;
            border-top: 1px solid rgba(255, 255, 255, 0.3);
        }
        
        .footer-links {
            margin: 1.5rem 0;
            display: flex;
            justify-content: center;
            gap: 1.5rem;
            flex-wrap: wrap;
        }
        
        .footer-links a {
            color: white;
            text-decoration: none;
            transition: all 0.3s;
            font-weight: 600;
            padding: 0.75rem 1.5rem;
            border-radius: 8px;
            background: rgba(255, 255, 255, 0.15);
            border: 2px solid rgba(255, 255, 255, 0.2);
            font-size: 0.9rem;
        }
        
        .footer-links a:hover {
            background: rgba(255, 255, 255, 0.25);
            border-color: rgba(255, 255, 255, 0.4);
            transform: translateY(-3px);
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.2);
        }
        
        /* Image styling */
        .stImage {
            border-radius: 10px;
            overflow: hidden;
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
        }
        
        /* Divider styling */
        hr {
            border: none;
            border-top: 2px solid rgba(102, 126, 234, 0.2);
            margin: 1.5rem 0;
        }
        
        @media (prefers-color-scheme: dark) {
            hr {
                border-top: 2px solid rgba(167, 139, 250, 0.2);
            }
        }
        
        /* Audio player styling */
        audio {
            width: 100%;
            border-radius: 8px;
            margin: 1rem 0;
        }
        
        /* Selectbox styling */
        .stSelectbox {
            margin: 1rem 0;
        }
        
        /* File uploader styling */
        .stFileUploader {
            background: linear-gradient(135deg, #f5f7fa 0%, #e0e7ff 100%);
            border-radius: 10px;
            padding: 1rem;
        }
        
        @media (prefers-color-scheme: dark) {
            .stFileUploader {
                background: linear-gradient(135deg, #2d2d44 0%, #1a1a2e 100%);
            }
        }
        
        /* Animations */
        @keyframes slideDown {
            from {
                opacity: 0;
                transform: translateY(-20px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
        
        @keyframes slideUp {
            from {
                opacity: 0;
                transform: translateY(20px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
        
        @keyframes fadeIn {
            from {
                opacity: 0;
            }
            to {
                opacity: 1;
            }
        }
        
        /* Responsive design */
        @media (max-width: 768px) {
            .header-container {
                padding: 1.5rem;
            }
            
            .header-container h1 {
                font-size: 1.8rem;
            }
            
            .header-container p {
                font-size: 0.95rem;
            }
            
            .footer {
                padding: 2rem;
            }
            
            .footer h3 {
                font-size: 1.3rem;
            }
            
            .footer-links {
                gap: 1rem;
                flex-direction: column;
            }
            
            .footer-links a {
                width: 100%;
                display: inline-block;
            }
            
            .badge {
                display: block;
                margin-bottom: 0.5rem;
                text-align: center;
            }
        }
    </style>
    """
    
    st.markdown(custom_css, unsafe_allow_html=True)


# ==================== HEADER SECTION ====================
def render_header():
    """Render the header section with title and badges"""
    st.markdown("""
    <div class="header-container">
        <h1>🎓 AI Note Summary & Quiz Generator</h1>
        <p>📸 Upload your note images and let AI generate summaries, audio, and quizzes instantly!</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Feature badges
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown('<span class="badge">✨ AI-Powered</span>', unsafe_allow_html=True)
    with col2:
        st.markdown('<span class="badge">⚡ Fast & Smart</span>', unsafe_allow_html=True)
    with col3:
        st.markdown('<span class="badge">🎵 Audio Support</span>', unsafe_allow_html=True)
    with col4:
        st.markdown('<span class="badge">🎯 Quiz Ready</span>', unsafe_allow_html=True)
    
    st.divider()


# ==================== FOOTER SECTION ====================
def render_footer():
    """Render the professional footer section with improved dark mode support"""
    st.divider()
    
    footer_html = """
    <div class="footer">
        <h3>📚 AI Note Summary & Quiz Generator</h3>
        <p style="margin: 0.5rem 0; color: rgba(255,255,255,0.95);">Empowering students and educators with intelligent AI-powered learning tools</p>
        
        <hr class="footer-divider">
        
        <div class="footer-links">
            <a href="https://github.com" target="_blank">💻 GitHub</a>
            <a href="https://twitter.com" target="_blank">🐦 Twitter</a>
            <a href="https://linkedin.com" target="_blank">💼 LinkedIn</a>
            <a href="mailto:support@example.com">📧 Support</a>
            <a href="#docs" target="_blank">📖 Docs</a>
        </div>
        
        <hr class="footer-divider">
        
        <p style="margin-bottom: 0.75rem; font-size: 0.95rem; color: rgba(255,255,255,0.95);">
            ✨ <strong>Features:</strong> Image Recognition • Summary Generation • Audio Transcription • Quiz Creation
        </p>
        
        <p style="margin: 0.5rem 0; font-size: 0.9rem; color: rgba(255,255,255,0.9);">
            Made with ❤️ by Your Development Team
        </p>
        
        <p style="margin: 0.5rem 0; font-size: 0.9rem; color: rgba(255,255,255,0.9);">
            © 2024 All Rights Reserved | Privacy Policy • Terms of Service
        </p>
        
        <p style="margin-top: 1rem; font-size: 0.85rem; color: rgba(255,255,255,0.8);">
            🚀 Powered by Google Gemini & Advanced AI Technologies | 📱 Built with Streamlit & Python
        </p>
    </div>
    """
    
    st.markdown(footer_html, unsafe_allow_html=True)


# ==================== SUCCESS & ERROR MESSAGES ====================
def show_success_message(message: str):
    """Show a styled success message"""
    st.success(f"✅ {message}")


def show_error_message(message: str):
    """Show a styled error message"""
    st.error(f"❌ {message}")


def show_warning_message(message: str):
    """Show a styled warning message"""
    st.warning(f"⚠️ {message}")


def show_info_message(message: str):
    """Show a styled info message"""
    st.info(f"ℹ️ {message}")


# ==================== PAYMENT SYSTEM ====================
def render_payment_modal(pictures_used: int, max_free_pictures: int = 10):
    """Render payment upgrade modal when limit reached"""
    st.markdown("""
    <div style="
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 15px;
        padding: 2rem;
        color: white;
        text-align: center;
        margin: 2rem 0;
        box-shadow: 0 10px 30px rgba(102, 126, 234, 0.3);
    ">
        <h2 style="color: white; margin-top: 0;">🎯 Limit Reached!</h2>
        <p style="font-size: 1.1rem; margin: 1rem 0;">
            You've used <strong>""" + str(pictures_used) + """ pictures</strong> out of your <strong>""" + str(max_free_pictures) + """ free pictures</strong>
        </p>
        <p style="opacity: 0.9; margin: 1rem 0;">
            Upgrade to premium to enjoy unlimited uploads and more features!
        </p>
    </div>
    """, unsafe_allow_html=True)


def render_pricing_plans():
    """Render pricing plans for upgrade"""
    st.subheader("💳 Choose Your Plan")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div style="
            background: white;
            border: 2px solid #e5e7eb;
            border-radius: 10px;
            padding: 1.5rem;
            text-align: center;
        ">
            <h3 style="color: #667eea; margin-top: 0;">📦 Basic</h3>
            <div style="font-size: 2rem; color: #667eea; font-weight: bold; margin: 1rem 0;">$9.99</div>
            <p style="color: #6b7280; margin: 1rem 0;">per month</p>
            <ul style="text-align: left; font-size: 0.9rem; color: #374151;">
                <li>✅ 500 pictures/month</li>
                <li>✅ Unlimited quizzes</li>
                <li>✅ Audio transcription</li>
                <li>✅ Email support</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div style="
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            border: 3px solid #667eea;
            border-radius: 10px;
            padding: 1.5rem;
            text-align: center;
            transform: scale(1.05);
        ">
            <h3 style="color: white; margin-top: 0;">⭐ Pro (Popular)</h3>
            <div style="font-size: 2rem; color: white; font-weight: bold; margin: 1rem 0;">$19.99</div>
            <p style="color: rgba(255,255,255,0.9); margin: 1rem 0;">per month</p>
            <ul style="text-align: left; font-size: 0.9rem; color: white;">
                <li>✅ Unlimited pictures</li>
                <li>✅ Unlimited quizzes</li>
                <li>✅ Priority audio processing</li>
                <li>✅ Priority support</li>
                <li>✅ Advanced analytics</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div style="
            background: white;
            border: 2px solid #fbbf24;
            border-radius: 10px;
            padding: 1.5rem;
            text-align: center;
        ">
            <h3 style="color: #f59e0b; margin-top: 0;">🏆 Enterprise</h3>
            <div style="font-size: 2rem; color: #f59e0b; font-weight: bold; margin: 1rem 0;">$149.99</div>
            <p style="color: #6b7280; margin: 1rem 0;">per year</p>
            <ul style="text-align: left; font-size: 0.9rem; color: #374151;">
                <li>✅ Unlimited everything</li>
                <li>✅ 12 months access</li>
                <li>✅ API access</li>
                <li>✅ Dedicated support</li>
                <li>✅ Custom integrations</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)


def render_payment_form():
    """Render payment form"""
    st.subheader("💰 Payment Information")
    
    col1, col2 = st.columns(2)
    
    with col1:
        plan = st.selectbox(
            "Select Plan",
            ["Basic ($9.99/month)", "Pro ($19.99/month)", "Enterprise ($149.99/year)"],
            key="payment_plan"
        )
    
    with col2:
        email = st.text_input("Email Address", placeholder="payment@example.com", key="payment_email")
    
    col1, col2 = st.columns(2)
    
    with col1:
        card_holder = st.text_input("Cardholder Name", placeholder="John Doe", key="card_holder")
    
    with col2:
        card_number = st.text_input("Card Number", placeholder="4532 1234 5678 9010", key="card_number", type="password")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        expiry = st.text_input("MM/YY", placeholder="12/25", key="card_expiry")
    
    with col2:
        cvv = st.text_input("CVV", placeholder="123", key="card_cvv", type="password")
    
    with col3:
        country = st.selectbox("Country", ["United States", "Canada", "UK", "India", "Other"], key="country")
    
    return plan, email, card_holder, card_number, expiry, cvv, country


def render_payment_status(subscription_status: str, pictures_used: int, max_free: int = 10):
    """Render user subscription status in sidebar"""
    if subscription_status == 'free':
        progress_percent = min((pictures_used / max_free) * 100, 100)
        st.metric("📸 Free Pictures Used", f"{pictures_used}/{max_free}")
        st.progress(progress_percent / 100)
        
        if pictures_used >= max_free:
            st.warning(f"⚠️ Free limit reached! Upgrade to continue.")
    else:
        plan_name = subscription_status.replace('_', ' ').title()
        st.success(f"✅ {plan_name} Plan Active")
        st.info("Enjoy unlimited uploads! 🎉")


# ==================== SECTION RENDERERS ====================
def render_section_header(title: str, emoji: str = ""):
    """Render a styled section header"""
    st.markdown(f'<h2 class="section-header">{emoji} {title}</h2>', unsafe_allow_html=True)


def render_section_with_border(content_func):
    """Render content in a styled container with border"""
    with st.container(border=True):
        content_func()


# ==================== PAGE CONFIGURATION ====================
def setup_page_config():
    """Configure the Streamlit page"""
    st.set_page_config(
        page_title="AI Note Summary & Quiz Generator",
        page_icon="🎓",
        layout="wide",
        initial_sidebar_state="expanded"
    )


# ==================== AUTHENTICATION SECTION ====================
def render_login_page():
    """Render login and registration page"""
    from database import get_database
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown('<div class="header-container"><h1>🔐 Login</h1></div>', unsafe_allow_html=True)
        login_username = st.text_input("Username", key="login_username", placeholder="Enter your username")
        login_password = st.text_input("Password", type="password", key="login_password", placeholder="Enter your password")
        
        if st.button("Login", type="primary", key="login_btn", use_container_width=True):
            if login_username and login_password:
                db = get_database()
                success, user_id = db.verify_user(login_username, login_password)
                if success:
                    st.session_state.logged_in = True
                    st.session_state.user_id = user_id
                    user_info = db.get_user_info(user_id)
                    st.session_state.username = user_info["username"]
                    st.session_state.role = user_info["role"]
                    show_success_message("Login successful!")
                    st.rerun()
                else:
                    show_error_message("Invalid username or password!")
            else:
                show_error_message("Please enter username and password!")
    
    with col2:
        st.markdown('<div class="header-container"><h1>✍️ Register</h1></div>', unsafe_allow_html=True)
        reg_username = st.text_input("Username", key="reg_username", placeholder="Create username")
        reg_email = st.text_input("Email", key="reg_email", placeholder="Enter your email")
        reg_password = st.text_input("Password", type="password", key="reg_password", placeholder="Create password")
        reg_confirm = st.text_input("Confirm Password", type="password", key="reg_confirm", placeholder="Confirm password")
        
        if st.button("Register", type="primary", key="reg_btn", use_container_width=True):
            if not (reg_username and reg_email and reg_password and reg_confirm):
                show_error_message("All fields are required!")
            elif reg_password != reg_confirm:
                show_error_message("Passwords do not match!")
            elif len(reg_password) < 6:
                show_error_message("Password must be at least 6 characters!")
            else:
                db = get_database()
                success, message = db.register_user(reg_username, reg_password, reg_email)
                if success:
                    show_success_message(message)
                else:
                    show_error_message(message)


# ==================== ADMIN PANEL SECTION ====================
def render_admin_panel():
    """Render the admin panel for managing users and activities"""
    from database import get_database
    
    st.markdown('<div class="header-container"><h1>🛡️ Admin Dashboard</h1></div>', unsafe_allow_html=True)
    
    db = get_database()
    
    # Statistics section
    st.subheader("📊 Statistics")
    stats = db.get_user_stats()
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Users", stats.get("total_users", 0))
    with col2:
        st.metric("Active Users", stats.get("active_users", 0))
    with col3:
        st.metric("Total Activities", stats.get("total_activities", 0))
    with col4:
        st.metric("Avg Images/Session", stats.get("avg_images_per_session", 0))
    
    st.divider()
    
    # Tabs for different admin sections
    tab1, tab2, tab3 = st.tabs(["👥 Users", "📋 Activities", "📈 Analytics"])
    
    with tab1:
        st.subheader("User Management")
        users = db.get_all_users()
        
        if users:
            # Create a formatted table
            for user in users:
                col1, col2, col3, col4, col5 = st.columns([2, 2, 2, 1, 1])
                
                with col1:
                    status_color = "🟢" if user["is_active"] else "🔴"
                    st.write(f"{status_color} **{user['username']}**")
                
                with col2:
                    st.write(f"{user['email']}")
                
                with col3:
                    badge = "👑 Admin" if user['role'] == 'admin' else "👤 User"
                    st.write(badge)
                
                with col4:
                    last_login = user["last_login"] if user["last_login"] else "Never"
                    st.caption(f"Last: {last_login[:10] if last_login != 'Never' else 'Never'}")
                
                with col5:
                    if user["username"] != "admin":  # Don't allow toggling admin account
                        if st.button("Toggle", key=f"toggle_{user['id']}", use_container_width=True):
                            db.toggle_user_status(user['id'])
                            show_success_message(f"User {user['username']} status updated!")
                            st.rerun()
            
            # Detailed user info
            st.divider()
            st.write("**User Details**")
            selected_user = st.selectbox(
                "Select a user to view details",
                options=[u['username'] for u in users],
                key="user_details_select"
            )
            
            if selected_user:
                user_details = next((u for u in users if u['username'] == selected_user), None)
                if user_details:
                    col1, col2 = st.columns(2)
                    with col1:
                        st.write(f"**Username:** {user_details['username']}")
                        st.write(f"**Email:** {user_details['email']}")
                        st.write(f"**Role:** {user_details['role']}")
                    with col2:
                        st.write(f"**Created:** {user_details['created_at'][:10]}")
                        st.write(f"**Last Login:** {user_details['last_login'][:10] if user_details['last_login'] else 'Never'}")
                        st.write(f"**Status:** {'🟢 Active' if user_details['is_active'] else '🔴 Inactive'}")
                    
                    # User activities
                    user_activities = db.get_all_activities(user_details['id'])
                    st.write(f"**Total Activities:** {len(user_activities)}")
        else:
            st.info("No users found")
    
    with tab2:
        st.subheader("Recent Activities")
        activities = db.get_all_activities()
        
        if activities:
            for activity in activities[:20]:  # Show last 20
                with st.container(border=True):
                    col1, col2, col3, col4 = st.columns([2, 2, 1, 2])
                    
                    with col1:
                        st.write(f"**User:** {activity['username']}")
                    with col2:
                        st.write(f"**Activity:** {activity['activity_type']}")
                    with col3:
                        st.write(f"**Status:** {activity['status']}")
                    with col4:
                        st.caption(f"📅 {activity['timestamp'][:10]} {activity['timestamp'][11:16]}")
                    
                    if activity['description']:
                        st.caption(f"Description: {activity['description']}"[:100])
                    if activity['image_count']:
                        st.caption(f"📸 Images: {activity['image_count']}")
                    if activity['difficulty_level']:
                        st.caption(f"Difficulty: {activity['difficulty_level']}")
        else:
            st.info("No activities recorded yet")
    
    with tab3:
        st.subheader("Activity Analytics")
        
        if stats.get("activities_by_type"):
            # Activity breakdown
            col1, col2 = st.columns(2)
            
            with col1:
                st.write("**Activities by Type:**")
                activity_types = stats.get("activities_by_type", {})
                for activity_type, count in activity_types.items():
                    st.write(f"- {activity_type}: {count}")
            
            with col2:
                st.write("**User Summary:**")
                st.write(f"- Total Users: {stats.get('total_users', 0)}")
                st.write(f"- Active Users: {stats.get('active_users', 0)}")
                st.write(f"- Registration Rate: {stats.get('total_users', 0)} this session")
        else:
            st.info("No analytics data available yet")


# ==================== INITIALIZE DESIGN ====================
def initialize_design():
    """Initialize all design elements (call this at the start of your app)"""
    setup_page_config()
    inject_css()
    render_header()
