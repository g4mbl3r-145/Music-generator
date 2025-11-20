from mira_sdk import MiraClient, Flow
from dotenv import load_dotenv
import os
from convert import text_to_song
# Load environment variables from .env file
load_dotenv()

api_key = os.getenv("API_KEY")

# Initialize the client
client = MiraClient(config={"API_KEY": api_key})

flow = Flow(source="flow.yaml")

input_dict = {"topic": "Hard Life", "style": "Lil Wayne"}

response = client.flow.test(flow, input_dict)

# print(response)
# print(type(response))
print(response["result"])
after_verse = response["result"].split("Verse", 1)[1].strip()
# print(after_verse)
text_to_song(after_verse)
