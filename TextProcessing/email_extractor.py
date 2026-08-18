# Email Extractor - Extracts and processes email addresses from text
strText1 = "In publishing and graphic design, Lorem george.smith@google.com ipsum is a placeholder text commonly used to demonstrate the visual form of a document or a typeface without relying on george.smith@google.com meaningful content. Lorem henry@yahoo.com ipsum may be used as a placeholder before final copy is available. It is also used to temporarily (test@gmail.com) replace text in a process called greeking, which allows designers to consider the form of a webpage or newmail@hotmail.com. publication, without the meaning of the text influencing the design."
strText2 = "The Internet (or internet)[a] is the global@gmail.com system of interconnected computer networks that uses the Internet protocol suite (TCP/IP)[dave@hotmail.com] to communicate between networks and devices. It is a network of networks that consists of private, public, academic, business, and government networks of local to global scope, linked by a broad array of electronic, wireless, and optical networking technologies. The Internet carries a vast range of bill@network.us information resources and services, such as the inter-linked hypertext@linkedin.org documents and applications of the World Wide Web (WWW), electronic mail, telephony, and file sharing."
listEmail = ["bill@network.us", "george.smith@google.com", "test@gmail.com"]
# Do this assignment WITHOUT the global keyword

# Function that takes an email as input and returns a cleaned version.
def cleanEmail(strEmail):
    # Split the email into left and right parts of the @ symbol
    splitEmail = strEmail.split("@")
    # Reverse the left part to easily go through until an invalid
    # character is encountered
    leftSide = splitEmail[0][::-1]
    rightSide = splitEmail[1]
    # Define the set of allowed characters for both sides of the email
    allowedChar = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789._-")
    cleanedEmail = ""

    # Iterate through each character in the reversed left part
    # and stop adding characters once an invalid character is found
    for char in leftSide:
        if char in allowedChar:
            cleanedEmail += char
        else:
            break
    # Reverse the cleaned left part back to its original order and
    # add the @ symbol
    cleanedEmail = cleanedEmail[::-1] + "@"
    # Append the valid characters from the right part of the email
    for char in rightSide:
        if char in allowedChar:
            cleanedEmail += char

    return cleanedEmail

# Function that takes in a string, and returns a list of emails found.
def getEmails(strText):
    liWords = strText.split()
    liEmails = []

    # For each word in the list, check for the presence of an @ symbol
    # Remove any surrounding illegal characters from the word
    # Clean the email and add it to the list of emails
    for strWord in liWords:
        atSymbol = strWord.find("@")
        if atSymbol != -1:
            strWord = strWord.strip("()[].,?;{}")
            liEmails.append(cleanEmail(strWord))

    return liEmails

# Function that removes duplicates in a list, taking a list as input and returning the list without duplicates.
def uniqueEmails(liEmails):
    arNew = []

    # Iterate through each email in the provided list
    # Check if the email is not already in the list of unique emails
    # Add the email to the unique list if it is not already present
    for strEmail in liEmails:
        if strEmail not in arNew:
            arNew.append(strEmail)

    return arNew

# Function that takes a string and a list as input and returns a True or False depending on whether the string value is in the list or not.
def hasEmail(strText, liEmails):
    while True:
        atSymbol = strText.find("@")
        periodSymbol = strText.find(".")
        if atSymbol != -1 and periodSymbol != -1:
            strWord = strText.strip("()[].,?;{}")
            strText = cleanEmail(strWord)
            break
        else:
            strText = input("Please enter a valid email: ")

    for strEmail in liEmails:
        if strEmail == strText:
            return True
    return False
    # allEmailsFromText = getEmails(strText)
    # foundEmails = []

    # Iterate through each sample email to see if
    # it's found in the extracted emails
    # for strEmail in liEmails:
    #     if strEmail in allEmailsFromText:
    #         foundEmails.append(strEmail)

    # Return True if any email is found
    # if len(foundEmails) > 0:
    #     return True, foundEmails
    # else:
    #     return False, foundEmails

# Variables for email handling
liTxt1Emails = getEmails(strText1)
liUniqueTxt1Emails = uniqueEmails(liTxt1Emails)
# checkTxtEmails1 = hasEmail(strText1, listEmail)

liTxt2Emails = getEmails(strText2)
liUniqueTxt2Emails = uniqueEmails(liTxt2Emails)
# checkTxtEmails2 = hasEmail(strText2, listEmail)

print("\n" + "="*130)
# Output for strText1
print("Emails from strText1:")
print("-"*130)
print("All emails: ", liTxt1Emails)
print("Unique emails: ", liUniqueTxt1Emails)
# print("Sample emails found?: ", checkTxtEmails1[0], ",", checkTxtEmails1[1])
print("\n" + "="*130)
# Output for strText2
print("Emails from strText2:")
print("-"*130)
print("All emails: ", liTxt2Emails)
print("Unique emails: ", liUniqueTxt2Emails)
print("\n" + "="*130)
# print("Sample emails found?: ", checkTxtEmails2[0], ",", checkTxtEmails2[1])

strSearchEmail = input("\nInsert an email to search for from a list: ")
checkTxtEmail = hasEmail(strSearchEmail, listEmail)
print("Email found? " + str(checkTxtEmail) + ". \nThe cleaned email list:", listEmail)