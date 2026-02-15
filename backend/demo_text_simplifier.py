"""
Demonstration of TextSimplifier functionality.

This script demonstrates all the features of the TextSimplifier class:
- Vocabulary replacement (English and Hindi)
- Sentence splitting (sentences > 15 words)
- Number-to-words conversion
- Date formatting (Indian format DD/MM/YYYY)
"""

import sys
sys.path.insert(0, '.')

from app.services.text_simplifier import TextSimplifier


def print_section(title):
    """Print a section header."""
    print("\n" + "=" * 70)
    print(f"  {title}")
    print("=" * 70)


def demonstrate_feature(description, text, language="en"):
    """Demonstrate a simplification feature."""
    simplifier = TextSimplifier()
    result = simplifier.simplify(text, language)
    
    print(f"\n{description}")
    print(f"Language: {language.upper()}")
    print(f"\nOriginal:")
    print(f"  {text}")
    print(f"\nSimplified:")
    print(f"  {result}")
    print("-" * 70)


def main():
    """Run all demonstrations."""
    
    print_section("TEXT SIMPLIFIER DEMONSTRATION")
    print("\nThis demonstrates the AI Community Access Assistant's")
    print("text simplification capabilities for low-literacy users.")
    
    # Feature 1: Vocabulary Replacement (English)
    print_section("1. VOCABULARY REPLACEMENT - ENGLISH")
    
    demonstrate_feature(
        "Complex bureaucratic language → Simple everyday words",
        "Eligible beneficiaries can obtain financial assistance through the subsidy program.",
        "en"
    )
    
    demonstrate_feature(
        "Technical terms → Common words",
        "Submit the documentation for verification and registration.",
        "en"
    )
    
    # Feature 2: Vocabulary Replacement (Hindi)
    print_section("2. VOCABULARY REPLACEMENT - HINDI")
    
    demonstrate_feature(
        "जटिल शब्द → सरल शब्द",
        "पात्र लाभार्थी सब्सिडी प्राप्त कर सकते हैं।",
        "hi"
    )
    
    demonstrate_feature(
        "सरकारी भाषा → आसान भाषा",
        "आवेदन के लिए दस्तावेज और प्रमाण पत्र आवश्यक हैं।",
        "hi"
    )
    
    # Feature 3: Number to Words Conversion
    print_section("3. NUMBER TO WORDS CONVERSION")
    
    demonstrate_feature(
        "Small numbers (English)",
        "You will receive 5000 rupees every month.",
        "en"
    )
    
    demonstrate_feature(
        "Large numbers - Lakhs (English)",
        "The scheme provides 200000 rupees annually.",
        "en"
    )
    
    demonstrate_feature(
        "Large numbers - Crores (English)",
        "The total budget is 50000000 rupees.",
        "en"
    )
    
    demonstrate_feature(
        "Numbers in Hindi",
        "आपको हर महीने 6000 रुपये मिलेंगे।",
        "hi"
    )
    
    demonstrate_feature(
        "Large numbers in Hindi",
        "कुल बजट 100000 रुपये है।",
        "hi"
    )
    
    # Feature 4: Date Formatting
    print_section("4. DATE FORMATTING (INDIAN FORMAT)")
    
    demonstrate_feature(
        "DD/MM/YYYY format",
        "The application deadline is 15/03/2024.",
        "en"
    )
    
    demonstrate_feature(
        "Date with hyphens",
        "Submit your form by 01-12-2024.",
        "en"
    )
    
    demonstrate_feature(
        "Dates in Hindi",
        "आवेदन की अंतिम तिथि 25/06/2024 है।",
        "hi"
    )
    
    # Feature 5: Sentence Splitting
    print_section("5. SENTENCE SPLITTING (>15 WORDS)")
    
    demonstrate_feature(
        "Long sentence → Multiple short sentences",
        "You must submit your application form along with all required documents including proof of identity and address to the nearest government office before the deadline expires.",
        "en"
    )
    
    demonstrate_feature(
        "Complex sentence with conjunctions",
        "The scheme provides financial assistance to farmers, and it covers crop insurance, and it includes subsidies for seeds and fertilizers.",
        "en"
    )
    
    # Feature 6: Combined Features
    print_section("6. COMBINED FEATURES")
    
    demonstrate_feature(
        "All features together (English)",
        "Eligible applicants must submit documentation by 01/01/2024 to receive 5000 rupees subsidy for agricultural purposes.",
        "en"
    )
    
    demonstrate_feature(
        "All features together (Hindi)",
        "पात्र आवेदक को 15/03/2024 तक दस्तावेज जमा करके 10000 रुपये की सब्सिडी प्राप्त होगी।",
        "hi"
    )
    
    demonstrate_feature(
        "Government scheme explanation",
        "The PM-KISAN scheme provides 6000 rupees annually to eligible farmers who own agricultural land and submit the required documentation by 31/12/2024.",
        "en"
    )
    
    # Summary
    print_section("SUMMARY")
    print("\nThe TextSimplifier successfully implements:")
    print("  ✓ Vocabulary replacement (English & Hindi)")
    print("  ✓ Sentence splitting (sentences > 15 words)")
    print("  ✓ Number-to-words conversion (including lakhs & crores)")
    print("  ✓ Date formatting (Indian DD/MM/YYYY format)")
    print("  ✓ Combined simplifications for complex text")
    print("\nAll features work together to make text accessible")
    print("for low-literacy users in rural India.")
    print("=" * 70)
    print()


if __name__ == "__main__":
    main()
