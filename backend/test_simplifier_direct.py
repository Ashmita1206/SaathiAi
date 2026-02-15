"""Direct test of TextSimplifier without pytest dependencies."""

import sys
sys.path.insert(0, '.')

from app.services.text_simplifier import TextSimplifier

def test_basic_functionality():
    """Test basic functionality of TextSimplifier."""
    simplifier = TextSimplifier()
    
    print("Testing English vocabulary replacement...")
    text = "You are eligible to receive the subsidy."
    result = simplifier.simplify(text, "en")
    print(f"Input: {text}")
    print(f"Output: {result}")
    assert "can apply" in result
    assert "get" in result
    assert "money help from government" in result
    print("✓ Vocabulary replacement works\n")
    
    print("Testing number conversion...")
    text = "You will receive 5000 rupees."
    result = simplifier.simplify(text, "en")
    print(f"Input: {text}")
    print(f"Output: {result}")
    assert "five thousand" in result
    assert "5000" not in result
    print("✓ Number conversion works\n")
    
    print("Testing date formatting...")
    text = "The deadline is 01/01/2024."
    result = simplifier.simplify(text, "en")
    print(f"Input: {text}")
    print(f"Output: {result}")
    assert "January" in result
    assert "01/01/2024" not in result
    print("✓ Date formatting works\n")
    
    print("Testing sentence splitting...")
    text = "You must submit your application form along with all required documents to the nearest government office before the deadline expires."
    result = simplifier.simplify(text, "en")
    print(f"Input: {text}")
    print(f"Output: {result}")
    sentences = result.split(". ")
    assert len(sentences) > 1
    print(f"Split into {len(sentences)} sentences")
    print("✓ Sentence splitting works\n")
    
    print("Testing Hindi vocabulary replacement...")
    text = "आप पात्र हैं और सब्सिडी प्राप्त कर सकते हैं।"
    result = simplifier.simplify(text, "hi")
    print(f"Input: {text}")
    print(f"Output: {result}")
    assert "योग्य" in result or "सरकार से पैसे की मदद" in result
    print("✓ Hindi vocabulary replacement works\n")
    
    print("Testing Hindi number conversion...")
    text = "आपको 5000 रुपये मिलेंगे।"
    result = simplifier.simplify(text, "hi")
    print(f"Input: {text}")
    print(f"Output: {result}")
    assert "पांच हजार" in result
    assert "5000" not in result
    print("✓ Hindi number conversion works\n")
    
    print("Testing combined simplifications...")
    text = "Eligible applicants must submit documentation by 01/01/2024 to receive 5000 rupees subsidy."
    result = simplifier.simplify(text, "en")
    print(f"Input: {text}")
    print(f"Output: {result}")
    assert "can apply" in result
    assert "send" in result
    assert "papers needed" in result
    assert "five thousand" in result
    assert "January" in result
    print("✓ Combined simplifications work\n")
    
    print("=" * 60)
    print("ALL TESTS PASSED! ✓")
    print("=" * 60)

if __name__ == "__main__":
    test_basic_functionality()
