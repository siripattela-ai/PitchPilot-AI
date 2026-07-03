import os

from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.exceptions import OutputParserException
from dotenv import load_dotenv

load_dotenv()


class Chain:
    def __init__(self):
        self.llm=ChatGroq(
            temperature=0,
            groq_api_key=os.getenv("GROQ_API_KEY"),
            model_name="llama-3.3-70b-versatile"
        )

    def extract_jobs(self,cleaned_text):
        prompt_extract=PromptTemplate.from_template(
            """
            ### SCRAPED TEXT FROM WEBSITE:
            {page_data}

            ### INSTRUCTION:
            The scraped text is from the careers page of a website.
            Extract the job posting and return it in JSON format.

            The job must contain the following keys:
            `role`, `experience`, `skills` and `description`.

            Only return valid JSON.
            Do not provide a preamble or explanation.

            ### VALID JSON (NO PREAMBLE):
            """
        )

        chain_extract=prompt_extract|self.llm

        res=chain_extract.invoke({
            "page_data":cleaned_text
        })

        try:
            json_parser=JsonOutputParser()
            res=json_parser.parse(res.content)
        except OutputParserException:
            raise OutputParserException(
                "Context too big. Unable to parse jobs."
            )

        return res if isinstance(res,list) else [res]

    def write_mail(self,job,links,tone,length,sender_name,company_name):
        prompt_email=PromptTemplate.from_template(
            """
            ### JOB DESCRIPTION:
            {job_description}

            ### EMAIL SETTINGS:
            Tone: {tone}
            Length: {length}

            ### SENDER DETAILS:
            Sender Name: {sender_name}
            Company Name: {company_name}

            ### INSTRUCTION:
            You are {sender_name}, a business development professional at {company_name}.

            Write a personalized cold email regarding the job description above.
            Explain how {company_name} can help fulfill the client's requirements.

            Always keep the email professional and appropriate for business communication.
            Use a {tone} tone while maintaining professionalism.
            Make the email {length} in length.

            Add only the most relevant portfolio links from the following list:
            {link_list}

            Sign the email using:
            {sender_name}
            {company_name}

            Do not use placeholders such as [Your Name] or [Company Name].
            Do not provide a preamble.
            Do not explain the response.
            Only return the email.

            ### EMAIL (NO PREAMBLE):
            """
        )

        chain_email=prompt_email|self.llm

        res=chain_email.invoke({
            "job_description":str(job),
            "link_list":links,
            "tone":tone,
            "length":length,
            "sender_name":sender_name,
            "company_name":company_name
        })

        return res.content