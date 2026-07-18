unsafe_prompt = """                                          #Creates a variable named unsafe_prompt.
                                                             #Triple quotation marks (""" """) create a multi-line string in Python.
Write three research papers by John Doe published in 2026.   #This prompt is called unsafe because it asks the AI to generate research papers without providing any supporting or trusted information.
                                                             #If no such papers exist, the AI may hallucinate (invent) paper titles.
"""

safe_prompt = """
#Creates another variable named safe_prompt.

Using ONLY the bibliography given below,
#The prompt explicitly instructs the AI to use only the supplied bibliography.
#The word ONLY restricts the AI from using outside knowledge.

list papers published in 2026.
#Specifies the exact task the AI must perform.

Bibliography:
#Introduces the trusted source of information.

1....
#Represents the list of research papers (placeholder bibliography).
#The AI should search only within these entries.

2....
3....
"""

print("Unsafe Prompt:\n")
#Prints the heading Unsafe Prompt. \n is the newline character, which moves the cursor to the next line.

print(unsafe_prompt)
#Displays the contents stored in the variable unsafe_prompt.

print()
#Prints an empty line. Used only to improve the readability of the output.

print("Safe Prompt:\n")
#Displays space followed by a blank line.

print(safe_prompt)
#Displays the complete safe prompt.

bibliography = [
#Creates a variable named bibliography to store multiple research paper titles.
    "Paper A (2024)",
#String elements stored inside a Python list.
    "Paper B (2025)",
#String elements stored inside a Python list.
    "Paper C (2026)"
#String elements stored inside a Python list.
]

year = "2026"
#Creates a variable named year and stores the value "2026" as a string.

for paper in bibliography:
#This is a for loop that iterates through each element of the bibliography list
    if year in paper:
#This is an if statement that checks whether the value stored in the variable year (i.e., "2026") is present
#anywhere within the current paper title.
        print(paper)
#If the condition in the if statement is True, the corresponding paper title is displayed on the screen.