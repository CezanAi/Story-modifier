#importing library
import random 
#Takes input from the user and stores it in the list

word_list = []
word1 = input("Enter a word related to tech ")
word2 = input("Enter a word related to kitchen ")
word3 = input("Enter a word related to physics ")

#stories 
story1 = f"""The {word1} is becoming self-aware," the intern whispered. He watched as the {word1} calculated the {word3} of the entire building. It wasn't just processing data; it was using a {word2} to tap out Morse code on the pipes. Every time the {word1} completed a cycle, the {word3} shifted, making the {word2} float inches off the counter. "If we don't stop the {word1}," he cried, "the {word3} will collapse and we'll be stuck with nothing but this {word2}!"""

story2 = f"""​To the Professor, a {word2} was more than a tool—it was a probe for measuring {word3}. He hooked his digital {word1} up to the stove to ensure the {word3} remained constant. "Look at the {word1}!" he shouted, waving his {word2} wildly. "The {word3} is peaking!" Suddenly, the {word1} short-circuited, the {word2} melted, and he realized that maybe {word3} shouldn't be applied to making a simple grilled cheese."""

story3 = f"""On the ship's bridge, the {word1} flashed a red alert: "CRITICAL {word3} FAILURE." The Captain didn't grab a wrench; he grabbed a {word2}. He jammed the {word2} into the {word1}'s cooling fan, hoping to stabilize the {word3} manually. It worked. The {word1} hummed back to life, the {word3} leveled out, and the Captain wiped his brow with his apron. "Never underestimate a man with a {word2}," he told the {word1}."""

#storing the stories in a list 
stories_list = [story1, story2, story3]

#printing random story
print(random.choice(stories_list))



