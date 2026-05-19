from langchain_ollama import OllamaLLM
from langchain_core.prompts import PromptTemplate


def generate_response(user_input):

    try:

        llm = OllamaLLM(model="deepseek-r1:1.5b")

        prompt1 = PromptTemplate(
            input_variables=["nation"],
            template="""
            Name one fruit commonly associated with {nation}.
            Answer with only one word.
            """
        )

        prompt2 = PromptTemplate(
            input_variables=["fruit_name"],
            template="""
            Describe the features of the fruit named {fruit_name}.
            Give short bullet points.
            """
        )

        chain1 = prompt1 | llm

        fruit_name = chain1.invoke({
            "nation": user_input
        }).strip()

        print("Fruit Name:", fruit_name)

        chain2 = prompt2 | llm

        fruit_features = chain2.invoke({
            "fruit_name": fruit_name
        })

        return {
            "fruit_name": fruit_name,
            "fruit_features": fruit_features
        }

    except Exception as e:
        print("ERROR:", e)
        return {
            "fruit_name": "Unknown",
            "fruit_features": str(e)
        }