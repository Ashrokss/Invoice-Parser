#helper.py
from google import genai
import pandas as pd
from config.config import Config

client = genai.Client(api_key=Config.GEMINI_API_KEY)


def extract_structured_data_dynamic(file_path: str):
    file = client.files.upload(file=file_path, config={
                               'display_name': file_path.split('/')[-1].split('.')[0]})
    prompt = (
        "Extract all relevant fields from the following invoice file and return them as a JSON object. "
        "Do not use a fixed schema; infer fields from the document content."
    )
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=[prompt, file],
        config={'response_mime_type': 'application/json'}
    )
    return response.text


def flatten_json(data, parent_key='', sep='_'):
    """Flatten nested JSON for better table representation"""
    items = []
    if isinstance(data, dict):
        for k, v in data.items():
            new_key = f"{parent_key}{sep}{k}" if parent_key else k
            if isinstance(v, dict):
                items.extend(flatten_json(v, new_key, sep=sep).items())
            elif isinstance(v, list):
                for i, item in enumerate(v):
                    if isinstance(item, dict):
                        items.extend(flatten_json(item, f"{new_key}{sep}{i}", sep=sep).items())
                    else:
                        items.append((f"{new_key}{sep}{i}", item))
            else:
                items.append((new_key, v))
    return dict(items)

def json_to_dataframe(json_data):
    """Convert JSON data to pandas DataFrame"""
    if isinstance(json_data, dict):
        # Flatten the JSON
        flattened = flatten_json(json_data)
        # Create DataFrame with key-value pairs
        df = pd.DataFrame(list(flattened.items()), columns=['Field', 'Value'])
        return df
    elif isinstance(json_data, list):
        # If it's a list of objects, normalize it
        return pd.json_normalize(json_data)
    else:
        # If it's a simple value, create a basic DataFrame
        return pd.DataFrame([json_data], columns=['Value'])
