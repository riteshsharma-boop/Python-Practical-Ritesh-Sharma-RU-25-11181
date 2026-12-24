# Name: <Your Name>
# Roll Number: <Your Roll Number>
# Unit: 1
# Question Number: 1.2 - Text Forensics & Password Policy Auditor

def analyze_text(text):
    words = text.split()
    sentences = sum(text.count(end) for end in ".!?")
    if sentences == 0 and text.strip():
        sentences = 1

    upper = sum(1 for c in text if c.isupper())
    lower = sum(1 for c in text if c.islower())
    digits = sum(1 for c in text if c.isdigit())
    spaces = sum(1 for c in text if c.isspace())
    special = len(text) - (upper + lower + digits + spaces)

    cleaned_words = [w.strip(".,!?;:"'()") for w in words]
    palindromes = [w for w in cleaned_words if len(w) > 1 and w.lower() == w.lower()[::-1]]
    reversed_words = " ".join(w[::-1] for w in words)

    # Simple masked preview (masks middle characters of words with >= 4 chars or digits)
    masked_tokens = []
    for w in words:
        if "@" in w:
            name, domain = w.split("@", 1)
            masked_tokens.append(name[0] + "***@" + domain)
        elif w.isdigit() and len(w) >= 4:
            masked_tokens.append("*" * (len(w) - 2) + w[-2:])
        else:
            masked_tokens.append(w)
    masked_preview = " ".join(masked_tokens)

    print("\n--- Text Forensics Report ---")
    print(f"Word Count      : {len(words)}")
    print(f"Sentence Count  : {sentences}")
    print(f"Uppercase Chars : {upper}")
    print(f"Lowercase Chars : {lower}")
    print(f"Digits          : {digits}")
    print(f"Spaces          : {spaces}")
    print(f"Special Symbols : {special}")
    print(f"Palindrome Words: {palindromes}")
    print(f"Reversed Words  : {reversed_words}")
    print(f"Masked Preview  : {masked_preview}")

def audit_password(pwd):
    rules = {
        "Length >= 10": len(pwd) >= 10,
        "Mixed Case (Upper & Lower)": any(c.isupper() for c in pwd) and any(c.islower() for c in pwd),
        "Contains Digit": any(c.isdigit() for c in pwd),
        "Contains Symbol": any(not c.isalnum() and not c.isspace() for c in pwd),
        "No Spaces": not any(c.isspace() for c in pwd),
    }

    score = sum(rules.values())
    print("\n--- Password Policy Audit ---")
    for rule, passed in rules.items():
        status = "PASS" if passed else "FAIL"
        print(f"[{status}] {rule}")
    print(f"Strength Score: {score}/5")

def main():
    paragraph = input("Enter a multi-word paragraph: ")
    password = input("Enter a candidate password: ")
    analyze_text(paragraph)
    audit_password(password)

if __name__ == "__main__":
    main()
