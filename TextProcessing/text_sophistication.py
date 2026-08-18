# Text Sophistication Algorithm - Analyze text complexity at different reading levels
str4thGrade = "The moon seems to change shape every night. These shapes are called moon phases. The cycle starts with the new moon, which we can't see because it's between the Earth and the sun. Then, as the moon moves, we see more of it lit up, first a crescent, then a half moon, and finally a full moon, which is all bright and round. After the full moon, it looks like the moon is shrinking, going back through the half moon and crescent until it's new again. This whole cycle takes about a month."
str10thGrade = "The moon goes through different phases, which make it look like it's changing shape. This happens over a cycle called a lunar month, lasting about 29.5 days. It starts with the new moon, when the moon is lined up between Earth and the sun, showing us its shadowed side. As the moon moves, we see more of its sunlit side, moving through crescent to quarter, then to a full moon when it's completely lit up. After the full moon, the moon's visible light starts to decrease, moving back towards the new moon."
strPhDLvl = "The lunar phases reflect a cyclical pattern of visibility and illumination, governed by the moon’s synodic period of roughly 29.53 days. Initially, during the new moon phase, the moon is positioned directly between Earth and the sun, displaying its unilluminated side to us. As it orbits, the sunlit portion we can see increases—this is called waxing. It progresses through crescent to gibbous until the full moon, where the entire face is visible. Then it begins to wane, or decrease in visibility, returning once more to the new moon phase, completing the cycle."

# Function to determine the number of unique words
def uniqueWords(strText):
    liWords = strText.split()
    arNew = []

    for strWord in liWords:
        if (strWord not in arNew):
            arNew.append(strWord)

    return len(arNew)

# Function to determine the number of long words
def longWords(strText):
    if isinstance(strText, str):
        liWords = strText.split()
    else:
        liWords = strText
    # Copy to avoid modifying the list while iterating over it, which can cause issues with indexing.
    copyLiWords = liWords.copy()

    # Iterate through the copied list of words to check the length of each word
    for strWord in copyLiWords:
        # Find the current index of the word in the original list
        currentIndex = liWords.index(strWord)
        # If the length of the word is less than 7 characters, remove it
        # from the original list (liWords) using its index.
        if len(strWord) < 7:
            liWords.pop(currentIndex)

    return len(liWords)

# Function to count types of punctuations
def countPunctuations(strText):
    # Dictionary to keep track of common punctuations
    punctuationMarks = {".":0,"!":0,"?":0,"—":0,"-":0,";":0,":":0}
    for char in strText:
        if char in punctuationMarks:
            punctuationMarks[char] += 1

    punctuationCount = punctuationMarks.values()
    totalPunctuationMarks = 0
    for value in punctuationCount:
        totalPunctuationMarks += value

    return totalPunctuationMarks, punctuationMarks

# Function to gather data and determine an overall "smart" score
# for a text
def scoreText(strText):
    intTotChars = len(strText)
    intNumWords = len(strText.split(" "))
    intNumUnique = uniqueWords(strText)
    intNumLong = longWords(strText)

    flAvgUniqueWords = round(intNumUnique / intNumWords, 2)
    flAvgWordLength = round(intTotChars / intNumWords, 2)

    dicPunctuationMarks = countPunctuations(strText)
    intTotalPuncMarks = dicPunctuationMarks[0]
    allTotalPuncMarks = dicPunctuationMarks[1]
    punctuationComplexity = round((allTotalPuncMarks[";"] * 0.2 + allTotalPuncMarks[":"] * 0.2 +
                                   allTotalPuncMarks["—"]
                                   * 0.15 + allTotalPuncMarks["-"] * 0.15) / intTotalPuncMarks, 2)

    # *IMPORTANT TO DETERMINE "SMART" SCORE*
    flOverallScore = round((0.3 * flAvgUniqueWords) + (0.3 * flAvgWordLength)
                           + (0.2 * intNumLong) + (0.2 * punctuationComplexity), 2)

    return (intTotChars, intTotalPuncMarks, intNumWords, intNumLong,
            intNumUnique, flAvgUniqueWords, flAvgWordLength, flOverallScore)

# Function to print data + overall score
def printScoreDetails(level, score):
    print(f"{level} Level:")
    print("-" * 80)
    print(f"Total characters: {score[0]}")
    print(f"Total punctuation marks: {score[1]}")
    print(f"Total words: {score[2]}")
    print(f"Words longer than 7 characters: {score[3]}")
    print(f"Unique words: {score[4]}")
    print(f"Average word variety: {score[5]}")
    print(f"Average word length: {score[6]}")
    print("-" * 80)
    print(f"Overall 'Smart' Score: {score[7]}")
    print("=" * 80)

# Get scores and data + print them
score4thGrade = scoreText(str4thGrade)
score10thGrade = scoreText(str10thGrade)
scorePhDLvl = scoreText(strPhDLvl)
printScoreDetails("4th Grade", score4thGrade)
printScoreDetails("10th Grade", score10thGrade)
printScoreDetails("Ph.D.", scorePhDLvl)