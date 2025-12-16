#PROGRAM 3: Calculate Word Frequency in a Paragraph
import re
def calculate_word_frequency(paragraph):
    """Calculates the frequency of each word in a given paragraph."""
    # Convert to lowercase and remove punctuation (keeping only letters and spaces)
    cleaned_paragraph = re.sub(r'[^\w\s]', '', paragraph).lower()
    words = cleaned_paragraph.split()
    word_freq = {}
    for word in words:
        if word: # Ensure the word is not empty
            word_freq[word] = word_freq.get(word, 0) + 1     
    return word_freq
# Example
text = "Python is a powerful language. Python is easy to learn, and Python is widely used."
frequency_map = calculate_word_frequency(text)
print(f"Paragraph: '{text}'")
print("Word Frequency:", frequency_map)