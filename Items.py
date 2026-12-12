class Weapon():
    """Represents a collectible weapon.

    Attributes:
        name (str): The name of the weapon.
        dmg  (int): The damage stat of the weapon.
    """
    def __init__(self, name, dmg):
        """Initializes an instance of the Weapon class.

        Args:
            name (str): The name of the weapon.
            dmg  (int): The damage stat of the weapon.
        
        Side effects: Sets all object attributes.
        """
        self.name = name
        self.dmg  = dmg
    
    def __str__(self):
        """Provides informal string representation of self.

        Returns:
            self.name (str): The weapon's name.
        """
        return self.name
        
    def __eq__(self, other):
        """Returns true if self and other object have the same item name
        
        Returns:
            result(boolean): True if objects have the same name, false otherwise
        """
        if not isinstance(other, Weapon):
            return False
        return (self.name == other.name)

    def __hash__(self):
        """Returns hash value of object

        Returns:
            hash(int): hash value of object based on name
        """
        return hash(self.name)


class Item():
    """Represents a collectible healing item.

    Attributes:
        name (str): The name of the item.
        heal (int): The healing stat of the item.
        desc (str): The description of the item.
    """
    def __init__(self, name, heal, desc):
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

    def __str__(self):
        """Provides informal string representation of self.

        Returns:
            self.name (str): The item's name.
        """
        return self.name

    def __eq__(self, other):
        """Returns true if self and other object have the same item name
        
        Returns:
            result(boolean): True if objects have the same name, false otherwise)
        """
        if not isinstance(other, Item):
            return False
        return (self.name == other.name)

    def __hash__(self):
        """Returns hash value of object

        Returns:
            hash(int): hash value of object based on name
        """
        return hash(self.name)
