import re
import random
from rules import rules

def get_response(user_input):
    """
    Process user input and return an appropriate response based on rules.
    Uses keyword matching, regex patterns, and priority system.
    """
    user_input_lower = user_input.lower().strip()
    
    # Store matching intents with their scores
    matches = []
    
    for intent, rule_data in rules.items():
        if intent == "fallback":
            continue
        
        score = 0
        keyword_count = 0
        pattern_count = 0
        
        # Check keyword matches (exact substring)
        keywords = rule_data.get("keywords", [])
        for keyword in keywords:
            if keyword in user_input_lower:
                keyword_count += 1
                score += 5  # Higher weight per keyword
        
        # Bonus for multiple keyword matches
        if keyword_count > 1:
            score += keyword_count * 2
        
        # Check regex pattern matches (higher weight)
        patterns = rule_data.get("patterns", [])
        for pattern in patterns:
            try:
                if re.search(pattern, user_input_lower):
                    pattern_count += 1
                    score += 7  # Even higher weight for pattern matches
            except:
                pass
        
        # Bonus for multiple pattern matches
        if pattern_count > 1:
            score += pattern_count * 3
        
        # Only add if there's a meaningful match
        if score > 0:
            priority = rule_data.get("priority", 1)
            matches.append((intent, score, priority, pattern_count, keyword_count))
    
    # Sort by pattern_count first (more patterns = more specific)
    # then by score, then by priority
    if matches:
        matches.sort(key=lambda x: (x[3], x[1], x[2]), reverse=True)
        best_intent = matches[0][0]
        responses = rules[best_intent].get("responses", [])
        
        # Return a random response for variety
        if responses:
            return random.choice(responses)
    
    # Fallback response if no matches
    fallback_responses = rules.get("fallback", {}).get("responses", [])
    if fallback_responses:
        return random.choice(fallback_responses)
    
    return "Sorry, I don't understand your question. Please try asking about our courses, fees, admissions, or placements."