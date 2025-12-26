from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate

def get_summarize_chain():
    """Creates the chain for summarizing text."""
    
    # Updated to Gemini 2.5 Flash Lite
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash-lite", temperature=0.3)
    
    template = """
    You are an expert Study Assistant. Your task is to summarize the following study material into concise, high-value bullet points.
    Focus on definitions, key concepts, and actionable steps.

    Study Material:
    {text}

    Summary:
    """
    prompt = PromptTemplate(template=template, input_variables=["text"])
    
    return prompt | llm

def get_quiz_chain():
    """Creates the chain for generating quiz questions."""
    
    # Updated to Gemini 2.5 Flash Lite
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash-lite", temperature=0.3)
    
    template = """
    You are a Teacher Assistant. Based strictly on the summary provided below, generate 3 multiple-choice questions (MCQs).
    Each question must have:
    1. The Question.
    2. Four options (a, b, c, d).
    3. The correct answer clearly indicated.

    Summary:
    {summary}

    Quiz Questions:
    """
    prompt = PromptTemplate(template=template, input_variables=["summary"])
    
    return prompt | llm