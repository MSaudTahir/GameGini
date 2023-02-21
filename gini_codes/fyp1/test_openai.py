import openai

openai.api_key = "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"

prompt = """Generate a short linear story for an interactive story video game, with no backstory or time skips. The story must be short, so that it can be made to experience in less than 2 minutes. After the story, list the characters, objects, terrain type, and buildings/places. The output should follow the pattern of the JSON object with keys {"story":"", "nouns":[""], "objects":[""], "terrain":"", "buildings":[""]}. There should be no other output after this text than the JSON object."""

response = openai.Completion.create(
model="text-davinci-003",
prompt=prompt,
temperature=0.9,
max_tokens=2048,
top_p=1,
frequency_penalty=0,
presence_penalty=0
)

print(response.choices[0].text)