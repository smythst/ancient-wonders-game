class TextComparison:
    """A utility class for flexible text comparison and matching."""
    
    def __init__(self):
        self.prefixes_to_remove = ['the ', 'a ', 'an ']
    
    def normalize_string(self, text):
        """Normalize a string for comparison by removing common prefixes and cleaning up."""
        # Convert to lowercase and strip whitespace
        normalized = text.lower().strip()
        
        # Remove common prefixes like "the", "a", "an"
        for prefix in self.prefixes_to_remove:
            if normalized.startswith(prefix):
                normalized = normalized[len(prefix):]
        
        # Remove extra spaces and punctuation
        normalized = ' '.join(normalized.split())
        normalized = normalized.replace('-', ' ').replace('_', ' ')
        
        return normalized
    
    def calculate_similarity(self, str1, str2):
        """Calculate similarity between two strings using simple character matching."""
        if not str1 or not str2:
            return 0
        
        # Convert to sets of characters for simple similarity
        set1 = set(str1.lower())
        set2 = set(str2.lower())
        
        if not set1 or not set2:
            return 0
        
        # Calculate Jaccard similarity
        intersection = len(set1.intersection(set2))
        union = len(set1.union(set2))
        
        return intersection / union if union > 0 else 0
    
    def is_close_match(self, guess, correct_answer, similarity_threshold=0.8, word_match_ratio=0.7):
        """Check if guess is a close match to the correct answer."""
        # Normalize both strings
        normalized_guess = self.normalize_string(guess)
        normalized_answer = self.normalize_string(correct_answer)
        
        # Exact match after normalization
        if normalized_guess == normalized_answer:
            return True
        
        # Check for common variations
        variations = [
            correct_answer.lower(),
            correct_answer.lower().replace(' of ', ' '),
            correct_answer.lower().replace(' at ', ' '),
            correct_answer.lower().replace('the ', ''),
            correct_answer.lower().replace('a ', ''),
            correct_answer.lower().replace('an ', '')
        ]
        
        normalized_variations = [self.normalize_string(var) for var in variations]
        
        if normalized_guess in normalized_variations:
            return True
        
        # Check for high similarity (for spelling mistakes)
        similarity = self.calculate_similarity(normalized_guess, normalized_answer)
        if similarity >= similarity_threshold:
            return True
        
        # Check if the normalized guess contains the key words of the answer
        guess_words = set(normalized_guess.split())
        answer_words = set(normalized_answer.split())
        
        # If more than the threshold of the key words match, consider it correct
        if len(answer_words) > 0:
            word_match_ratio_actual = len(guess_words.intersection(answer_words)) / len(answer_words)
            if word_match_ratio_actual >= word_match_ratio:
                return True
        
        return False 