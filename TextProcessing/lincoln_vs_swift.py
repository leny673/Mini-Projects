# Lincoln vs. Swift - Text Analysis Comparison
# This program analyzes and compares the texts of Abraham Lincoln's and Taylor Swift's works.
strLinc = """Fellow countrymen: at this second appearing to take the oath of the
presidential office there is less occasion for an extended address than there was
at the first. Then a statement somewhat in detail of a course to be pursued seemed
fitting and proper. Now, at the expiration of four years during which public
declarations have been constantly called forth on every point and phase of the
great contest which still absorbs the attention and engrosses the energies of the
nation little that is new could be presented. The progress of our arms, upon which
all else chiefly depends is as well known to the public as to myself and it is I
trust reasonably satisfactory and encouraging to all. With high hope for the future
no prediction in regard to it is ventured.
On the occasion corresponding to this four years ago all thoughts were anxiously
directed to an impending civil war. All dreaded it ~ all sought to avert it. While
the inaugural address was being delivered from this place devoted altogether to
saving the Union without war insurgent agents were in the city seeking to destroy
it without war ~ seeking to dissolve the Union and divide effects by negotiation.
Both parties deprecated war but one of them would make war rather than let the
nation survive, and the other would accept war rather than let it perish. And the
war came.
One eighth of the whole population were colored slaves not distributed generally
over the union but localized in the southern part of it. These slaves constituted a
peculiar and powerful interest. All knew that this interest was somehow the cause
of the war. To strengthen perpetuate and extend this interest was the object for
which the insurgents would rend the Union even by war while the government claimed
no right to do more than to restrict the territorial enlargement of it. Neither
party expected for the war the magnitude or the duration which it has already
attained. Neither anticipated that the cause of the conflict might cease with or
even before the conflict itself should cease. Each looked for an easier triumph and
a result less fundamental and astounding. Both read the same Bible and pray to the
same God and each invokes His aid against the other. It may seem strange that any
men should dare to ask a just God's assistance in wringing their bread from the
sweat of other men's faces but let us judge not that we be not judged. The prayers
of both could not be answered ~ that of neither has been answered fully. The
Almighty has His own purposes. "Woe unto the world because of offenses for it must
needs be that offenses come but woe to that man by whom the offense cometh." If we
shall suppose that American slavery is one of those offenses which in the
providence of God must needs come but which having continued through His appointed
time He now wills to remove and that He gives to both North and South this terrible
war as the woe due to those by whom the offense came shall we discern therein any
departure from those divine attributes which the believers in a living God always
ascribe to Him. Fondly do we hope ~ fervently do we pray ~ that this mighty scourge
of war may speedily pass away. Yet, if God wills that it continue until all the
wealth piled by the bondsman's two hundred and fifty years of unrequited toil shall
be sunk and until every drop of blood drawn with the lash shall be paid by another
drawn with the sword as was said three thousand years ago so still it must be said
'the judgments of the Lord are true and righteous altogether.'
With malice toward none with charity for all with firmness in the right as God
gives us to see the right let us strive on to finish the work we are in to bind up
the nation's wounds, to care for him who shall have borne the battle and for his
widow and his orphan ~ to do all which may achieve and cherish a just and lasting
peace among ourselves and with all nations."""
strSwift = """I have this thing where I get older but just never wiser
Midnights become my afternoons
When my depression works the graveyard shift
All of the people I've ghosted stand there in the room
I should not be left to my own devices
They come with prices and vices
I end up in crisis (tale as old as time)
I wake up screaming from dreaming
One day I'll watch as you're leaving
'Cause you got tired of my scheming
(For the last time)
It's me, hi, I'm the problem, it's me
At tea time, everybody agrees
I'll stare directly at the sun but never in the mirror
It must be exhausting always rooting for the anti-hero
Sometimes I feel like everybody is a sexy baby
And I'm a monster on the hill
Too big to hang out, slowly lurching toward your favorite city
Pierced through the heart, but never killed
Did you hear my covert narcissism I disguise as altruism
Like some kind of congressman? (Tale as old as time)
I wake up screaming from dreaming
One day I'll watch as you're leaving
And life will lose all its meaning
(For the last time)
It's me, hi, I'm the problem, it's me (I'm the problem, it's me)
At tea time, everybody agrees
I'll stare directly at the sun but never in the mirror
It must be exhausting always rooting for the anti-hero
I have this dream my daughter in-law kills me for the money
She thinks I left them in the will
The family gathers 'round and reads it and then someone screams out
"She's laughing up at us from hell"
It's me, hi, I'm the problem, it's me
It's me, hi, I'm the problem, it's me
It's me, hi, everybody agrees, everybody agrees
It's me, hi (hi), I'm the problem, it's me (I'm the problem, it's me)
At tea (tea) time (time), everybody agrees (everybody agrees)
I'll stare directly at the sun but never in the mirror
It must be exhausting always rooting for the anti-hero"""

def cleanText(strText):
    # Added more to and fixed the cleanText function to remove the
    # special characters in both texts and 2+ back to back whitespaces
    strText = strText.replace("\n", " ")
    strText = strText.replace("~", "")
    strText = strText.replace("(", "")
    strText = strText.replace(")", "")
    strText = strText.replace(":", "")
    strText = strText.replace(".", "")
    strText = strText.replace(",", "")
    strText = strText.replace("\"", "")
    strText = strText.replace("\"", "")
    strText = strText.replace("  ", " ")
    return strText

def uniqueWords(strText):
    liWords = strText.split()
    arNew = []

    for strWord in liWords:
        if (strWord not in arNew):
            arNew.append(strWord)
    return (len(arNew),sorted(arNew, key=len, reverse=True))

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

    # Return the modified list, which now only contains words of 7 or more characters
    return liWords

# This is where we call the function to clean out the text.
cleanedStrLinc = cleanText(strLinc)
cleanedStrSwift = cleanText(strSwift)

# Here we have a few different operations done on the Lincoln text.
intLincTotChars = len(strLinc)
cleanedIntLincTotChars = len(cleanedStrLinc)
liLincWords = cleanedStrLinc.split(" ")
intLincNumWords = len(liLincWords)
flLincAvgWordLength = cleanedIntLincTotChars / intLincNumWords
lincUniqueWords = uniqueWords(cleanedStrLinc)
intLincNumUnique = lincUniqueWords[0]
liLincUniqueWords = lincUniqueWords[1]
liLincLongWords = longWords(cleanedStrLinc)
liLincUniqueLongWords = longWords(liLincUniqueWords)
intLincNumLongWords = len(liLincLongWords)
intLincNumUniqueLongWords = len(liLincUniqueLongWords)

# Equivalent for the Swift Text
intSwiftTotChars = len(strSwift)
cleanedIntSwiftTotChars = len(cleanedStrSwift)
liSwiftWords = cleanedStrSwift.split(" ")
intSwiftNumWords = len(liSwiftWords)
flSwiftAvgWordLength = cleanedIntSwiftTotChars / intSwiftNumWords
swiftUniqueWords = uniqueWords(cleanedStrSwift)
intSwiftNumUnique = swiftUniqueWords[0]
liSwiftUniqueWords = swiftUniqueWords[1]
liSwiftLongWords = longWords(cleanedStrSwift)
liSwiftUniqueLongWords = longWords(liSwiftUniqueWords)
intSwiftNumLongWords = len(liSwiftLongWords)
intSwiftNumUniqueLongWords = len(liSwiftUniqueLongWords)

# Here is some output using the Lincoln Text.
print("="*80)
print("Analysis of Abraham Lincoln’s Second Inaugural Address:")
print("-"*80)
print(f"Total characters: {intLincTotChars}")
print(f"Characters (excluding special characters and extra spaces): {cleanedIntLincTotChars}")
print(f"Total words: {intLincNumWords}")
print(f"Words longer than 7 characters: {intLincNumLongWords}")
print(f"Unique words: {intLincNumUnique}")
print(f"Unique words longer than 7 characters: {intLincNumUniqueLongWords}")
print(f"Average word length: {flLincAvgWordLength:.2f}")
print("="*80)
# Here is some output using the Swift Text.
print("Analysis of Taylor Swift’s song, 'Anti-Hero':")
print("-"*80)
print(f"Total characters: {intSwiftTotChars}")
print(f"Characters (excluding special characters and extra spaces): {cleanedIntSwiftTotChars}")
print(f"Total words: {intSwiftNumWords}")
print(f"Words longer than 7 characters: {intSwiftNumLongWords}")
print(f"Unique words: {intSwiftNumUnique}")
print(f"Unique words longer than 7 characters: {intSwiftNumUniqueLongWords}")
print(f"Average word length: {flSwiftAvgWordLength:.2f}")