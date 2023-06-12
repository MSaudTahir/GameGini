import spacy

# Load the English language model
nlp = spacy.load("en_core_web_sm")

# Input story
story = "The protagonist starts out in a village near the edge of the forest. As they explore, they come across an abandoned farmhouse and investigate it. Inside, they find a key that unlocks the door to an old library. After exploring the library for some time, they stumble upon a secret room filled with ancient books about magic. The protagonist decides to take one of these books home with them as souvenir before leaving back for their village."

# Process the input story using spaCy
doc = nlp(story)

# Iterate over each sentence in the story
for sent in doc.sents:
    # Initialize an empty list to store nouns in the sentence
    nouns = []
    # Iterate over each token in the sentence
    for token in sent:
        # Check if the token is a noun and not a stopword
        if token.pos_ == "NOUN" and not token.is_stop:
            # Check for coreference resolution
            if token._.in_coref:
                # If the token has a coreference, append the coreferent to the list of nouns
                nouns.append(token._.coref_clusters[0].main.text)
            else:
                # If the token does not have a coreference, append it to the list of nouns
                nouns.append(token.text)
    # Print the list of nouns in the sentence
    print(nouns)