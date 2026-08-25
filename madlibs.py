import random

def Hospital_life( Number, Measure_of_time, Mode_of_Transportation, Adjective,
                   Adjective2, Noun, Color, Part_of_the_Body_, Verb, Number2, 
                   Noun2, Noun3, _Part_of_the_Body_2, Noun4, _Adjective3, 
                   Silly_Word_ ):

    return f"""It was about {Number} {Measure_of_time} ago when I arrived at the
            hospital in a {Mode_of_Transportation}. The hospital is 
            {get_article(Adjective)} {Adjective} place, there are a lot of 
            {Adjective2} {Noun} here. There are nurses here who have {Color} 
            {Part_of_the_Body_}. If someone wants to come into my room I told them
            that they have to {Verb} first. I've decorated my room with {Number2} 
            {Noun2}. Today I talked to a doctor and they were wearing a {Noun3} on 
            their {_Part_of_the_Body_2}. I heard that all doctors {Verb} {Noun4} 
            every day for breakfast. The most {_Adjective3} thing about being in the 
            hospital is the {Silly_Word_} {Noun}!"""

def Wild_life( _Proper_Noun_Persons_Name, Noun , Adjective_Feeling, Verb, 
               Adjective_Feeling_2, Animal, Verb2_, Color, _Verb_ending_in_ing_,
               Adverb_ending_in_ly, Number, Measure_of_Time, Silly_Word, Noun2 ):

    return f"""This weekend I am going camping with {_Proper_Noun_Persons_Name}. 
            I packed my lantern, sleeping bag, and {Noun}. I am so {Adjective_Feeling}
            to {Verb} in a tent. I am {Adjective_Feeling_2} we might see a(n) 
            {get_article(Animal)} {Animal}, I hear they're kind of dangerous. While 
            we're camping, we are going to hike, fish, and {Verb2_}. I have heard 
            that the {Color} lake is great for {_Verb_ending_in_ing_}. Then we will 
            {Adverb_ending_in_ly} hike through the forest for {Number} 
            {Measure_of_Time}. If I see a {Color} {Animal} while hiking, I am going 
            to bring it home as a pet! At night we will tell {Number} {Silly_Word} 
            stories and roast {Noun2} around the campfire!!"""

def Castle_life( Proper_Noun_Persons_Name_, Adjective, Color, Animal, Place, 
                 Adjective2, Magical_Creature_Plural, Adjective3, 
                 Magical_Creature_Plural2, _Room_in_a_House, Noun, Noun2, 
                 NounPlural3, Adjective4, _Noun_Plural4, Number, 
                 _Measure_of_time, Verb_ending_in_ing, Adjective5, Noun5 ):

    return f"""Dear {Proper_Noun_Persons_Name_}, I am writing to you from a 
            {Adjective} castle in an enchanted forest. I found myself here one
            day after going for a ride on a {Color} {Animal} in {Place}. There 
            are {Adjective2} {Magical_Creature_Plural} and {Adjective3} 
            {Magical_Creature_Plural2} here! In the {_Room_in_a_House} there 
            is a pool full of {Noun}. I fall asleep each night on a {Noun2} of 
            {NounPlural3} and dream of {Adjective4} {_Noun_Plural4}. It 
            feels as though I have lived here for {Number} {_Measure_of_time}. 
            I hope one day you can visit, although the only way to get here 
            now is {Verb_ending_in_ing} on a {Adjective5} {Noun5}!!"""

def get_article(word):

    if word[0].lower() in "aeiou":

        return "an"
    
    return "a"

def ask(prompt, ending=None):
    while True:
        value = input(f"{prompt}: ").strip()

        if not value or value.isdigit():
            print(f"{prompt}!")
            continue

        if ending and not value.lower().endswith(ending):
            print(f"The word must end with '{ending}'!")
            continue

        return value


def ask_number(prompt):
    while True:
        try:
            return int(input(f"{prompt}: ").strip())
        except ValueError:
            print("Please enter a number!")

def main():
    print("""Where were you at Mad Libs?
1. Hospital life
2. Wild life
3. Castle life""")

    choice = input("Choose your story line (1/2/3): ")

    if choice == "1":
              Number = ask_number("Write a number")
              Measure_of_time = ask("Write a measure of time")
              Mode_of_Transportation = ask("Write a mode of transportation")
              Adjective = ask("Write an adjective")
              Adjective2 = ask("Write another adjective")
              Noun = ask("Write a noun")
              Color = ask("Write a color")
              Part_of_the_Body_ = ask("Write a part of the body")
              Verb = ask("Write a verb")
              Number2 = ask_number("Write another number")
              Noun2 = ask("Write another noun")
              Noun3 = ask("Write another noun")
              _Part_of_the_Body_2 = ask("Write another part of the body")
              Noun4 = ask("Write another noun")
              _Adjective3 = ask("Write another adjective")
              Silly_Word_ = ask("Write a silly word")

              story = Hospital_life( Number, Measure_of_time, Mode_of_Transportation,
                               Adjective, Adjective2, Noun, Color, 
                               Part_of_the_Body_, Verb, Number2, Noun2, Noun3, 
                               _Part_of_the_Body_2, Noun4, _Adjective3, 
                               Silly_Word_ )

    if choice == "2":
              _Proper_Noun_Persons_Name = ask("Write a person's name")
              Noun = ask("Write a noun")
              Adjective_Feeling = ask("Write an adjective for feeling")
              Verb = ask("Write a verb")
              Adjective_Feeling_2 = ask("Write another adjective for feeling")
              Animal = ask("Write an animal")
              Color = ask("Write a color")
              Verb2_ = ask("Write another verb")
              _Verb_ending_in_ing_ = ask("Write a verb ending in ing")
              Adverb_ending_in_ly = ask("Write an adverb ending in ly")
              Number = ask_number("Write a number")
              Measure_of_Time = ask("Write a measure of time")
              Silly_Word = ask("Write a silly word")
              Noun2 = ask("Write another noun")

              story = Wild_life( _Proper_Noun_Persons_Name, Noun , Adjective_Feeling,
                                Verb, Adjective_Feeling_2, Animal, Verb2_, Color, 
                                _Verb_ending_in_ing_, Adverb_ending_in_ly, Number, 
                                Measure_of_Time, Silly_Word, Noun2 )

    if choice == "3":
              Proper_Noun_Persons_Name_ = ask("Write a person's name")
              Adjective = ask("Write an adjective")
              Color = ask("Write a color")
              Animal = ask("Write an animal")
              Place = ask("Write a place")
              Adjective2 = ask("Write another adjective")
              Magical_Creature_Plural = ask("Write a magical creature (plural)")
              Adjective3 = ask("Write another adjective")
              Magical_Creature_Plural2 = ask("Write another magical creature (plural)")
              _Room_in_a_House = ask("Write a room in a house")
              Noun = ask("Write a noun")
              Noun2 = ask("Write another noun")
              NounPlural3 = ask("Write a noun (plural)")
              Adjective4 = ask("Write another adjective")
              _Noun_Plural4 = ask("Write another noun (plural)")
              Number = ask_number("Write a number")
              _Measure_of_time = ask("Write a measure of time")
              Verb_ending_in_ing = ask("Write a verb ending in ing")
              Adjective5 = ask("Write another adjective")
              Noun5 = ask("Write another noun")
    
              story = Castle_life( Proper_Noun_Persons_Name_, Adjective, Color, 
                                  Animal, Place, Adjective2, Magical_Creature_Plural,
                                  Adjective3, Magical_Creature_Plural2, 
                                  _Room_in_a_House, Noun, Noun2, NounPlural3, 
                                  Adjective4, _Noun_Plural4, Number, 
                                  _Measure_of_time, Verb_ending_in_ing, 
                                  Adjective5, Noun5 )

    else:
        print("There is no story line for this choice.")
        return

    print("\n--- Your Mad Libs Vibe ---")
    print(story)


if __name__ == "__main__":
    main()


