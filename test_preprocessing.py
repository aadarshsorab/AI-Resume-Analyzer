
from modules.text_preprocessing import clean_text

sample_text = """
Python Developer with 2 Years Experience!
Skills: Python, Java, MySQL.
"""

cleaned_text = clean_text(sample_text)

print("Original Text:")
print(sample_text)

print("\nCleaned Text:")
print(cleaned_text)