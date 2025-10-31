from typing import Optional
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
# from langchain.chains import LLMChain

def get_summary_chain(openai_api_key: Optional[str], prompt_template: str, model_name: str = "gpt-4o"):
    prompt = PromptTemplate(input_variables=["text"], template=prompt_template + "\n{text}")
    llm = ChatOpenAI(model=model_name, openai_api_key=openai_api_key)
    # chain = LLMChain(llm=llm, prompt=prompt)
    chain = prompt | llm
    return chain
