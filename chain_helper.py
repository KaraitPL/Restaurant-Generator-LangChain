from langchain_core.prompts import PromptTemplate
from langchain_ollama import ChatOllama
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough


def get_restaurant_name_and_items(cuisine):

    llm = ChatOllama(
        model="llama3.2:3b",
        temperature=0.6
    )

    prompt_template_name = PromptTemplate(
        input_variables=['cuisine'],
        template="I want to open a restaurant for {cuisine} food. Suggest a fancy name for a restaurant. Only one. Return only the name"
    )

    name_chain = prompt_template_name | llm | StrOutputParser()

    prompt_template_items = PromptTemplate(
        input_variables=['restaurant_name'],
        template="Suggest some menu items for {restaurant_name}. Return it a comma separated list. Only items, no additional information"
    )

    items_chain = prompt_template_items | llm | StrOutputParser()

    chain = (
        RunnablePassthrough.assign(
            restaurant_name=name_chain
        )
        | RunnablePassthrough.assign(
            menu_items=items_chain
    )
    )

    response = chain.invoke({"cuisine": cuisine})

    return response

if __name__ == "__main__":
    print(get_restaurant_name_and_items("Polish"))