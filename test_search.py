from gradio_client import Client
import sys

try:
    client = Client("victor/websearch")
    result = client.predict(
        query="What is the latest news about OpenAI?",
        search_type="search",
        num_results=4,
        api_name="/search_web"
    )
    print(result)
except Exception as e:
    print(f"Error: {e}")
