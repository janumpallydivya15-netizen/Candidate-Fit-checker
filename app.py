import streamlit as st
import os
import sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from database.db import init_db

init_db()

def load_css():
    try:
        with open("styles/custom.css") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    except Exception as e:
        pass

st.set_page_config(
    page_title="Candidate Fit Analyzer",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="expanded"
)

load_css()

st.sidebar.markdown("""
<div style="text-align: center; margin-bottom: 2rem;">
    <h2 style="color: #F8FAFC; margin-bottom: 0;">Candidate Fit</h2>
    <p style="color: #64748B; font-size: 0.8rem; text-transform: uppercase; letter-spacing: 1px;">Analyzer Platform</p>
</div>
""", unsafe_allow_html=True)

if "user_id" not in st.session_state:
    pages = {
        "Authentication": [
            st.Page("pages/login_candidate.py", title="Candidate Login", icon="👤", default=True),
            st.Page("pages/login_hr.py", title="HR Login", icon="👔")
        ]
    }
else:
    user_name = st.session_state.get('user_email', 'User').split('@')[0].capitalize()
    role = st.session_state.get('role', 'Candidate')
    company_name = st.session_state.get('company_name', 'Not Assigned')
    
    company_display = f'<div style="color: #94A3B8; font-size: 0.8rem;">Company: {company_name}</div>' if role == "HR" else ""
    
    st.markdown(f"""
    <div style="position: fixed; top: 3.5rem; right: 2rem; z-index: 99999; background: rgba(30,41,59,0.8); padding: 0.5rem 1rem; border-radius: 8px; border: 1px solid #334155; backdrop-filter: blur(10px); text-align: right; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.1);">
        <div style="color: #F8FAFC; font-weight: bold; font-size: 0.9rem;">Welcome, {user_name}</div>
        <div style="color: #94A3B8; font-size: 0.8rem;">Role: {role}</div>
        {company_display}
    </div>
    """, unsafe_allow_html=True)
    
    if st.sidebar.button("Logout", use_container_width=True):
        st.session_state.clear()
        st.rerun()

    if role == "HR":
        pages = {
            "HR Portal": [
                st.Page("pages/hr_dashboard.py", title="Dashboard", icon="🏠", default=True),
                st.Page("pages/hr_job_roles.py", title="Job Roles Management", icon="📋"),
                st.Page("pages/hr_jd.py", title="JD Management", icon="📄"),
                st.Page("pages/hr_analysis.py", title="Candidate Analysis", icon="👤"),
                st.Page("pages/hr_ranking.py", title="Candidate Ranking", icon="🏆"),
                st.Page("pages/hr_pipeline.py", title="ATS Pipeline", icon="📑"),
                st.Page("pages/hr_offer.py", title="Offer Management", icon="🎁"),
            ]
        }
    else:
        pages = {
            "Candidate Portal": [
                st.Page("pages/cand_dashboard.py", title="My Dashboard", icon="🏠", default=True),
                st.Page("pages/cand_jobs.py", title="Browse Jobs", icon="💼"),
                st.Page("pages/cand_apply.py", title="Apply Job", icon="📝"),
                st.Page("pages/cand_applications.py", title="My Applications", icon="📂"),
                st.Page("pages/cand_history.py", title="Analysis History", icon="📈"),
                st.Page("pages/cand_improvement.py", title="My Improvement Plan", icon="🎯"),
                st.Page("pages/cand_rank.py", title="My Rank", icon="🏆"),
            ]
        }

pg = st.navigation(pages)
pg.run()
