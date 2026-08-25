from collections import Counter
import string

def count_word_frequency(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            text = file.read().lower()
            
            # Punctuation remove karna taaki clean words milein
            for punctuation in string.punctuation:
                text = text.replace(punctuation, '')
                
            words = text.split()
            
            if not words:
                print("File is empty!")
                return
            
            # Har word ka frequency count karna
            word_counts = Counter(words)
            
            # Alphabetical order me sort karke display karna
            print("\nWord Frequency (Alphabetical Order):")
            print("-----------------------------------")
            for word in sorted(word_counts.keys()):
                print(f"{word} : {word_counts[word]}")
                
    except FileNotFoundError:
        print(f"Error: The file '{file_path}' was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

def main():
    print("--- Word Frequency Counter ---")
    file_path = input("Enter the text file path (e.g., sample.txt): ")
    count_word_frequency(file_path)

if __name__ == "__main__":
    main()