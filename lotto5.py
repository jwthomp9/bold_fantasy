import random

def determine_draft_order(teams_with_odds):
    # This dictionary will be updated as teams are picked
    current_teams_and_balls = dict(teams_with_odds) 
    
    draft_order = []

    while current_teams_and_balls: # Loop until all teams are picked
        # Get the names of the teams still in the running
        teams_in_pool = list(current_teams_and_balls.keys())
        # Get their corresponding ball counts (weights)
        balls_in_pool = list(current_teams_and_balls.values())

        # *** CRITICAL ADDITION HERE: Perform the weighted random selection ***
        # random.choices returns a list, so we take the first element [0]
        chosen_team = random.choices(teams_in_pool, weights=balls_in_pool, k=1)[0]
        
        draft_order.append(chosen_team)
        
        # Remove the chosen team from the pool for the next pick
        del current_teams_and_balls[chosen_team] 

    return draft_order

# The rest of your code is good for the reveal part
def reveal_draft_order(draft_order):
    print("\nThe suspense is building...\n")
    for i in range(len(draft_order) - 1, -1, -1): # Iterate correctly from last pick to first
        # It's good to dynamically get the number of picks
        input(f"Press Enter to reveal pick number {i+1}...")
        print(f"Pick number {i+1}: {draft_order[i]}")

    print(f"\nCongratulations to {draft_order[0]} with the #1 pick!\n")

# Enter total balls here
teams_with_odds = {
    "Lotto Team 1": 175,
    "Lotto Team 2": 175,
    "Lotto Team 3": 125,
    "Lotto Team 4": 100,
    "Lotto Team 5": 75,
    "Lotto Team 6": 65,
    "Lotto Team 7": 50,
    "Lotto Team 8": 35
}

# Determine the draft order
draft_order = determine_draft_order(teams_with_odds)

# Start the reveal process
reveal_draft_order(draft_order)
