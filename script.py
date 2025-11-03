# ---------- OWNER CLASS (master/person) ----------
class Owner:
    def __init__(self, name, address, contact_number):
        self.name = name              # owner's first name
        self.address = address        # home address
        self.contact_number = contact_number  # phone (+234...)


# ---------- DOG CLASS (pet) ----------
class Dog:
    def __init__(self, name, breed, owner):
        self.name = name              # dog's nickname
        self.breed = breed            # e.g. "Scottish Terrier"
        self.owner = owner            # whole Owner object (composition)

    # ---- behaviour ----
    def bark(self):
        print("woof woof")            # simple action


# ---------- MAIN / COMPOSITION DEMO ----------
# create first owner
owner1 = Owner("Paul", "137 Adetola", +234123456789)
# create dog that *belongs* to that owner (composition)
dog1 = Dog("Bruce", "Scottish Terrier", owner1)
dog1.bark()                           # make dog bark
print(dog1.owner.name)                # access owner's name through dog

print()                               # blank line for readability

# second example
owner2 = Owner("Jimmy", "25 Bakare Dowodu street", +234123456789)
dog2 = Dog("Jim", "Irish Wolfhound", owner2)
dog2.bark()
print(dog2.owner.name)                # same pattern: dog→owner→name
