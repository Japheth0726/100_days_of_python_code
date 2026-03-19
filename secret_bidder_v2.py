def find_highest_bidder(bidder_dictionary):
    if not bidder_dictionary:
        print("No bids were placed.")
        return
        
    # 1. Find the highest bid value
    highest_bid = max(bidder_dictionary.values())
    
    # 2. Find all bidders who have the highest bid
    winners = [name for name, bid in bidder_dictionary.items() if bid == highest_bid]
    
    if len(winners) > 1:
        # TIE DETECTED
        print(f"\n--- TIE DETECTED ---")
        print(f"There is a tie between: {', '.join(winners)} at ${highest_bid}")
        print("Starting a tie-breaker round for these bidders only...")
        
        tie_breaker_bids = {}
        for name in winners:
            new_bid = float(input(f"{name}, enter your new tie breaking bid: $"))
            tie_breaker_bids[name] = new_bid
            
        find_highest_bidder(tie_breaker_bids)
        
    else:
        # SINGLE WINNER
        winner = winners[0]
        print(f"\nThe winner is {winner} with a bid of ${highest_bid}")
    
    
continue_bid = True
bids = {}
while continue_bid:
    name = input("What is your name?: ")
    price = float(input("What is your bid?: "))
    bids[name] = price
        
    should_continue = input("Are there other bidders? 'yes' or 'no': ").lower()
    if should_continue == "no":
        continue_bid = False
        find_highest_bidder(bids)
    elif should_continue == "yes":
        print("\n" * 50)
    else:
        print("Wrong choice. Start again.")            
        