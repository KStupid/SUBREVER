import sys
sys.path.insert(0, '/home/karan/Desktop/dualipa/unipro')

from common_f import wordrank, meaningretriever

def edit_sentence(sentence, level):
    """
    Splits a sentence into words and checks each one against the CEFR level.
    If a word is too difficult, it appends its dictionary definition.
    """
    words = sentence.split()
    for i in range(len(words)):
        # Get CEFR level and base form of the word
        temp = wordrank.word_to_cefr(words[i])
        cefr_level = temp[1]
        
        # If the word's level is higher than the user's level
        if cefr_level is not None and cefr_level > level:
            # Fetch definition from API
            meaning = meaningretriever.wr(temp)
            
            # Check if meaning is valid (not an error from the API)
            if not (meaning.startswith("Failed") or meaning.startswith("Error")):
                # Format: original_word[definition]
                words[i] = f"{temp[0]}[{meaning}]"
            else:
                # Fallback to original word if definition lookup fails
                words[i] = temp[0]
        else:
            # Word is within level or could not be analyzed
            words[i] = temp[0]
            
    # Reconstruct the sentence
    newsentence = ' '.join(words)
    return newsentence
