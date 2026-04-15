import streamlit as st 
from api_call import note_generator, audio_transcription, quiz_generator
from PIL import Image
from design import (initialize_design, render_footer, render_section_header, 
                    show_success_message, show_error_message, 
                    render_login_page, render_admin_panel)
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
    
    # Sidebar with user info and logout
    with st.sidebar:
        st.divider()
        st.write(f"👤 **User:** {st.session_state.username}")
        st.write(f"🎭 **Role:** {' Admin' if st.session_state.role == 'admin' else '👤 User'}")
        
        if st.button("🚪 Logout", type="secondary", use_container_width=True):
            st.session_state.logged_in = False
            st.session_state.user_id = None
            st.session_state.username = None
            st.session_state.role = None
            show_success_message("Logged out successfully!")
            st.rerun()
        
        st.divider()
        st.header("Controls")
        
        # Template Admin Login
        if st.checkbox("🔐 Admin Login Info"):
            st.info("Demo Admin Credentials:\nUsername: **admin**\nPassword: **admin123**")
        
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
                    db = get_database()
                    
                    # Note section
                    render_section_header("Your Note Summary", "📝")
                    with st.container(border=True):
                        with st.spinner("🤖 AI is generating your note summary..."):
                            generated_notes = note_generator(pil_images)
                            st.markdown(generated_notes)
                            show_success_message("Note summary generated successfully!")
                            
                            # Log activity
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
                            generated_notes_clean = generated_notes.replace("#","")
                            generated_notes_clean = generated_notes_clean.replace("*","")
                            generated_notes_clean = generated_notes_clean.replace("-","")
                            generated_notes_clean = generated_notes_clean.replace("`","")

                            audio_transcript = audio_transcription(generated_notes_clean)
                            st.audio(audio_transcript)
                            show_success_message("Audio generated successfully!")
                            
                            # Log activity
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
                            
                            # Log activity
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
        #  MAIN APP CONTENT FOR REGULAR USERS 
        if pressed:
            if not images:
                show_error_message("You must upload at least 1 image")
            elif not selected_option:
                show_error_message("You must select a difficulty level")
            else:
                db = get_database()
                
                # Note section
                render_section_header("Your Note Summary", "📝")
                with st.container(border=True):
                    with st.spinner("🤖 AI is generating your note summary..."):
                        generated_notes = note_generator(pil_images)
                        st.markdown(generated_notes)
                        show_success_message("Note summary generated successfully!")
                        
                        # Log activity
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
                        generated_notes_clean = generated_notes.replace("#","")
                        generated_notes_clean = generated_notes_clean.replace("*","")
                        generated_notes_clean = generated_notes_clean.replace("-","")
                        generated_notes_clean = generated_notes_clean.replace("`","")

                        audio_transcript = audio_transcription(generated_notes_clean)
                        st.audio(audio_transcript)
                        show_success_message("Audio generated successfully!")
                        
                        # Log activity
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
                        
                        # Log activity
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

#  FOOTER SECTION 
render_footer()

