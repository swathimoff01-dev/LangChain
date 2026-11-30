from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

load_dotenv()


def main():
    information = """
    Ada Lovelace (1815-1852) was an English mathematician who worked with
    Charles Babbage on the Analytical Engine. She wrote what is often called
    the first computer program.
    """
    prompt = ChatPromptTemplate.from_template(
        "Given this information about a person:\n{information}\n\n"
        "Write:\n1. A short summary\n2. Two interesting facts"
    )
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
    chain = prompt | llm | StrOutputParser()
    print(chain.invoke({"information": information}))


if __name__ == "__main__":
    main()
