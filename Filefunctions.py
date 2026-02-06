def load_easy_questions(): #create function for getting the easy questions
    easy_questions = [] #an empty list is created
    file_reader = open("3Easy_Questions.txt", "r") #Open and read the 3Easy_Questions

    lines = file_reader.readlines() #read all lines in QuestionsEasy
    
    for line in lines[0:]: #iterate over the lines after the first line
        question, A, B, C, D, answer = line.strip().split(",") #remove spaces and split the line by commas
        easy_questions.append({"question": question, "choices": {"A": A, "B": B, "C": C,"D": D}, "answer": answer}) #make a dictionary inside a list
        
    return easy_questions

def load_extra_easy_questions(): #create function for getting the easy questions extra
    extra_easy_questions = [] #an empty list is created
    file_reader = open("3.5Extra_easy_question.txt", "r") #Open and read the 3Easy_Questions

    lines = file_reader.readlines() #read all lines in extra_easy_questions
    
    for line in lines[0:]: #iterate over the lines after the first line
        question, A, B, C, D, answer = line.strip().split(",") #remove spaces and split the line by commas
        extra_easy_questions.append({"question": question, "choices": {"A": A, "B": B, "C": C,"D": D}, "answer": answer}) #make a dictionary inside a list
        
    return extra_easy_questions

def load_average_questions(): #create function for getting the average questions
    average_questions = [] #an empty list is created
    file_reader = open("4Average_Questions.txt", "r") #Open and read the 4Average_Questions.txt

    lines = file_reader.readlines() #read all lines in average_questions
    
    for line in lines[0:]: #iterate over the lines after the first line
        question, A, B, C, D, answer = line.strip().split(",") #remove spaces and split the line by commas
        average_questions.append({"question": question, "choices": {"A": A, "B": B, "C": C,"D": D}, "answer": answer}) #make a dictionary inside a list
        
    return average_questions

def load_extra_average_questions(): #create function for getting the easy questions
    extra_average_questions = [] #an empty list is created
    file_reader = open("4.5Extra_average_questions.txt", "r") #Open and read the 3.5Extra_average_questions.txt

    lines = file_reader.readlines() #read all lines in extra_average_questions
    
    for line in lines[0:]: #Iterate over the lines after the first line
        question, A, B, C, D, answer = line.strip().split(",") #Remove spaces and split the line by commas
        extra_average_questions.append({"question": question, "choices": {"A": A, "B": B, "C": C,"D": D}, "answer": answer}) #make a dictionary inside a list
        
    return extra_average_questions

def load_difficult_questions(): #create function for getting the easy questions
    difficult_questions = [] #an empty list is created
    file_reader = open("5Difficult_Questions.txt", "r") #Open and read the 5Difficult_Questions.txt

    lines = file_reader.readlines() #read all lines in difficult_questions

    for line in lines[0:]: #iterate over the lines after the first line
        question, A, B, C, D, answer = line.strip().split(",") #remove spaces and split the line by commas
        difficult_questions.append({"question": question, "choices": {"A": A, "B": B, "C": C,"D": D}, "answer": answer}) #make a dictionary inside a list
        
    return difficult_questions

def load_extra_difficult_questions(): #create function for getting the easy questions
    extra_difficult_questions = [] #an empty list is created
    file_reader = open("5.5Extra_difficult_questions.txt", "r") #Open and read the 5.5Extra_difficult_questions.txt

    lines = file_reader.readlines() #read all lines in extra_difficult_questions 
        
    for line in lines[0:]: #iterate over the lines after the first line
        question, A, B, C, D, answer = line.strip().split(",") #remove spaces and split the line by commas
        extra_difficult_questions.append({"question": question, "choices": {"A": A, "B": B, "C": C,"D": D}, "answer": answer}) #make a dictionary inside a list
        
    return extra_difficult_questions

def load_bonus_questions(): #create function for getting the easy questions
    bonus_questions = [] #an empty list is created
    file_reader = open("6Bonus_Question.txt", "r") #6Bonus_Question.txt

    lines = file_reader.readlines() #read all lines in bonus_questions
    
    for line in lines[0:]: #iterate over the lines after the first line
        question, A, B, C, D, answer = line.strip().split(",") #remove spaces and split the line by commas
        bonus_questions.append({"question": question, "choices": {"A": A, "B": B, "C": C,"D": D}, "answer": answer}) #make a dictionary inside a list
        
    return bonus_questions

def end_quote():
    import random 
    with open("7Quotes.txt", "r") as Quote:
        Quotations = Quote.readlines()  # Read all lines into a list
        random.shuffle(Quotations)  # Shuffle the list of quotations
        print(Quotations[0].strip())  # Print the first quote after shuffling

def save_leaderboard(leaderboard, name, score): 
    data = {"name": name, "score": score} #assign user details
    leaderboard.append(data) #add details to leaderboards list 
    
    with open("Leaderboard.txt", "w") as file: #open leaderboard file
        for data in leaderboard: #iterate over the leaderboards list
            file.write((f"{data['name']},{data['score']}\n")) #write the name and score of the user in the Leaderboard.txt
    
    print("Saving successful!")    
    print(f"Leaderboard saved to file.")

    print(f"Name: {name}") #prints name
    print(f"Prize: Php {score}") #prints score

def load_leaderboard():
    
    leaderboard = []  # create leaderboard list 
    with open("Leaderboard.txt", "r") as file:  # read leaderboard.txt file
        for line in file:
            line = line.strip()  # remove leading and trailing spaces

            # skip empty lines
            if not line:
                continue

            name, score = line.split(",")  # split the line by commas
            leaderboard.append({"name": name.strip(), "score": int(score.strip())})  # add cleaned data to leaderboard
    
    return leaderboard
    

def view_leaderboards(leaderboards):
    print("\n---------- Leaderboard ----------") 
    if len(leaderboards) == 0:  # check if the leaderboard is empty
        print("No entries yet!.")
    else:  
        # sort the leaderboard by score in descending order
        sorted_leaderboard = sorted(leaderboards, key=lambda player: player['score'], reverse=True)
        
        # slice the sorted leaderboard to only include the top 5 players
        top_5 = sorted_leaderboard[:5]
        
        # show each player's rank, name, and score
        ranking = 1  # start ranking from 1
        for player in top_5:  # iterate over the top 5 players
            print(f"{ranking}. {player['name']} --> Php {player['score']}")  # print rank, name, and score
            ranking += 1  # increment rank for the next player
    print("---------------------------------\n")
