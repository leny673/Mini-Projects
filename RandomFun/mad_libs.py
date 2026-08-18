# Mad Libs - A simple mad libs game that prompts the user for words to fill in the blanks of a story.

# Variable Declaration
# Holds mad libs text
madLibsText = ("\nI've always been a(n) {} fan of {}."
               "\nThey're the reason I aspire to achieve my dreams and be a(n) {}."
               "\nEvery time they {}, I'm totally amazed."
               "\nThey have the most {} style."
               "\nI even try to {} just like them."
               "\nIf I could, I'd trade all my {} to meet them.")
# Requesting user input to insert into the mad libs text
strAdj1 = input("Enter an Adjective: ")
strFPerson = input("Enter a Famous Person's Name: ")
strTitle = input("Enter a Job/Career Title: ")
strVrb1 = input("Enter an Verb: ")
strAdj2 = input("Enter an Adjective: ")
strVrb2 = input("Enter an Verb: ")
strPNoun = input("Enter an Plural Noun: ")
# Using string.format() to insert user's input into the mad libs text to complete it
finalizedMadLibsText = madLibsText.format(strAdj1, strFPerson, strTitle, strVrb1, strAdj2, strVrb2, strPNoun)

# Print the finalized mad libs text
print(finalizedMadLibsText)