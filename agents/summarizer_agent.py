from langchain_ollama import OllamaLLM
from langchain_core.prompts import PromptTemplate
import csv

def load_blurbs(file_path="data/player_blurbs.csv"):
    with open(file_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return list(reader)

def generate_summary(player_name, blurbs, model="mistral"):

    text = "\n\n".join([f"{row['date']}: {row['impact'] or row['headline']}" for row in blurbs])

    llm = OllamaLLM(model=model)
    prompt = PromptTemplate.from_template(
        """
You are a fantasy football analyst.
Based on the following news blurbs, summarize the fantasy outlook for {player_name} this week.
News:
{text}
Summary:
        """
    )

    chain = prompt | llm
    result = chain.invoke({"player_name": player_name, "text": text})
    return result

