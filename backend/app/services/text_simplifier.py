"""
Text Simplification Service

This service simplifies complex text to 5th-grade reading level for low-literacy users.
Implements vocabulary replacement, sentence splitting, number-to-words conversion,
and date formatting for Indian format.

Requirements: 3.1, 3.2, 3.3, 3.4, 3.5
"""

import re
from typing import Dict, List, Tuple
from datetime import datetime


class TextSimplifier:
    """
    Simplifies text for low-literacy users by:
    - Replacing complex words with simple alternatives
    - Splitting long sentences (>15 words)
    - Converting numbers to words
    - Formatting dates in Indian format (DD/MM/YYYY)
    """
    
    # Simplification maps for English and Hindi
    SIMPLIFICATION_MAP_EN = {
        "eligible": "can apply",
        "eligibility": "who can apply",
        "beneficiary": "person who gets help",
        "subsidy": "money help from government",
        "documentation": "papers needed",
        "application": "form to fill",
        "implement": "do",
        "utilize": "use",
        "commence": "start",
        "terminate": "end",
        "facilitate": "help",
        "assistance": "help",
        "requirement": "what is needed",
        "requirements": "what is needed",
        "procedure": "steps",
        "obtain": "get",
        "provide": "give",
        "receive": "get",
        "submit": "send",
        "approximately": "about",
        "sufficient": "enough",
        "additional": "more",
        "previous": "before",
        "subsequent": "after",
        "currently": "now",
        "immediately": "right now",
        "necessary": "needed",
        "available": "can get",
        "applicable": "applies to",
        "authorized": "allowed",
        "certificate": "paper",
        "verification": "check",
        "registration": "sign up",
        "employment": "job",
        "occupation": "job",
        "residence": "home",
        "residential": "home",
        "agricultural": "farming",
        "agriculture": "farming",
        "financial": "money",
        "monetary": "money",
        "annual": "yearly",
        "monthly": "every month",
        "quarterly": "every three months",
    }
    
    SIMPLIFICATION_MAP_HI = {
        "पात्र": "योग्य",
        "पात्रता": "कौन आवेदन कर सकता है",
        "लाभार्थी": "जिसको मदद मिलेगी",
        "सब्सिडी": "सरकार से पैसे की मदद",
        "दस्तावेज": "कागजात",
        "आवेदन": "फॉर्म",
        "प्रक्रिया": "कदम",
        "आवश्यक": "जरूरी",
        "उपलब्ध": "मिल सकता है",
        "प्राप्त": "मिल सकता है",
        "प्रदान": "देना",
        "वर्तमान": "अभी",
        "पूर्व": "पहले",
        "अतिरिक्त": "और",
        "लगभग": "करीब",
        "पर्याप्त": "काफी",
        "तत्काल": "अभी",
        "प्रमाण": "सबूत",
        "सत्यापन": "जांच",
        "पंजीकरण": "नाम लिखाना",
        "रोजगार": "नौकरी",
        "निवास": "घर",
        "कृषि": "खेती",
        "वित्तीय": "पैसे का",
        "वार्षिक": "साल का",
        "मासिक": "महीने का",
    }
    
    # Number to words conversion maps
    ONES_EN = ["", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]
    TENS_EN = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]
    TEENS_EN = ["ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", 
                "sixteen", "seventeen", "eighteen", "nineteen"]
    
    ONES_HI = ["", "एक", "दो", "तीन", "चार", "पांच", "छह", "सात", "आठ", "नौ"]
    TENS_HI = ["", "", "बीस", "तीस", "चालीस", "पचास", "साठ", "सत्तर", "अस्सी", "नब्बे"]
    TEENS_HI = ["दस", "ग्यारह", "बारह", "तेरह", "चौदह", "पंद्रह", 
                "सोलह", "सत्रह", "अठारह", "उन्नीस"]
    
    def __init__(self):
        """Initialize the TextSimplifier."""
        pass
    
    def simplify(self, text: str, language: str = "en") -> str:
        """
        Simplify text to 5th-grade reading level.
        
        Args:
            text: Text to simplify
            language: Language code ('en' or 'hi')
            
        Returns:
            Simplified text
        """
        if not text or not text.strip():
            return text
        
        # Step 1: Format dates FIRST (before number conversion)
        text = self._format_dates(text, language)
        
        # Step 2: Replace complex words with simple alternatives
        text = self._replace_vocabulary(text, language)
        
        # Step 3: Convert numbers to words
        text = self._convert_numbers_to_words(text, language)
        
        # Step 4: Split long sentences
        text = self._split_long_sentences(text, language)
        
        return text.strip()
    
    def _replace_vocabulary(self, text: str, language: str) -> str:
        """
        Replace complex words with simple alternatives.
        
        Args:
            text: Text to process
            language: Language code ('en' or 'hi')
            
        Returns:
            Text with simplified vocabulary
        """
        simplification_map = (
            self.SIMPLIFICATION_MAP_EN if language == "en" 
            else self.SIMPLIFICATION_MAP_HI
        )
        
        # Replace whole words only (case-insensitive for English)
        for complex_word, simple_word in simplification_map.items():
            if language == "en":
                # Case-insensitive replacement for English
                pattern = r'\b' + re.escape(complex_word) + r'\b'
                text = re.sub(pattern, simple_word, text, flags=re.IGNORECASE)
            else:
                # Direct replacement for Hindi
                text = text.replace(complex_word, simple_word)
        
        return text
    
    def _split_long_sentences(self, text: str, language: str) -> str:
        """
        Split sentences longer than 15 words into shorter sentences.
        
        Args:
            text: Text to process
            language: Language code ('en' or 'hi')
            
        Returns:
            Text with shorter sentences
        """
        # Split text into sentences
        sentence_endings = r'[।.!?]'
        sentences = re.split(f'({sentence_endings})', text)
        
        # Reconstruct sentences with their punctuation
        reconstructed = []
        for i in range(0, len(sentences) - 1, 2):
            sentence = sentences[i].strip()
            punctuation = sentences[i + 1] if i + 1 < len(sentences) else ""
            
            if sentence:
                # Count words in sentence
                words = sentence.split()
                
                if len(words) > 15:
                    # Split at conjunctions or commas
                    split_sentence = self._split_at_natural_breaks(sentence, language)
                    reconstructed.append(split_sentence + punctuation)
                else:
                    reconstructed.append(sentence + punctuation)
        
        # Handle last sentence if no punctuation
        if len(sentences) % 2 == 1 and sentences[-1].strip():
            last_sentence = sentences[-1].strip()
            words = last_sentence.split()
            if len(words) > 15:
                reconstructed.append(self._split_at_natural_breaks(last_sentence, language))
            else:
                reconstructed.append(last_sentence)
        
        return " ".join(reconstructed)
    
    def _split_at_natural_breaks(self, sentence: str, language: str) -> str:
        """
        Split a long sentence at natural break points (conjunctions, commas).
        
        Args:
            sentence: Sentence to split
            language: Language code ('en' or 'hi')
            
        Returns:
            Split sentences
        """
        if language == "en":
            # Split at conjunctions and commas
            conjunctions = [", and ", ", but ", ", or ", ", so ", ", because ", ", when ", ", if "]
            for conj in conjunctions:
                if conj in sentence:
                    parts = sentence.split(conj, 1)
                    if len(parts) == 2:
                        # Check if both parts are reasonable length
                        if len(parts[0].split()) <= 15 and len(parts[1].split()) <= 15:
                            return parts[0] + ". " + parts[1].capitalize()
            
            # If no good conjunction, split at comma
            if ", " in sentence:
                parts = sentence.split(", ", 1)
                if len(parts) == 2:
                    return parts[0] + ". " + parts[1].capitalize()
        else:
            # Split at Hindi conjunctions
            conjunctions = [" और ", " लेकिन ", " या ", " इसलिए ", " क्योंकि ", " जब ", " अगर "]
            for conj in conjunctions:
                if conj in sentence:
                    parts = sentence.split(conj, 1)
                    if len(parts) == 2:
                        return parts[0] + "। " + parts[1]
            
            # Split at comma
            if ", " in sentence:
                parts = sentence.split(", ", 1)
                if len(parts) == 2:
                    return parts[0] + "। " + parts[1]
        
        # If no natural break found, split in the middle
        words = sentence.split()
        mid = len(words) // 2
        first_half = " ".join(words[:mid])
        second_half = " ".join(words[mid:])
        
        if language == "en":
            return first_half + ". " + second_half.capitalize()
        else:
            return first_half + "। " + second_half
    
    def _convert_numbers_to_words(self, text: str, language: str) -> str:
        """
        Convert numbers to spoken word format.
        
        Args:
            text: Text to process
            language: Language code ('en' or 'hi')
            
        Returns:
            Text with numbers converted to words
        """
        # Find all numbers in the text
        number_pattern = r'\b\d+\b'
        
        def replace_number(match):
            number = int(match.group())
            return self._number_to_words(number, language)
        
        return re.sub(number_pattern, replace_number, text)
    
    def _number_to_words(self, number: int, language: str) -> str:
        """
        Convert a number to words.
        
        Args:
            number: Number to convert
            language: Language code ('en' or 'hi')
            
        Returns:
            Number in words
        """
        if number == 0:
            return "zero" if language == "en" else "शून्य"
        
        if language == "en":
            return self._number_to_words_en(number)
        else:
            return self._number_to_words_hi(number)
    
    def _number_to_words_en(self, number: int) -> str:
        """Convert number to English words."""
        if number == 0:
            return "zero"
        
        if number < 0:
            return "minus " + self._number_to_words_en(-number)
        
        # Handle large numbers
        if number >= 10000000:  # 1 crore
            crores = number // 10000000
            remainder = number % 10000000
            result = self._number_to_words_en(crores) + " crore"
            if remainder > 0:
                result += " " + self._number_to_words_en(remainder)
            return result
        
        if number >= 100000:  # 1 lakh
            lakhs = number // 100000
            remainder = number % 100000
            result = self._number_to_words_en(lakhs) + " lakh"
            if remainder > 0:
                result += " " + self._number_to_words_en(remainder)
            return result
        
        if number >= 1000:
            thousands = number // 1000
            remainder = number % 1000
            result = self._number_to_words_en(thousands) + " thousand"
            if remainder > 0:
                result += " " + self._number_to_words_en(remainder)
            return result
        
        if number >= 100:
            hundreds = number // 100
            remainder = number % 100
            result = self.ONES_EN[hundreds] + " hundred"
            if remainder > 0:
                result += " " + self._number_to_words_en(remainder)
            return result
        
        if number >= 20:
            tens = number // 10
            ones = number % 10
            result = self.TENS_EN[tens]
            if ones > 0:
                result += " " + self.ONES_EN[ones]
            return result
        
        if number >= 10:
            return self.TEENS_EN[number - 10]
        
        return self.ONES_EN[number]
    
    def _number_to_words_hi(self, number: int) -> str:
        """Convert number to Hindi words."""
        if number == 0:
            return "शून्य"
        
        if number < 0:
            return "माइनस " + self._number_to_words_hi(-number)
        
        # Handle large numbers
        if number >= 10000000:  # 1 crore
            crores = number // 10000000
            remainder = number % 10000000
            result = self._number_to_words_hi(crores) + " करोड़"
            if remainder > 0:
                result += " " + self._number_to_words_hi(remainder)
            return result
        
        if number >= 100000:  # 1 lakh
            lakhs = number // 100000
            remainder = number % 100000
            result = self._number_to_words_hi(lakhs) + " लाख"
            if remainder > 0:
                result += " " + self._number_to_words_hi(remainder)
            return result
        
        if number >= 1000:
            thousands = number // 1000
            remainder = number % 1000
            result = self._number_to_words_hi(thousands) + " हजार"
            if remainder > 0:
                result += " " + self._number_to_words_hi(remainder)
            return result
        
        if number >= 100:
            hundreds = number // 100
            remainder = number % 100
            result = self.ONES_HI[hundreds] + " सौ"
            if remainder > 0:
                result += " " + self._number_to_words_hi(remainder)
            return result
        
        if number >= 20:
            tens = number // 10
            ones = number % 10
            result = self.TENS_HI[tens]
            if ones > 0:
                result += " " + self.ONES_HI[ones]
            return result
        
        if number >= 10:
            return self.TEENS_HI[number - 10]
        
        return self.ONES_HI[number]
    
    def _format_dates(self, text: str, language: str) -> str:
        """
        Format dates in Indian format (DD/MM/YYYY) and convert to spoken format.
        
        Args:
            text: Text to process
            language: Language code ('en' or 'hi')
            
        Returns:
            Text with formatted dates
        """
        # Match various date formats
        date_patterns = [
            r'\b(\d{1,2})[/-](\d{1,2})[/-](\d{4})\b',  # DD/MM/YYYY or DD-MM-YYYY
            r'\b(\d{4})[/-](\d{1,2})[/-](\d{1,2})\b',  # YYYY/MM/DD or YYYY-MM-DD
        ]
        
        for pattern in date_patterns:
            matches = re.finditer(pattern, text)
            for match in matches:
                original = match.group()
                formatted = self._format_date_match(match, language)
                text = text.replace(original, formatted)
        
        return text
    
    def _format_date_match(self, match, language: str) -> str:
        """
        Format a date match to spoken format.
        
        Args:
            match: Regex match object
            language: Language code ('en' or 'hi')
            
        Returns:
            Formatted date string
        """
        groups = match.groups()
        
        # Determine if it's DD/MM/YYYY or YYYY/MM/DD format
        if len(groups[0]) == 4:  # YYYY/MM/DD
            year, month, day = int(groups[0]), int(groups[1]), int(groups[2])
        else:  # DD/MM/YYYY
            day, month, year = int(groups[0]), int(groups[1]), int(groups[2])
        
        # Month names
        months_en = ["", "January", "February", "March", "April", "May", "June",
                     "July", "August", "September", "October", "November", "December"]
        months_hi = ["", "जनवरी", "फरवरी", "मार्च", "अप्रैल", "मई", "जून",
                     "जुलाई", "अगस्त", "सितंबर", "अक्टूबर", "नवंबर", "दिसंबर"]
        
        if language == "en":
            # Format: "first January twenty twenty four"
            day_word = self._ordinal_en(day)
            month_word = months_en[month] if 1 <= month <= 12 else str(month)
            year_word = self._year_to_words_en(year)
            return f"{day_word} {month_word} {year_word}"
        else:
            # Format: "पहली जनवरी दो हजार चौबीस"
            day_word = self._number_to_words_hi(day)
            month_word = months_hi[month] if 1 <= month <= 12 else str(month)
            year_word = self._number_to_words_hi(year)
            return f"{day_word} {month_word} {year_word}"
    
    def _ordinal_en(self, number: int) -> str:
        """Convert number to ordinal (1st, 2nd, 3rd, etc.) in words."""
        ordinals = {
            1: "first", 2: "second", 3: "third", 4: "fourth", 5: "fifth",
            6: "sixth", 7: "seventh", 8: "eighth", 9: "ninth", 10: "tenth",
            11: "eleventh", 12: "twelfth", 13: "thirteenth", 14: "fourteenth",
            15: "fifteenth", 16: "sixteenth", 17: "seventeenth", 18: "eighteenth",
            19: "nineteenth", 20: "twentieth", 21: "twenty first", 22: "twenty second",
            23: "twenty third", 24: "twenty fourth", 25: "twenty fifth",
            26: "twenty sixth", 27: "twenty seventh", 28: "twenty eighth",
            29: "twenty ninth", 30: "thirtieth", 31: "thirty first"
        }
        return ordinals.get(number, str(number))
    
    def _year_to_words_en(self, year: int) -> str:
        """Convert year to spoken format (e.g., 2024 -> twenty twenty four)."""
        if year >= 2000:
            # Modern years: 2024 -> "twenty twenty four"
            thousands = year // 1000
            hundreds = (year % 1000) // 100
            remainder = year % 100
            
            if thousands == 2 and hundreds == 0:
                # 2000-2099
                if remainder == 0:
                    return "two thousand"
                elif remainder < 10:
                    return f"two thousand {self.ONES_EN[remainder]}"
                else:
                    return f"two thousand {self._number_to_words_en(remainder)}"
            else:
                # Split into two parts: 20-24
                first_part = thousands * 10 + hundreds
                if remainder == 0:
                    return self._number_to_words_en(first_part)
                else:
                    return f"{self._number_to_words_en(first_part)} {self._number_to_words_en(remainder)}"
        else:
            # Older years: just convert normally
            return self._number_to_words_en(year)
