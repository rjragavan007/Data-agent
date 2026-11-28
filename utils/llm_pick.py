from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_groq import ChatGroq
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os
load_dotenv()

def pick_llm(level: str):
    """
    Picks the appropriate LLM based on the level of the question.
    Args:
        level (str): The level of the question, can be "low", "medium", or "high".
    Returns:
        ChatOpenAI: The LLM instance to be used.
    """
    if level.lower() == "low":
        # llm = ChatAnthropic(model_name="claude-haiku-4-5", temperature=0)
        # llm = ChatGoogleGenerativeAI(model='gemini-3.5-flash-lite',temperature=0)
        llm = ChatGroq(model='openai/gpt-oss-120b',temperature=0)

    elif level.lower() == "medium":
        # llm = ChatOpenAI(model="nvidia/nemotron-3.5-super-vl:free",
        #                 base_url="https://openrouter.ai",
        #                 api_key=os.environ["OPENROUTER_API_KEY"],
        #                 # Optional: disable or adjust reasoning/thinking tokens
        #                 extra_body={"reasoning": {"effort": "medium"}},)
        llm = ChatGoogleGenerativeAI(model='gemini-3.5-flash-lite',temperature=0)

    elif level.lower() == "high":
        llm = ChatGroq(model='qwen/qwen3.8-27b',temperature=0)

    else:
        raise ValueError(f"Unsupported level: {level}")
    return llm

if __name__ == "__main__":
    # This section of the code wont run if we try to import something from this file
    llm_obj = pick_llm("low")  
    print(llm_obj.invoke("What is the capital of France?"))