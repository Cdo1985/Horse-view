class Thoroughbred:
    def __init__(self, name, sire, dam, color, trait):
        self.name = name
        self.sire = sire
        self.dam = dam
        self.color = color
        self.trait = trait

def display_pedigree(horse, depth=0):
    """
    Prints a formatted lineage tree with visible markers.
    """
    prefix = "  " * depth + ("└── " if depth > 0 else "")
    info = f"{horse.name} [{horse.color}] - {horse.trait}"
    print(f"{prefix}{info}")
    
    if depth < 2: # Limit to 3 generations for clarity
        if horse.sire:
            display_pedigree(horse.sire, depth + 1)
        if horse.dam:
            display_pedigree(horse.dam, depth + 1)

# --- Define the Legends ---

# Phar Lap's Lineage
bend_or = Thoroughbred("Bend Or", None, None, "Chestnut", "Source of 'Bend Or' spots")
night_raid = Thoroughbred("Night Raid", bend_or, None, "Bay", "Transmitted the size/stamina")
phar_lap = Thoroughbred("PHAR LAP", night_raid, None, "Red Chestnut", "17 hands, white star, massive heart")

# Black Caviar's Lineage
vain = Thoroughbred("Vain", None, None, "Chestnut", "Legendary Aussie speed")
bel_esprit = Thoroughbred("Bel Esprit", None, vain, "Bay", "The 'Hulking' build source")
black_caviar = Thoroughbred("BLACK CAVIAR", bel_esprit, None, "Brown", "590kg muscle-bound sprinter")

# Winx's Lineage
machiavellian = Thoroughbred("Machiavellian", None, None, "Dark Bay", "Refined Mr. Prospector line")
street_cry = Thoroughbred("Street Cry", machiavellian, None, "Dark Bay", "Toughness and high cadence")
winx = Thoroughbred("WINX", street_cry, None, "Bay", "Leggy 'Elle Macpherson' type")

# Makybe Diva's Lineage
danehill = Thoroughbred("Danehill", None, None, "Bay", "The 'Sire of Sires'")
desert_king = Thoroughbred("Desert King", danehill, None, "Bay", "Classic European stayer build")
makybe_diva = Thoroughbred("MAKYBE DIVA", desert_king, None, "Bay", "Three-time Cup winner, huge girth")

# --- Execute Visualization ---
print("AUSTRALIAN RACING LINEAGE VISUALIZER")
print("=" * 60)
for champion in [phar_lap, black_caviar, winx, makybe_diva]:
    display_pedigree(champion)
    print("-" * 60)