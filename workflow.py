import pandas as pd
import os
import json
import time
from openai import OpenAI
from dotenv import load_dotenv

# Load API key from .env
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def classify_product(product_name, category, description):
    prompt = f"""
    You are an AI assistant helping classify toy products.

    Product Name: {product_name}
    Category: {category}
    Description: {description}

    Tasks:
    1. Assign a marketing tone: (Fun, Educational, Collectible, Outdoor, Electronic)
    2. Flag any safety or pricing concerns.
    3. Return a short 1 sentence internal summary.

    Respond ONLY in valid JSON like:
    {{
        "tone": "",
        "concerns": "",
        "summary": ""
    }}
    """

    print(f"Calling OpenAI for: {product_name}")

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a structured product analysis assistant."},
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content


def run_workflow(csv_path):
    print(">>> ENTERED run_workflow() <<<")
    print("Starting workflow...")

    df = pd.read_csv(csv_path)

    results = []

    for index, row in df.iterrows():

        product_name = row["product_name"]
        category = row["category"]
        price = row["price"]
        description = row["description"]

        if price <= 0:
            print(f"Skipping invalid product: {product_name} (invalid price)")
            continue

        print("-----")
        print(f"Processing: {product_name}")

        try:
            ai_result = classify_product(product_name, category, description)

            # Convert AI JSON string into Python dictionary
            try:
                ai_data = json.loads(ai_result)
            except json.JSONDecodeError:
                print("JSON parsing failed. Raw output:")
                print(ai_result)
                ai_data = {
                    "tone": "Unknown",
                    "concerns": "Unknown",
                    "summary": "Parsing failed"
                }

        except Exception as e:
            print("OpenAI API error:", e)
            ai_data = {
                "tone": "Error",
                "concerns": "Error",
                "summary": "API call failed"
            }

        print("Tone:", ai_data["tone"])
        print("Concerns:", ai_data["concerns"])
        print("Summary:", ai_data["summary"])

        results.append({
            "product_name": product_name,
            "category": category,
            "price": price,
            "description": description,
            "tone": ai_data["tone"],
            "concerns": ai_data["concerns"],
            "summary": ai_data["summary"]
        })

        time.sleep(1)  # basic rate limiting

    # Save results
    results_df = pd.DataFrame(results)
    results_df.to_csv("output/products_with_ai.csv", index=False)

    print("Workflow completed.")
    print("Results saved to products_with_ai.csv")
