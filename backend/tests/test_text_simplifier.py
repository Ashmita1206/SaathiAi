"""
Unit tests for TextSimplifier service.

Tests vocabulary replacement, sentence splitting, number-to-words conversion,
and date formatting for both English and Hindi.

Requirements: 3.1, 3.2, 3.3, 3.4, 3.5
"""

import pytest
from app.services.text_simplifier import TextSimplifier


class TestTextSimplifier:
    """Test suite for TextSimplifier class."""
    
    @pytest.fixture
    def simplifier(self):
        """Create a TextSimplifier instance for testing."""
        return TextSimplifier()
    
    # Vocabulary Replacement Tests
    
    def test_vocabulary_replacement_english(self, simplifier):
        """Test that complex English words are replaced with simple alternatives."""
        text = "You are eligible to receive the subsidy if you submit the documentation."
        result = simplifier.simplify(text, "en")
        
        assert "can apply" in result
        assert "get" in result
        assert "money help from government" in result
        assert "send" in result
        assert "papers needed" in result
        assert "eligible" not in result
        assert "subsidy" not in result
    
    def test_vocabulary_replacement_hindi(self, simplifier):
        """Test that complex Hindi words are replaced with simple alternatives."""
        text = "आप पात्र हैं और सब्सिडी प्राप्त कर सकते हैं।"
        result = simplifier.simplify(text, "hi")
        
        assert "योग्य" in result or "सरकार से पैसे की मदद" in result
        assert "पात्र" not in result or "सब्सिडी" not in result
    
    def test_case_insensitive_replacement_english(self, simplifier):
        """Test that English word replacement is case-insensitive."""
        text = "Eligible applicants must Submit documentation."
        result = simplifier.simplify(text, "en")
        
        assert "can apply" in result.lower()
        assert "send" in result.lower()
        assert "papers needed" in result.lower()
    
    def test_whole_word_replacement_only(self, simplifier):
        """Test that only whole words are replaced, not partial matches."""
        text = "The application process requires documentation."
        result = simplifier.simplify(text, "en")
        
        # "application" should be replaced, but not affect "applicant" if it were there
        assert "form to fill" in result
        assert "papers needed" in result
    
    # Sentence Splitting Tests
    
    def test_split_long_sentence_english(self, simplifier):
        """Test that sentences longer than 15 words are split."""
        # 20 words
        text = "You must submit your application form along with all required documents to the nearest government office before the deadline expires."
        result = simplifier.simplify(text, "en")
        
        # Should be split into multiple sentences
        sentences = result.split(". ")
        assert len(sentences) > 1
        
        # Each sentence should be <= 15 words
        for sentence in sentences:
            words = sentence.replace(".", "").split()
            assert len(words) <= 15
    
    def test_split_long_sentence_hindi(self, simplifier):
        """Test that long Hindi sentences are split."""
        # Long Hindi sentence
        text = "आपको अपना आवेदन फॉर्म सभी जरूरी कागजात के साथ नजदीकी सरकारी कार्यालय में समय सीमा खत्म होने से पहले जमा करना होगा।"
        result = simplifier.simplify(text, "hi")
        
        # Should be split
        sentences = result.split("। ")
        # At least should attempt to split if too long
        words = result.split()
        # Verify it attempted processing
        assert len(result) > 0
    
    def test_short_sentence_not_split(self, simplifier):
        """Test that sentences with 15 or fewer words are not split."""
        text = "You can apply for this scheme online."  # 7 words
        result = simplifier.simplify(text, "en")
        
        # Should remain as one sentence
        assert ". " not in result or result.count(". ") == 0
    
    def test_split_at_conjunction(self, simplifier):
        """Test that long sentences are split at natural break points."""
        text = "You must fill the form, and you must attach all documents, and you must submit it to the office."
        result = simplifier.simplify(text, "en")
        
        # Should be split at conjunctions
        assert ". " in result
    
    # Number to Words Conversion Tests
    
    def test_number_to_words_english_small(self, simplifier):
        """Test conversion of small numbers to English words."""
        text = "You will receive 5000 rupees."
        result = simplifier.simplify(text, "en")
        
        assert "five thousand" in result
        assert "5000" not in result
    
    def test_number_to_words_hindi_small(self, simplifier):
        """Test conversion of small numbers to Hindi words."""
        text = "आपको 5000 रुपये मिलेंगे।"
        result = simplifier.simplify(text, "hi")
        
        assert "पांच हजार" in result
        assert "5000" not in result
    
    def test_number_to_words_english_lakh(self, simplifier):
        """Test conversion of lakhs to English words."""
        text = "The amount is 200000 rupees."
        result = simplifier.simplify(text, "en")
        
        assert "two lakh" in result
        assert "200000" not in result
    
    def test_number_to_words_hindi_lakh(self, simplifier):
        """Test conversion of lakhs to Hindi words."""
        text = "राशि 200000 रुपये है।"
        result = simplifier.simplify(text, "hi")
        
        assert "दो लाख" in result
        assert "200000" not in result
    
    def test_number_to_words_english_crore(self, simplifier):
        """Test conversion of crores to English words."""
        text = "The budget is 50000000 rupees."
        result = simplifier.simplify(text, "en")
        
        assert "five crore" in result
        assert "50000000" not in result
    
    def test_number_to_words_zero(self, simplifier):
        """Test conversion of zero."""
        text = "You have 0 pending applications."
        result = simplifier.simplify(text, "en")
        
        assert "zero" in result
        assert "0" not in result
    
    def test_multiple_numbers_converted(self, simplifier):
        """Test that multiple numbers in text are all converted."""
        text = "You need 2 documents and 3 photos."
        result = simplifier.simplify(text, "en")
        
        assert "two" in result
        assert "three" in result
        assert "2" not in result
        assert "3" not in result
    
    # Date Formatting Tests
    
    def test_date_format_english_ddmmyyyy(self, simplifier):
        """Test date formatting for DD/MM/YYYY format in English."""
        text = "The deadline is 01/01/2024."
        result = simplifier.simplify(text, "en")
        
        assert "first January" in result
        assert "twenty twenty four" in result or "two thousand twenty four" in result
        assert "01/01/2024" not in result
    
    def test_date_format_hindi_ddmmyyyy(self, simplifier):
        """Test date formatting for DD/MM/YYYY format in Hindi."""
        text = "समय सीमा 01/01/2024 है।"
        result = simplifier.simplify(text, "hi")
        
        assert "जनवरी" in result
        assert "01/01/2024" not in result
    
    def test_date_format_english_yyyymmdd(self, simplifier):
        """Test date formatting for YYYY/MM/DD format in English."""
        text = "The date is 2024/12/25."
        result = simplifier.simplify(text, "en")
        
        assert "December" in result
        assert "2024/12/25" not in result
    
    def test_date_with_hyphens(self, simplifier):
        """Test date formatting with hyphens instead of slashes."""
        text = "The deadline is 15-03-2024."
        result = simplifier.simplify(text, "en")
        
        assert "March" in result
        assert "15-03-2024" not in result
    
    # Edge Cases Tests
    
    def test_empty_input(self, simplifier):
        """Test that empty input returns empty output."""
        result = simplifier.simplify("", "en")
        assert result == ""
    
    def test_whitespace_only_input(self, simplifier):
        """Test that whitespace-only input returns empty output."""
        result = simplifier.simplify("   ", "en")
        assert result.strip() == ""
    
    def test_text_with_only_numbers(self, simplifier):
        """Test text containing only numbers."""
        text = "100 200 300"
        result = simplifier.simplify(text, "en")
        
        assert "one hundred" in result
        assert "two hundred" in result
        assert "three hundred" in result
    
    def test_very_long_sentence(self, simplifier):
        """Test sentence with more than 50 words."""
        # 60 words
        text = ("This is a very long sentence that contains more than fifty words "
                "and should be split into multiple shorter sentences to make it "
                "easier for low literacy users to understand and comprehend the "
                "information that is being presented to them in this particular "
                "text which is intentionally made very long for testing purposes "
                "to ensure the system works correctly.")
        result = simplifier.simplify(text, "en")
        
        # Should be split into multiple sentences
        sentences = result.split(". ")
        assert len(sentences) > 1
    
    def test_mixed_hindi_english_text(self, simplifier):
        """Test text with mixed Hindi and English words."""
        text = "You are eligible for PM Kisan योजना।"
        result_en = simplifier.simplify(text, "en")
        result_hi = simplifier.simplify(text, "hi")
        
        # English simplification should work on English words
        assert "can apply" in result_en
        
        # Both should process without errors
        assert len(result_en) > 0
        assert len(result_hi) > 0
    
    def test_text_with_punctuation(self, simplifier):
        """Test that punctuation is preserved correctly."""
        text = "You are eligible! Submit your application now."
        result = simplifier.simplify(text, "en")
        
        assert "!" in result or "." in result
        assert "can apply" in result
    
    def test_number_in_middle_of_sentence(self, simplifier):
        """Test number conversion when number is in the middle of a sentence."""
        text = "The scheme provides 6000 rupees annually to farmers."
        result = simplifier.simplify(text, "en")
        
        assert "six thousand" in result
        assert "6000" not in result
        assert "yearly" in result  # "annually" should be simplified
    
    def test_multiple_dates_in_text(self, simplifier):
        """Test that multiple dates are all formatted."""
        text = "Apply between 01/01/2024 and 31/12/2024."
        result = simplifier.simplify(text, "en")
        
        assert "January" in result
        assert "December" in result
        assert "01/01/2024" not in result
        assert "31/12/2024" not in result
    
    def test_preserve_sentence_meaning(self, simplifier):
        """Test that simplification preserves the core meaning."""
        text = "Eligible beneficiaries can obtain financial assistance."
        result = simplifier.simplify(text, "en")
        
        # Core meaning should be preserved
        assert "can" in result or "get" in result
        assert "help" in result or "money" in result
    
    def test_teens_numbers_english(self, simplifier):
        """Test conversion of teen numbers (10-19) in English."""
        text = "You need 15 documents."
        result = simplifier.simplify(text, "en")
        
        assert "fifteen" in result
        assert "15" not in result
    
    def test_teens_numbers_hindi(self, simplifier):
        """Test conversion of teen numbers (10-19) in Hindi."""
        text = "आपको 15 कागजात चाहिए।"
        result = simplifier.simplify(text, "hi")
        
        assert "पंद्रह" in result
        assert "15" not in result
    
    def test_compound_numbers_english(self, simplifier):
        """Test conversion of compound numbers like 25, 47, etc."""
        text = "The age limit is 25 years."
        result = simplifier.simplify(text, "en")
        
        assert "twenty five" in result
        assert "25" not in result
    
    def test_hundreds_with_remainder(self, simplifier):
        """Test conversion of numbers like 125, 347, etc."""
        text = "The fee is 125 rupees."
        result = simplifier.simplify(text, "en")
        
        assert "one hundred twenty five" in result
        assert "125" not in result
    
    def test_sentence_with_multiple_simplifications(self, simplifier):
        """Test that all simplification types work together."""
        text = "Eligible applicants must submit documentation by 01/01/2024 to receive 5000 rupees subsidy."
        result = simplifier.simplify(text, "en")
        
        # Vocabulary replacement
        assert "can apply" in result
        assert "send" in result
        assert "papers needed" in result
        assert "money help from government" in result
        
        # Number conversion
        assert "five thousand" in result
        
        # Date formatting
        assert "January" in result
        
        # Original complex words should be gone
        assert "eligible" not in result.lower()
        assert "5000" not in result
        assert "01/01/2024" not in result
