import streamlit as st
from urllib.parse import urlparse
from langchain_community.document_loaders import WebBaseLoader
from chains import Chain
from portfolio import Portfolio
from utils import clean_text


def is_valid_url(url):
    try:
        result=urlparse(url)
        return result.scheme in ["http","https"] and bool(result.netloc)
    except ValueError:
        return False


def create_streamlit_app(llm,portfolio,clean_text):
    st.title("🚀 PitchPilot AI")
    st.caption("Turn job postings into personalized outreach emails")

    st.divider()

    url_input=st.text_input(
        "Job posting URL",
        placeholder="Paste a job posting URL here..."
    )

    col1,col2=st.columns(2)

    with col1:
        sender_name=st.text_input(
            "Your name",
            placeholder="Enter your name"
        )

    with col2:
        company_name=st.text_input(
            "Company name",
            placeholder="Enter your company name"
        )

    col1,col2=st.columns(2)

    with col1:
        tone=st.selectbox(
            "Email tone",
            [
                "Professional",
                "Warm Professional",
                "Confident Professional"
            ]
        )

    with col2:
        length=st.selectbox(
            "Email length",
            [
                "Concise",
                "Standard",
                "Detailed"
            ]
        )

    submit_button=st.button(
        "Generate Email",
        type="primary",
        use_container_width=True
    )

    if submit_button:
        url_input=url_input.strip()
        sender_name=sender_name.strip()
        company_name=company_name.strip()

        if not url_input:
            st.warning("Please enter a job posting URL.")
            return

        if not is_valid_url(url_input):
            st.warning("Please enter a valid URL starting with http:// or https://")
            return

        if not sender_name:
            st.warning("Please enter your name.")
            return

        if not company_name:
            st.warning("Please enter your company name.")
            return

        try:
            with st.spinner("Analyzing the job posting..."):
                loader=WebBaseLoader([url_input])
                documents=loader.load()

                if not documents:
                    st.error("No content could be found on this page.")
                    return

                data=clean_text(documents[0].page_content)

                if not data:
                    st.error("The page was loaded, but no readable content was found.")
                    return

                portfolio.load_portfolio()
                jobs=llm.extract_jobs(data)

                if not jobs:
                    st.error("No job information could be extracted from this page.")
                    return

                job=jobs[0]

                if not isinstance(job,dict):
                    st.error("The extracted job information is not in the expected format.")
                    return

            role=job.get("role","Not found")
            experience=job.get("experience","Not specified")
            skills=job.get("skills",[])
            description=job.get("description","Not available")

            if not isinstance(skills,list):
                skills=[str(skills)]

            st.success("Job analyzed successfully!")
            st.subheader("🔍 Job Intelligence")

            col1,col2=st.columns(2)

            with col1:
                st.markdown("**Role**")
                st.write(role)

            with col2:
                st.markdown("**Experience**")
                st.write(experience)

            st.markdown("**Skills Detected**")

            if skills:
                st.write(", ".join(skills))
            else:
                st.write("No specific skills detected")

            with st.expander("View Job Description"):
                st.write(description)

            with st.spinner("Crafting your email..."):
                if skills:
                    links=portfolio.query_links(skills)
                else:
                    links=[]

                email=llm.write_mail(
                    job,
                    links,
                    tone,
                    length,
                    sender_name,
                    company_name
                )

            if not email or not email.strip():
                st.error("The email could not be generated. Please try again.")
                return

            st.success("Email generated successfully!")

            st.text_area(
                "Generated Email",
                value=email,
                height=400
            )

            st.download_button(
                "Download Email",
                data=email,
                file_name="pitchpilot_email.txt",
                mime="text/plain",
                use_container_width=True
            )

        except Exception as e:
            error_message=str(e).lower()

            if "403" in error_message or "forbidden" in error_message:
                st.error("This website blocked access to its page.")

            elif "404" in error_message:
                st.error("The page could not be found. Please check the URL.")

            elif "connection" in error_message or "timeout" in error_message:
                st.error("The website could not be reached. Please try again.")

            elif "api key" in error_message or "authentication" in error_message:
                st.error("The AI service could not be authenticated.")

            else:
                st.error("Something went wrong. Please try another job posting URL.")


if __name__=="__main__":
    st.set_page_config(
        page_title="PitchPilot AI",
        page_icon="🚀",
        layout="centered"
    )

    chain=Chain()
    portfolio=Portfolio()

    create_streamlit_app(chain,portfolio,clean_text)