def create_pet(species, users_name, pet_name):
    # Creates pet and stores pet attributes locally in a dictionary
    # The dictionary is assigned to a global variable in test_tkinter.py
    pet = {
        "owner_name": users_name, # name of the pet's owner
        "pet_name": pet_name, # name of the pet
        "species": species, # species of pet chosen by pet owner 
        "hunger": 50, # starts at 50, increases over time
        "happiness": 50, # starts at 50, decreases over time
        "health": 100, # decreases if pet becomes too hungry
        "balance": 100, # starting money for pet care
        "total_spent": 0, # tracks all money spent on pet care
        "cleanliness": 100, # decreases over time
    }
    return pet
# Feeds pet, reducing hunger and subtracting cost from balance
def feed_pet(pet):
    pet["hunger"] = pet["hunger"] - 20 # subtract hunger by 20 each time pet is fed
    pet["hunger"] = min(100, max(0, pet["hunger"])) # clamps hunger between 0-100
    pet["balance"] -= 10 # feeding costs $10
    pet["total_spent"] += 10 # track total spent
    print(f"You fed {pet['pet_name']}! Hunger is now {pet['hunger']}.")
    return pet
# Plays with pet, increasing happiness and subtracting cost from balance
def play_with_pet(pet):
    pet["happiness"] += 15 # add 15 to happiness each time pet is played with
    pet["happiness"] = min(100, max(0, pet["happiness"])) # clamps happiness between 0-100
    pet["balance"] -= 5 # playing costs $5
    pet["total_spent"] += 5 # track total spent
    print(f"You played with {pet['pet_name']}! Happiness is now {pet['happiness']}. Balance: {pet['balance']}")
# Cleans pet, increasing cleanliness and subtracting cost from balance 
def clean_pet(pet):
    pet["cleanliness"] += 30 # add 30 to cleanliness each time pet is cleaned
    pet["cleanliness"] = min(100, max(0, pet["cleanliness"])) # clamps cleanliness between 0-100
    pet["balance"] -= 5 # cleaning costs $5
    pet["total_spent"] += 5 # track total spent
# Heals pet, increasing health and subtracting cost from balance 
def vet_visit(pet):
    pet["health"] += 30 # add 30 to health each time pet is taken to vet
    pet["health"] = min(100, max(0, pet["health"])) # clamps health between 0-100
    pet["balance"] -= 50 # healing costs $50
    pet["total_spent"] += 50 # track total spent
# Tracks pets mood, if pets happiness is within a certain value, then that pet is in a certain mood
def get_mood(pet):
    if pet["happiness"] > 80: # if pets happiness is above 80, then pet is ecstatic
        return "ecstatic"
    elif pet["happiness"] > 50: # if pets happiness is above 50 but below 80, then pet is happy
        return "happy"
    elif pet["happiness"] > 25: # if pets happiness is above 25 but below 50, then pet is sad
        return "sad" 
    else: # if pets happiness is above 0 but below 25, then pet is miserable
        return "miserable"
    