import itertools

# ==========================================
# ### INPUT YOUR CONTESTANTS HERE ###
# Enter the Name and their 'Weight' (odds/tickets)
# ==========================================
contestants = {
    "Lotto Team 1": 175,
    "Lotto Team 2": 175,
    "Lotto Team 3": 125,
    "Lotto Team 4": 100,
    "Lotto Team 5": 75,
    "Lotto Team 6": 65,
    "Lotto Team 7": 50,
    "Lotto Team 8": 35
}

# ==========================================
# THE CALCULATION ENGINE
# ==========================================
def calculate_exact_odds(contestants):
    names = list(contestants.keys())
    
    # Initialize a dictionary to hold the sum of probabilities for each rank
    results = {name: [0.0] * len(names) for name in names}

    print("Calculating all 40,320 scenarios... please wait a moment.")
    
    # Iterate through EVERY possible permutation (order of winning)
    for p in itertools.permutations(names):
        
        sequence_prob = 1.0
        current_pool = contestants.copy()
        current_total_weight = sum(current_pool.values())
        
        possible = True
        
        for winner in p:
            weight = current_pool[winner]
            
            # Probability of this person winning this specific spot
            prob_step = weight / current_total_weight
            sequence_prob *= prob_step
            
            # Remove winner from pool for next step
            current_total_weight -= weight
            
            if sequence_prob == 0:
                possible = False
                break
        
        # Add this sequence's probability to the totals
        if possible:
            for rank, winner in enumerate(p):
                results[winner][rank] += sequence_prob

    return results

# ==========================================
# RUN AND FORMAT OUTPUT
# ==========================================
final_data = calculate_exact_odds(contestants)

# Print Header
print("\n" + "="*118)
headers = f"{'NAME':<15} | {'1st':<8} | {'2nd':<8} | {'3rd':<8} | {'4th':<8} | {'5th':<8} | {'6th':<8} | {'7th':<8} | {'8th':<8}"
print(headers)
print("="*118)

# Print Rows
for name, probs in final_data.items():
    # Format probabilities as percentages
    prob_strs = [f"{p*100:5.1f}% ".ljust(8) for p in probs]
    row_str = " | ".join(prob_strs)
    print(f"{name:<15} | {row_str}")