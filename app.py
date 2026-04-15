import streamlit as st 
from api_call import note_generator, audio_transcription, quiz_generator
from PIL import Image
from design import (initialize_design, render_footer, render_section_header, 
                    show_success_message, show_error_message, 
                    render_login_page, render_admin_panel,
                    render_payment_modal, render_pricing_plans, 
                    render_payment_form, render_payment_status)
from database import get_database

# Initialize session state
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.user_id = None
    st.session_state.username = None
    st.session_state.role = None

# Initialize design and styling
initialize_design()

# LOGIN/REGISTER PAGE 
if not st.session_state.logged_in:
    render_login_page()
else:
    # ==================== LOGGED IN USER PAGE ====================
    
    db = get_database()
    
    # Get user subscription status
    subscription_status = db.get_subscription_status(st.session_state.user_id)
    pictures_used = db.get_pictures_used(st.session_state.user_id)
    max_free_pictures = 10
    can_use_premium = subscription_status in ['premium_monthly', 'premium_yearly', 'enterprise']
    
    # Sidebar with user info and logout
    with st.sidebar:
        st.divider()
        st.write(f"👤 **User:** {st.session_state.username}")
        st.write(f"🎭 **Role:** {'👑 Admin' if st.session_state.role == 'admin' else '👤 User'}")
        
        # Show subscription status for non-admin users
        if st.session_state.role != 'admin':
            st.divider()
            render_payment_status(subscription_status, pictures_used, max_free_pictures)
        
        if st.button("🚪 Logout", type="secondary", use_container_width=True):
            st.session_state.logged_in = False
            st.session_state.user_id = None
            st.session_state.username = None
            st.session_state.role = None
            show_success_message("Logged out successfully!")
            st.rerun()
        
        st.divider()
        st.header("📝 Controls")
        
        # Image uploader
        images = st.file_uploader(
            "Upload the photos of your note",
            type=['jpg','jpeg','png'],
            accept_multiple_files=True,
            key="image_uploader"
        )

        pil_images = []
        for img in images:
            pil_img = Image.open(img)
            pil_images.append(pil_img)

        if images:
            if len(images) > 3:
                show_error_message("Upload at max 3 images")
            else:
                st.subheader("Uploaded images")
                col = st.columns(len(images))
                
                for i, img in enumerate(images):
                    with col[i]:
                        st.image(img)

        # Difficulty selection
        selected_option = st.selectbox(
            "Enter the difficulty of your quiz",
            ("Easy", "Medium", "Hard"),
            index=None,
            key="difficulty_select"
        )

        pressed = st.button("🚀 Click the button to initiate AI", type="primary", use_container_width=True)
    
    # ==================== ADMIN PANEL ====================
    if st.session_state.role == "admin":
        admin_tab, app_tab = st.tabs(["🛡️ Admin Dashboard", "📚 Main App"])
        
        with admin_tab:
            render_admin_panel()
        
        with app_tab:
            if pressed:
                if not images:
                    show_error_message("You must upload at least 1 image")
                elif not selected_option:
                    show_error_message("You must select a difficulty level")
                else:
                    # Note section
                    render_section_header("Your Note Summary", "📝")
                    with st.container(border=True):
                        with st.spinner("🤖 AI is generating your note summary..."):
                            generated_notes = note_generator(pil_images)
                            st.markdown(generated_notes)
                            show_success_message("Note summary generated successfully!")
                            
                            db.log_activity(
                                st.session_state.user_id,
                                "note_generation",
                                "Generated note summary",
                                len(images),
                                selected_option
                            )

                    # Audio transcription
                    render_section_header("Audio Transcription", "🎵")
                    with st.container(border=True):
                        with st.spinner("🎤 AI is generating audio transcript..."):
                            generated_notes_clean = generated_notes.replace("#","").replace("*","").replace("-","").replace("`","")
                            audio_transcript = audio_transcription(generated_notes_clean)
                            st.audio(audio_transcript)
                            show_success_message("Audio generated successfully!")
                            
                            db.log_activity(
                                st.session_state.user_id,
                                "audio_transcription",
                                "Generated audio transcript",
                                len(images),
                                selected_option
                            )

                    # Quiz section
                    render_section_header(f"Quiz - {selected_option} Difficulty", "🎯")
                    with st.container(border=True):
                        with st.spinner("🎓 AI is generating quiz questions..."):
                            quizzes = quiz_generator(pil_images, selected_option)
                            st.markdown(quizzes)
                            show_success_message("Quiz generated successfully!")
                            
                            db.log_activity(
                                st.session_state.user_id,
                                "quiz_generation",
                                "Generated quiz questions",
                                len(images),
                                selected_option
                            )
            else:
                st.markdown("""
                <div class="container-section">
                    <h2 style="color: #667eea;">👋 Welcome to AI Note Summary & Quiz Generator!</h2>
                    <p>To get started:</p>
                    <ul>
                        <li>📸 Upload photos of your notes (max 3 images)</li>
                        <li>🎯 Select difficulty level for your quiz</li>
                        <li>🚀 Click the button to generate summaries, audio, and quizzes</li>
                    </ul>
                </div>
                """, unsafe_allow_html=True)
    else:
        # ==================== MAIN APP CONTENT FOR REGULAR USERS ====================
        
        # Check if user has reached picture limit (and not premium)
        if pictures_used >= max_free_pictures and not can_use_premium:
            # Show payment modal
            render_payment_modal(pictures_used, max_free_pictures)
            
            # Show pricing plans and payment form
            st.divider()
            render_pricing_plans()
            st.divider()
            
            # Payment form
            plan, email, card_holder, card_number, expiry, cvv, country = render_payment_form()
            
            col1, col2 = st.columns(2)
            
            with col1:
                if st.button("💳 Complete Payment", type="primary", use_container_width=True):
                    # Validate payment info
                    if not all([email, card_holder, card_number, expiry, cvv]):
                        show_error_message("Please fill in all payment details!")
                    elif len(card_number.replace(' ', '')) != 16:
                        show_error_message("Invalid card number!")
                    elif len(cvv) != 3:
                        show_error_message("Invalid CVV!")
                    else:
                        # Process payment (simulate)
                        with st.spinner("Processing payment..."):
                            import time
                            time.sleep(2)
                            
                            # Determine plan type and amount
                            plan_mapping = {
                                "Basic ($9.99/month)": ("premium_monthly", 9.99),
                                "Pro ($19.99/month)": ("premium_monthly", 19.99),
                                "Enterprise ($149.99/year)": ("premium_yearly", 149.99)
                            }
                            
                            plan_type, amount = plan_mapping.get(plan, ("premium_monthly", 9.99))
                            transaction_id = f"TXN_{st.session_state.user_id}_{int(time.time())}"
                            
                            # Update subscription
                            if db.upgrade_subscription(st.session_state.user_id, plan_type, transaction_id, amount):
                                show_success_message(f"✅ Payment successful! You've upgraded to {plan_type.replace('_', ' ').title()} Plan")
                                st.balloons()
                                time.sleep(2)
                                st.rerun()
                            else:
                                show_error_message("Payment processing failed. Please try again.")
            
            with col2:
                if st.button("🔙 Continue Free Trial", use_container_width=True):
                    st.info("Come back anytime to upgrade!")
        
        elif pressed:
            # Check upload limit before processing
            if not images:
                show_error_message("You must upload at least 1 image")
            elif not selected_option:
                show_error_message("You must select a difficulty level")
            elif pictures_used + len(images) > max_free_pictures and not can_use_premium:
                # Warn about approaching limit
                st.warning(f"⚠️ This upload would exceed your free limit! You have {max_free_pictures - pictures_used} pictures left.")
                if st.button("🔄 Upgrade Now", use_container_width=True):
                    st.rerun()
            else:
                # Generate content
                render_section_header("Your Note Summary", "📝")
                with st.container(border=True):
                    with st.spinner("🤖 AI is generating your note summary..."):
                        generated_notes = note_generator(pil_images)
                        st.markdown(generated_notes)
                        show_success_message("Note summary generated successfully!")
                        
                        db.log_activity(
                            st.session_state.user_id,
                            "note_generation",
                            "Generated note summary",
                            len(images),
                            selected_option
                        )

                # Audio transcription
                render_section_header("Audio Transcription", "🎵")
                with st.container(border=True):
                    with st.spinner("🎤 AI is generating audio transcript..."):
                        generated_notes_clean = generated_notes.replace("#","").replace("*","").replace("-","").replace("`","")
                        audio_transcript = audio_transcription(generated_notes_clean)
                        st.audio(audio_transcript)
                        show_success_message("Audio generated successfully!")
                        
                        db.log_activity(
                            st.session_state.user_id,
                            "audio_transcription",
                            "Generated audio transcript",
                            len(images),
                            selected_option
                        )

                # Quiz section
                render_section_header(f"Quiz - {selected_option} Difficulty", "🎯")
                with st.container(border=True):
                    with st.spinner("🎓 AI is generating quiz questions..."):
                        quizzes = quiz_generator(pil_images, selected_option)
                        st.markdown(quizzes)
                        show_success_message("Quiz generated successfully!")
                        
                        db.log_activity(
                            st.session_state.user_id,
                            "quiz_generation",
                            "Generated quiz questions",
                            len(images),
                            selected_option
                        )
                
                # Increment pictures used in database
                db.increment_pictures_used(st.session_state.user_id, len(images))
                pictures_used += len(images)
                
                # Show remaining pictures
                remaining = max_free_pictures - pictures_used
                if remaining > 0 and not can_use_premium:
                    st.info(f"📸 You have **{remaining} pictures** remaining in your free tier. Upgrade to get unlimited!")
        else:
            st.markdown("""
            <div class="container-section">
                <h2 style="color: #667eea;">👋 Welcome to AI Note Summary & Quiz Generator!</h2>
                <p>To get started:</p>
                <ul>
                    <li>📸 Upload photos of your notes (max 3 images)</li>
                    <li>🎯 Select difficulty level for your quiz</li>
                    <li>🚀 Click the button to generate summaries, audio, and quizzes</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)

# ==================== FOOTER SECTION ====================
render_footer()
