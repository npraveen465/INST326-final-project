class Weapon():
    """Represents a collectible weapon.

    Attributes:
        name (str): The name of the weapon.
        dmg  (int): The damage stat of the weapon.
        desc (str): The description of the weapon.
    """
    __init__(self, name, dmg, desc):
        """Initializes an instance of the Weapon class.

        Args:
            name (str): The name of the weapon.
            dmg  (int): The damage stat of the weapon.
            desc (str): The description of the weapon.
        
        Side effects: Sets all object attributes.
        """
        self.name = name
        self.dmg  = dmg
        self.desc = desc

class Item():
    """Represents a collectible healing item.

    Attributes:
        name (str): The name of the item.
        heal (int): The healing stat of the item.
        desc (str): The description of the item.
    """
    __init__(self, name, heal, desc):
    """Initializes an instance of the Item class.

        Args:
            name (str): The name of the item.
            heal (int): The healing stat of the item.
            desc (str): The description of the item.
        
        Side effects: Sets all object attributes.
        """
        self.name = name
        self.heal = heal
        self.desc = desc