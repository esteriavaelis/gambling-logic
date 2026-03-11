import random

pools = []

def get_rarity():
    rand = random.randint(1, 100)
    if rand <= 60:
        return "Common"
    elif rand <= 80:
        return "Rare"
    elif rand <= 99:
        return "Epic"
    else:
        return "Legendary"
    
def generate(max):
    for i in range(max):
        pools.append(get_rarity())

generate(1000)

for i, rarity in enumerate(pools):
    print(f"{i+1}: {rarity}")  # enumerate gives index + value

legendary_count = sum(1 for r in pools if r == "Legendary")

print(f"Legendaries: {legendary_count} (expected ~10 at 1%)")
print(f"Common: {pools.count('Common')} ({pools.count('Common')/10:.1f}%)")
print(f"Rare: {pools.count('Rare')} ({pools.count('Rare')/10:.1f}%)")
print(f"Epic: {pools.count('Epic')} ({pools.count('Epic')/10:.1f}%)")