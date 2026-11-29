import streamlit as st
from pypdf import PdfReader
st.set_page_config(page_title="AI Career Assistant",page_icon="🤖")
st.title("🤖 AI Career Assistant")
st.write("Welcome! upload your resume to get started.")
resume = st.file_uploader("Upload your resume(PDF)", type=["pdf"])
found_skills = []
if resume:
    st.success("Resume uploaded successfully!")
    reader = PdfReader(resume)
    resume_text =""
    for page in reader .pages:
        resume_text +=page.extract_text() or ""
    st.subheader("Resume Details")
    if resume_text.strip():
        st.text_area("Extracted Resume Content", resume_text, height=300)
        st.subheader("Skills Analysis")
        skills_list = ["python","Java","SQL","HTML","CSS","Javascript", "OpenCV","Arduino","ESP32","Embedded Systems"]
        found_skills =[]
        for skill in skills_list:
            if skill.lower() in resume_text.lower(): 
                found_skills.append(skill)
        st.write("Skills found in your resume:")
        st.write("### Your Technical Skills")
        for skill in found_skills:
            st.success(f"✅" + skill)
    else:
        st.warning("No matching skills found.")
    st.subheader("job Matching Agent")
    job_role = st.selectbox("Select your desired role",["Python Developer", "Full Stack Developer", "AI Engineer"])
    st.write("Selected job Role:", job_role)
    st.subheader("Job Description Matching")
    job_description = st.text_area("Paste Job Description Here", height=200)
    if job_description.strip():
        resume_skills = found_skills
        matched_skills = []
        for skill in resume_skills:
            if skill.lower() in job_description.lower():
                matched_skills.append(skill)
        if len(resume_skills) > 0:
            match_percentage = (len(matched_skills))/len(resume_skills)*100
            st.subheader("Job Match Result")
            st.metric("Resume Match Percentage", f"{match_percentage:.2f}%")
            st.write("Mateched Skills:",matched_skills)
            missing_skills = []
            for skill in skills_list:
                if skill.lower() in job_description.lower():
                    if skill.lower() not in [s.lower() for s in resume_skills]:
                        missing_skills.append(skill)
                        
            st.subheader("Missing Skills")
            if missing_skills:
                for skill in missing_skills:
                    st.warning("Learn: " + skill)
            else:
                    st.success("No missing skills found!")
        else:
            st.warning("No skills found in resume.")
            st.divider()

st.subheader("Job Recommendations")

if found_skills:

    if "python" in found_skills:
        st.success("Python Developer")

    if "html" in found_skills and "css" in found_skills:
        st.success("Full Stack Developer")

    if "opencv" in found_skills:
        st.success("AI/ML Developer")

    if "arduino" in found_skills or "esp32" in found_skills:
        st.success("Embedded Systems Engineer")

else:
    st.warning("Upload a resume to get job recommendations.")
    st.divider()

st.subheader("Download Career Report")

if resume and found_skills:

    from reportlab.pdfgen import canvas
    from io import BytesIO

    buffer = BytesIO()

    pdf = canvas.Canvas(buffer)

    pdf.drawString(100, 800, "AI CAREER ASSISTANT REPORT")

    pdf.drawString(100, 750, "Skills Found:")

    y = 720

    for skill in found_skills:
        pdf.drawString(120, y, "- " + skill)
        y -= 25

    pdf.save()

    buffer.seek(0)

    st.download_button(
        label="Download PDF Report",
        data=buffer,
        file_name="Career_Report.pdf",
        mime="application/pdf"
    )


                                                        
                                      

