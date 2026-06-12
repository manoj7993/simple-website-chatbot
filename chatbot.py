import re

KB_FILE = "knowledge_base.txt"

# Basic stop words to ignore during keyword matching
STOPWORDS = set([
    'what', 'is', 'the', 'a', 'an', 'are', 'do', 'does', 'did', 'company', 
    'provide', 'available', 'how', 'why', 'can', 'i', 'we', 'they', 'it', 
    'for', 'to', 'of', 'and', 'in', 'on', 'with', 'about', 'our', 'your', 
    'has', 'have', 'from', 'does', 'this'
])

def load_knowledge_base():
    """Loads the scraped lines from the knowledge base file."""
    try:
        with open(KB_FILE, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        return [line.strip() for line in lines if line.strip()]
    except FileNotFoundError:
        return []

def get_keywords(question):
    """Extracts meaningful keywords from the user question."""
    # Convert to lowercase and extract words
    words = re.findall(r'\b\w+\b', question.lower())
    # Filter out stopwords
    return set([word for word in words if word not in STOPWORDS])

def get_answer(question, knowledge_lines):
    """Finds the most relevant paragraph from the knowledge base using keyword matching."""
    keywords = get_keywords(question)
    
    if not keywords:
        return "I couldn't identify specific service or topic keywords in your question. Could you rephrase?"

    best_match = None
    max_score = 0
    
    # We combine adjacent lines to provide better context in the answer.
    # Often a heading matches keywords, but the actual info is in the next line.
    chunks = []
    for i in range(len(knowledge_lines)):
        start = max(0, i - 1)
        end = min(len(knowledge_lines), i + 2)
        chunks.append(" ".join(knowledge_lines[start:end]))

    # Score each chunk based on keyword overlaps
    for chunk in chunks:
        chunk_words = set(re.findall(r'\b\w+\b', chunk.lower()))
        score = len(keywords.intersection(chunk_words))
        
        if score > max_score:
            max_score = score
            best_match = chunk

    if max_score > 0:
        return best_match
    else:
        return "I'm sorry, I couldn't find an answer to that question on the website."
