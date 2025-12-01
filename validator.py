import random
from collections import Counter

# ==========================================
# 1. SETUP: THE TEST DATA
# We use standard test data to verify the MATH works.
# Your specific team names don't matter for the validation algorithm.
# ==========================================
contestants_input = {
    "Contestant A": 175,
    "Contestant B": 175,
    "Contestant C": 125,
    "Contestant D": 100,
    "Contestant E": 75,
    "Contestant F": 65,
    "Contestant G": 20,
    "Contestant H": 10
}

# ==========================================
# 2. YOUR LOGIC (ADAPTED FOR VALIDATION)
# I have pasted your 'determine_draft_order' logic here.
# ==========================================
def run_user_lottery(teams_with_odds):
    # This dictionary will be updated as teams are picked
    current_teams_and_balls = dict(teams_with_odds) 
    
    draft_order = []

    while current_teams_and_balls: # Loop until all teams are picked
        # Get the names of the teams still in the running
        teams_in_pool = list(current_teams_and_balls.keys())
        # Get their corresponding ball counts (weights)
        balls_in_pool = list(current_teams_and_balls.values())

        # *** YOUR LOGIC HERE ***
        # random.choices returns a list, so we take the first element [0]
        chosen_team = random.choices(teams_in_pool, weights=balls_in_pool, k=1)[0]
        
        draft_order.append(chosen_team)
        
        # Remove the chosen team from the pool for the next pick
        del current_teams_and_balls[chosen_team] 

    return draft_order

# ==========================================
# 3. THE VALIDATOR LOOP
# ==========================================
def validate():
    print("Running simulation 10,000 times using YOUR code...")
    
    first_place_counts = Counter()
    
    for _ in range(10000):
        # We run your function
        result_list = run_user_lottery(contestants_input)
        
        # We grab the winner (index 0)
        winner = result_list[0]
        first_place_counts[winner] += 1

    # ==========================================
    # 4. REPORT CARD
    # ==========================================
    print("\n" + "="*60)
    print("VALIDATION REPORT")
    print("="*60)
    
    total_weight = sum(contestants_input.values())
    
    # Check Contestant A (The Heavyweight)
    obs_wins = first_place_counts["Contestant A"]
    obs_pct = (obs_wins / 10000) * 100
    
    # Calculate Expected Percentages
    # 1. Weighted Expectation: 100 tickets / 390 total = 25.6%
    exp_weighted = (contestants_input["Contestant A"] / total_weight) * 100
    
    # 2. Unweighted (Random) Expectation: 1 in 8 = 12.5%
    exp_unweighted = (1 / len(contestants_input)) * 100

    print(f"Contestant A (Highest Odds) won 1st place: {obs_wins} times ({obs_pct:.1f}%)")
    print("-" * 60)
    print(f"Target for WEIGHTED (Correct):   ~{exp_weighted:.1f}%")
    print(f"Target for UNWEIGHTED (Random):  ~{exp_unweighted:.1f}%")
    print("-" * 60)
    
    # FINAL VERDICT
    diff_weighted = abs(obs_pct - exp_weighted)
    diff_unweighted = abs(obs_pct - exp_unweighted)
    
    print("VERDICT:")
    if diff_weighted < 2.0:
        print("✅ PASS: Your script is correctly using Weighted Odds.")
    elif diff_unweighted < 2.0:
        print("❌ FAIL: Your script is treating everyone equally (Unweighted).")
    else:
        print("⚠️  UNCLEAR: The results are weird. Check your logic.")

if __name__ == "__main__":
    validate()