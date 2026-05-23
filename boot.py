def main():
    health = 10
    armor = 5
    add_armor(health, armor)

def add_armor(health, armor):
    new_health = health + armor 
    print_health(new_health)

def print_health(new_health):
    print(f"The player now has {new_health} health")

# call entrypoint at the end
main()




def get_max_health(modifier, level):
    return modifier * level


my_modifier = 5
my_level = 10

# don't touch above this line
modifier = 5
level = 10
max_health = get_max_health(modifier, level)

# don't touch below this line

print(f"max_health is: {max_health}")
