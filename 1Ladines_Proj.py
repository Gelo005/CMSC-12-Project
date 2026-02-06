import random
import Filefunctions
leaderboard = Filefunctions.load_leaderboard()
score = 0

# function that shows the rules and guidelines of the game
def rules_and_guidelines():
    print(f''' 
----- Rules and Guidelines -----
=================================================================================================================
    1. There are 15 multiple-choice questions that will be asked.
    2. You can only play the game ONCE!
    3. Cheating is strictly prohibited. Searching the internet and looking for other sources of information is not allowed.
    4. The questions are split into 3 categories: Easy, Average, and Difficult.
    5. For the Easy Round, each correct answer is worth P1000.
    6. For the Average Round, each correct answer is worth P2000.
    7. For the Difficult Round, each correct answer is worth P3000.
    8. There are three power-ups that can be used: "50:50", "PASS", and "DOUBLEDIP".
    9. Choose the letter of the best answer. Your answer can be in UPPERCASE or lowercase.
    10. After finishing each category, you will be asked a question. Depending on your answer, you can potentially increase your score.
    11. Then, you can proceed to "Save to Leaderboards" to save your data.
    12. Lastly, you can exit the program. 
=================================================================================================================
          ''')

# function that shows all the possible lifelines that can be used in the game
def lifelines():
    print(f'''
----- Lifelines -----
=================================================================================================================
    Throughout the game, you have access to three lifelines that you can use once per category. 
    These lifelines are designed to help you answer difficult questions or skip them altogether:

        1. 50:50:
            - This lifeline removes two incorrect answer choices, leaving you with just one correct option and one incorrect one.

        2. DOUBLEDIP:
            - With DOUBLEDIP, you are allowed to answer the question twice. If your first answer is wrong, you can try another answer.
        
        3. PASS:
            - PASS allows you to skip a question. If you decide to pass, you cannot return to this question later.
            - When you use PASS, the game will automatically give you 3/8 of the original score for that round. Here's how it works:
                > Easy Round: Php 375
                > Average Round: Php 750
                > Difficult Round: Php 1125
=================================================================================================================''')


# function that includes all the questions from the easy round of the game
def easy_questions():

    global score #set as a global variable

    # lifelines are initially set as true
    fifty_fifty = True 
    pass_used = True
    double_dip = True

    # the easy set of questions are loaded from the "3Easy_Questions.txt" file
    Easy_questions = Filefunctions.load_easy_questions()

    # the easy questions are shuffled for the arrangement to be randomized
    random.shuffle(Easy_questions)

    print("=================================================================================================================")
    print("___EASY ROUND___")
    
    # all the easy questions are iterated
    for i in Easy_questions:
        print("=================================================================================================================")
        print(i["question"]) #print the question
        print("A: ", i["choices"]["A"]) # Print the optiobns
        print("B: ", i["choices"]["B"])
        print("C: ", i["choices"]["C"])  
        print("D: ", i["choices"]["D"])
        print("=================================================================================================================")
        ans = str(input("Enter your answer: ")).strip().upper() # input for the player's answer to the question
    
    # _____ 50:50 liefeline _____

    # code for the 50:50 lifeline to work
        if ans == "50:50" and fifty_fifty: # condition for the lifeline to be used

            if i["answer"] == "A": # if the answer is A                 
                choices = ["B","C","D"] # a list is created that contains all the letters except A
                random.shuffle(choices) # the list is shuffled
                new_choices = ["A"] # a new list is created containing A
                new_choices.append(choices[0]) # the element in the list called "choices" is appended to the new list
                random.shuffle(new_choices) # the list is randomized    
                print("Two choices removed!")
                print(f'The current choices are: {new_choices[0]} and {new_choices[1]}') # the remaining choices are shown to the player

            elif i["answer"] == "B": # if the answer is B 
                choices = ["A","C","D"] # a list is created that contains all the letters except B
                random.shuffle(choices) # the list is shuffled
                new_choices = ["B"] # a new list is created containing B
                new_choices.append(choices[0]) # the element in the list called "choices" is appended to the new list
                random.shuffle(new_choices) # the list is randomized       
                print("Two choices removed!")
                print(f'The current choices are: {new_choices[0]} and {new_choices[1]}') # the remaining choices are shown to the player
     
            elif i["answer"] == "C": # if the answer is C
                choices = ["A","B","D"] # a list is created that contains all the letters except C
                random.shuffle(choices) # the list is shuffled
                new_choices = ["C"] # a new list is created containing C
                new_choices.append(choices[0]) # the element in the list called "choices" is appended to the new list
                random.shuffle(new_choices) # the list is randomized       
                print("Two choices removed!")
                print("Two choices removed!")
                print(f'The current choices are: {new_choices[0]} and {new_choices[1]}') # the remaining choices are shown to the player
            
            elif i["answer"] == "D": # if the answer is D
                choices = ["A","B","C"] # a list is created that contains all the letters except D
                random.shuffle(choices) # the list is shuffled
                new_choices = ["D"] # a new list is created containing D
                new_choices.append(choices[0]) # the element in the list called "choices" is appended to the new list
                random.shuffle(new_choices) # the list is randomized      
                print("Two choices removed!")
                print(f'The current choices are: {new_choices[0]} and {new_choices[1]}')
                       
            ans = str(input("\nEnter your answer: ")).strip().upper() #another answer is asked
            fifty_fifty = False #sets the 50:50 lifeline as false for it to be only used once
            
        elif ans == "50:50" and fifty_fifty == False: #if the 50:50 lifelines is used once, this is displayed
                print("You have used your 50:50 lifeline already!")
                ans = str(input("Enter your answer: ")).strip().upper()
        
    # _____ Double Dip Lifeline _____


        if ans == "DOUBLEDIP" and double_dip: # if the ans is DOUBLEDIP and the double_dip lifeline = True
            print("=================================================================================================================")
            print("DOUBLEDIP lifeline has been used!")
            print("You can answer the question twice!")
            print("=================================================================================================================")

            # First attempt
            ans_extra_dip = str(input("Enter your answer: ")).strip().upper() # the player inputs an answer
            
            if ans_extra_dip == i["answer"]: # if the answer is correct, this is executed
                score += 1000 #score is added
                print("Correct answer! You did not need your extra answer!")
                print(f'Your current prize is: Php {score}') #score is printed
                print("=================================================================================================================")
                

                double_dip = False  # the lifeline is set as false after it is used once
                continue # the loop is continued

            else: # if first attempt is wrong, the player is allowed a second chance
                print("\nWrong answer. You have 1 chance left!")
                ans_extra_dip_second = str(input("Enter your answer: ")).strip().upper() # another answer is inputted
                print()
        
                if ans_extra_dip_second == i["answer"]: # if the second answer is correct, this is executed
                    score += 1000 # score is added
                    print("Correct answer!")
                    print(f'Your current prize is: Php {score}') # score is printed
                else:
                    print(f"Sorry, wrong answer! The correct answer is: {i["answer"]}") # prints the correct answer

                double_dip = False  # lifeline is set as False after being used once
                continue #loop is continued

        elif ans == "DOUBLEDIP" and not double_dip: # if the ans is "DOUBLEDIP" and the lifeline is used once already
            print("You have already used your DOUBLEDIP lifeline!")
            ans = str(input("Enter your answer: ")).strip().upper() # answer is asked 

    # _____ PASS lifeline_____

        
        if ans == "PASS" and pass_used: # if the ans is DOUBLEDIP and lifeline = True
            score += 375 # score is added
            print("The PASS lifeline have been used!")
            print("Php 375 will be added to your prize")
            print(f'Your current prize is: Php {score}') #score is printed
            pass_used = False # lifeline is set as false
            continue #loop is continued

        elif ans == "PASS" and not pass_used: # if the ans is DOUBLEDIP and lifeline =  False
            print("You have used your PASS lifeline already!")
            ans = str(input("Enter your answer: ")).strip().upper() # answer is asked
            

    #_____ Checks the answers _____

        if ans == i["answer"].strip().upper(): # if the answer is correct, this is executed 
            print("Correct answer!")
            score += 1000 #score is added

        elif ans != i["answer"].strip().upper(): # if the answer is incorrect, this is executed 
            print(f'Sorry, wrong answer!, the correct answer is: {i["answer"]}')

        else:
            print("Invalid input! choose a letter from A - D or choose from the lifeline codes!")
        
        print(f'Your current prize is: Php {score}') #score is printed
    
    #_____ Double or nothing_____

    print("=================================================================================================================")
    print (f'Congratulations! You have answered all the easy questions!')
    print("However, you have an option to double your prize money!\n")
    print("If you answer the next question correctly, you will double your current prize.")
    print("However, if you answer incorrectly, your score will become 0! ")
    
    from Filefunctions import load_extra_easy_questions #the extra_easy_questions are loaded

    extra_easy_questions = load_extra_easy_questions()
    random.shuffle(extra_easy_questions) #the questions are shuffled
    first_question = extra_easy_questions[0] #gets only the first randomined question
    
    while True:

        challenge = str(input("Do you accept the challenge? [y/n]: ")) #input is asked 
        
        if challenge == "y".strip().lower(): #if the answer is 'y', this is executed
    
            #the first question and choices are printed
            print("=================================================================================================================")
            print("Question:", first_question["question"])  # Print the question
            print("A:", first_question["choices"]["A"])  # Print option A
            print("B:", first_question["choices"]["B"])  # Print option B
            print("C:", first_question["choices"]["C"])  # Print option C
            print("D:", first_question["choices"]["D"])  # Print option D
            print("=================================================================================================================")

            ans_extra = str(input("Enter your Answer: ")).strip().upper() #answer is asked

            if ans_extra == first_question["answer"].strip().upper(): #if the answer is correct, this is executed
                print("Correct answer!")
                score = score*2 #doubles the score
                print("=================================================================================================================")
                print("Congratulations! You DOUBLED your prize money!")
                print(f'Your current prize is: Php {score}') #prints the score 
                print("=================================================================================================================")
                break #breaks the loop

            elif ans != first_question["answer"].strip().upper(): #if the answer is incorrect, this is executed
                score = 0 #score is set to 0
                print("=================================================================================================================")
                print(f'Wrong answer!, the correct answer is: {first_question["answer"]}') #prints the correct answer
                print("Sorry, you lost all your prize money")
                print(f'Your current prize is: Php {score}') #prints the score
                print("=================================================================================================================")
                break #breaks the loop

            else:
                print("Invalid input! Choose A letter from A - D or choose from the lifeline codes!") #error code

        
        elif challenge == "n".strip().lower(): #is answer is 'n', this is executed
            print("You Can proceed to the next round")
            print(f'Your current prize is: Php {score}') #prints the score
            break #breaks the loop
        
        else: 
            print("Invalid input! Please select [y/n]")

    return score #score is returned

# Note: the comments are the same with the "easy_questions()" function
def average_questions():
    global score 

    fifty_fifty = True 
    pass_used = True
    double_dip = True

    Average_questions = Filefunctions.load_average_questions()

    random.shuffle(Average_questions)
    print("=================================================================================================================")
    print("___AVERAGE ROUND___")
    for i in Average_questions:
        print("=================================================================================================================")
        print(i["question"]) 
        print("A: ", i["choices"]["A"]) 
        print("B: ", i["choices"]["B"])
        print("C: ", i["choices"]["C"])  
        print("D: ", i["choices"]["D"])
        print("=================================================================================================================")
        ans = str(input("Enter your answer: ")).strip().upper()
    
    # _____ 50:50 lifeline_____
        if ans == "50:50" and fifty_fifty:
        
            if i["answer"] == "A":
                choices = ["B","C","D"]
                random.shuffle(choices)
                new_choices = ["A"]
                new_choices.append(choices[0])
                random.shuffle(new_choices)
                print("Two choices removed!")
                print(f'The current choices are: {new_choices[0]} and {new_choices[1]}')

            elif i["answer"] == "B": 
                choices = ["A","C","D"]
                random.shuffle(choices)
                new_choices = ["B"]
                new_choices.append(choices[0])
                random.shuffle(new_choices)
                print("Two choices removed!")
                print(f'The current choices are: {new_choices[0]} and {new_choices[1]}')
            elif i["answer"] == "C":
                choices = ["A","B","D"]
                random.shuffle(choices)
                new_choices = ["C"]
                new_choices.append(choices[0])
                random.shuffle(new_choices)
                print("Two choices removed!")
                print(f'The current choices are: {new_choices[0]} and {new_choices[1]}')
            elif i["answer"] == "D": 
                choices = ["A","B","C"]
                random.shuffle(choices)
                new_choices = ["D"]
                new_choices.append(choices[0])
                random.shuffle(new_choices)
                print("Two choices removed!")
                print(f'The current choices are: {new_choices[0]} and {new_choices[1]}')
                       
            ans = str(input("\nEnter your answer: ")).strip().upper()
            fifty_fifty = False
            
        elif ans == "50:50" and fifty_fifty == False:
                print("You have used your 50:50 lifeline already!")
                ans = str(input("Enter your answer: ")).strip().upper()
        
        #_____ Double Dip _____

        if ans == "DOUBLEDIP" and double_dip:
            print("=================================================================================================================")
            print("DOUBLEDIP lifeline has been used!")
            print("You can answer the question twice!")
            print("=================================================================================================================")

            ans_extra_dip = str(input("Enter your answer: ")).strip().upper()
            
            if ans_extra_dip == i["answer"]:
                score += 2000
                print("Correct answer! You did not need your extra answer!")
                print(f'Your current prize is: Php {score}') 
                print("=================================================================================================================")
                
                double_dip = False  
                continue

            else:
                print("\nWrong answer. You have 1 chance left!")
                ans_extra_dip_second = str(input("Enter your answer: ")).strip().upper()
                print()
                
                if ans_extra_dip_second == i["answer"]:
                    score += 2000
                    print("Correct answer!")
                    print(f'Your current prize is: Php {score}') 
                else:
                    print(f"Sorry, wrong answer! The correct answer is: {i["answer"]}")

                double_dip = False 
                continue

        elif ans == "DOUBLEDIP" and not double_dip:
            print("You have already used your DOUBLEDIP lifeline!")
            ans = str(input("Enter your answer: ")).strip().upper()

        # _____ PASS lifeline _____

        if ans == "PASS" and pass_used: 
            score += 750
            print("The PASS lifeline have been used!")
            print("Php 750 will be added to your prize")
            print(f'Your current prize is: Php {score}') 
            pass_used = False
            continue

        elif ans == "PASS" and not pass_used:
            print("You have used your PASS lifeline already!")
            ans = str(input("Enter your answer: ")).strip().upper()
            

        # _____ Checks the answer _____
      
        if ans == i["answer"].strip().upper(): 
            print("Correct answer!")
            score += 2000

        elif ans != i["answer"].strip().upper():
            print(f'Sorry, wrong answer!, the correct answer is: {i["answer"]}')

        else:
            print("Invalid input! choose a letter from A - D or choose from the lifeline codes!")
        
        print(f'Your current prize is: Php {score}') 
    
    # _____ Double or nothing _____
    print("=================================================================================================================")
    print (f'Congratulations! You have answered all the average questions!')
    print("However, you have an option to double your prize money!\n")
    print("If you answer the next question correctly, you will double your current prize.")
    print("However, if you answer incorrectly, your score will become 0! ")
    
    from Filefunctions import load_extra_average_questions

    extra_average_questions = load_extra_average_questions()
    random.shuffle(extra_average_questions)
    first_question = extra_average_questions[0]
    
    while True:

        challenge = str(input("Do you accept the challenge? [y/n]: "))
        
        if challenge == "y".strip().lower():

            print("=================================================================================================================")
            print("Question:", first_question["question"])  
            print("A:", first_question["choices"]["A"])  
            print("B:", first_question["choices"]["B"])  
            print("C:", first_question["choices"]["C"])  
            print("D:", first_question["choices"]["D"])  
            print("=================================================================================================================")

            ans_extra = str(input("Enter your Answer: ")).strip().upper()

            if ans_extra == first_question["answer"].strip().upper():
                print("Correct answer!")
                score = score*2
                print("=================================================================================================================")
                print("Congratulations! You DOUBLED your prize money!")
                print(f'Your current prize is: Php {score}') 
                print("=================================================================================================================")
                break

            elif ans != first_question["answer"].strip().upper():
                score = 0
                print("=================================================================================================================")
                print(f'Wrong answer!, the correct answer is: {first_question["answer"]}')
                print("Sorry, you lost all your prize money")
                print(f'Your current prize is: Php {score}')
                print("=================================================================================================================")
                break

            else:
                print("Invalid input! Choose A letter from A - D or choose from the lifeline codes!")

        elif challenge == "n".strip().lower():
            print("You Can proceed to the next round")
            print(f'Your current prize is: Php {score}')
            break
        
        else: 
            print("Invalid input! Please select [y/n]")

    return score

# Note: the comments are the same with the "easy_questions()" function
def difficult_questions():
    global score 

    fifty_fifty = True 
    pass_used = True
    double_dip = True

    Difficult_questions = Filefunctions.load_difficult_questions()

    random.shuffle(Difficult_questions)
    print("=================================================================================================================")
    print("___DIFFICULT ROUND___")
    for i in Difficult_questions:
        print("=================================================================================================================")
        print(i["question"]) 
        print("A: ", i["choices"]["A"]) 
        print("B: ", i["choices"]["B"])
        print("C: ", i["choices"]["C"])  
        print("D: ", i["choices"]["D"])
        print("=================================================================================================================")
        ans = str(input("Enter your answer: ")).strip().upper()
    
    # _____ 50:50 lifeline _____
        if ans == "50:50" and fifty_fifty:
        
            if i["answer"] == "A":
                choices = ["B","C","D"]
                random.shuffle(choices)
                new_choices = ["A"]
                new_choices.append(choices[0])
                random.shuffle(new_choices)
                print("Two choices removed!")
                print(f'The current choices are: {new_choices[0]} and {new_choices[1]}')

            elif i["answer"] == "B": 
                choices = ["A","C","D"]
                random.shuffle(choices)
                new_choices = ["B"]
                new_choices.append(choices[0])
                random.shuffle(new_choices)
                print("Two choices removed!")
                print(f'The current choices are: {new_choices[0]} and {new_choices[1]}')
            elif i["answer"] == "C":
                choices = ["A","B","D"]
                random.shuffle(choices)
                new_choices = ["C"]
                new_choices.append(choices[0])
                random.shuffle(new_choices)
                print("Two choices removed!")
                print(f'The current choices are: {new_choices[0]} and {new_choices[1]}')
            elif i["answer"] == "D": 
                choices = ["A","B","C"]
                random.shuffle(choices)
                new_choices = ["D"]
                new_choices.append(choices[0])
                random.shuffle(new_choices)
                print("Two choices removed!")
                print(f'The current choices are: {new_choices[0]} and {new_choices[1]}')
                       
            ans = str(input("\nEnter your answer: ")).strip().upper()
            fifty_fifty = False
            
        elif ans == "50:50" and fifty_fifty == False:
                print("You have used your 50:50 lifeline already!")
                ans = str(input("Enter your answer: ")).strip().upper()
        
        # _____ Double Dip _____

        if ans == "DOUBLEDIP" and double_dip:
            print("=================================================================================================================")
            print("DOUBLEDIP lifeline has been used!")
            print("You can answer the question twice!")
            print("=================================================================================================================")

            ans_extra_dip = str(input("Enter your answer: ")).strip().upper()
            
            if ans_extra_dip == i["answer"]:
                score += 3000
                print("Correct answer! You did not need your extra answer!")
                print(f'Your current prize is: Php {score}') 
                print("=================================================================================================================")
                
                double_dip = False  
                continue

            else:
                print("\nWrong answer. You have 1 chance left!")
                ans_extra_dip_second = str(input("Enter your answer: ")).strip().upper()
                print()
                
                if ans_extra_dip_second == i["answer"]:
                    score += 3000
                    print("Correct answer!")
                    print(f'Your current prize is: Php {score}') 
                else:
                    print(f"Sorry, wrong answer! The correct answer is: {i["answer"]}")

                double_dip = False  
                continue

        elif ans == "DOUBLEDIP" and not double_dip:
            print("You have already used your DOUBLEDIP lifeline!")
            ans = str(input("Enter your answer: ")).strip().upper()

        # _____ PASS lifeline _____

        if ans == "PASS" and pass_used: 
            score += 1125
            print("The PASS lifeline have been used!")
            print("Php 1125 will be added to your prize")
            print(f'Your current prize is: Php {score}') 
            pass_used = False
            continue

        elif ans == "PASS" and not pass_used:
            print("You have used your PASS lifeline already!")
            ans = str(input("Enter your answer: ")).strip().upper()
            

        # _____ Checks the answer _____

        if ans == i["answer"].strip().upper(): 
            print("Correct answer!")
            score += 2000

        elif ans != i["answer"].strip().upper():
            print(f'Sorry, wrong answer!, the correct answer is: {i["answer"]}')

        else:
            print("Invalid input! choose a letter from A - D or choose from the lifeline codes!")
        
        print(f'Your current prize is: Php {score}') 
    
    # _____ Double or nothing _____
    print("=================================================================================================================")
    print (f'Congratulations! You have answered all the difficult questions!')
    print("However, you have an option to double your prize money!\n")
    print("If you answer the next question correctly, you will double your current prize.")
    print("However, if you answer incorrectly, your score will become 0! ")
    
    from Filefunctions import load_extra_difficult_questions

    extra_average_questions = load_extra_difficult_questions()
    random.shuffle(extra_average_questions)
    first_question = extra_average_questions[0]
    
    while True:

        challenge = str(input("Do you accept the challenge? [y/n]: "))
        
        if challenge == "y".strip().lower():

            print("=================================================================================================================")
            print("Question:", first_question["question"])  
            print("A:", first_question["choices"]["A"])  
            print("B:", first_question["choices"]["B"])  
            print("C:", first_question["choices"]["C"])  
            print("D:", first_question["choices"]["D"])  
            print("=================================================================================================================")

            ans_extra = str(input("Enter your Answer: ")).strip().upper()

            if ans_extra == first_question["answer"].strip().upper():
                print("Correct answer!")
                score = score*2
                print("=================================================================================================================")
                print("Congratulations! You DOUBLED your prize money!")
                print(f'Your current prize is: Php {score}') 
                print("=================================================================================================================")
                break

            elif ans != first_question["answer"].strip().upper():
                score = 0
                print("=================================================================================================================")
                print(f'Wrong answer!, the correct answer is: {first_question["answer"]}')
                print("Sorry, you lost all your prize money")
                print(f'Your current prize is: Php {score}')
                print("=================================================================================================================")
                break

            else:
                print("Invalid input! Choose A letter from A - D or choose from the lifeline codes!")

        elif challenge == "n".strip().lower():
            print("You Can proceed to the next round")
            print(f'Your current prize is: Php {score}')
            break
        
        else: 
            print("Invalid input! Please select [y/n]")

    return score

def extra_bonus_questions(score):
    print("=================================================================================================================")
    print("Congratulations! You have finished answering all the questions!")
    print(f"Your current prize is: Php {score}\n ") #score is printed
    print("But wait, there's more!")
    print("You can answer additinal questions to improve your score depending on your answer to the question below")
    print("=================================================================================================================")

    yes_or_no = str(input("How Many Harry Potter movies have you watched? [Enter an int from (0 - 8)]: "))
    print("=================================================================================================================")
    print("If your answer is between 0 - 2 inclusively, you can answer 1 more question worth Php 2000. ")
    print("If your answer is between 3 - 5 inclusively, you can answer 2 more questions worth Php 2000 each. ")
    print("If your answer is between 6 - 8 inclusively, you can answer 3 more questions worth Php 2000 each. ")

    from Filefunctions import load_bonus_questions # load_bonus_questions is imported

    bonus_questions = load_bonus_questions() 
    
    random.shuffle(bonus_questions) # bonus_questions is shuffled
    
    first_bonus_question = bonus_questions[0] #gets the first question
    
    while True:
        if "0" <= yes_or_no <= "2": # if answer is between 0-2

            # question and choices is printed
            print("=================================================================================================================")
            print("Question:", first_bonus_question["question"])  
            print("A:", first_bonus_question["choices"]["A"]) 
            print("B:", first_bonus_question["choices"]["B"])  
            print("C:", first_bonus_question["choices"]["C"])  
            print("D:", first_bonus_question["choices"]["D"]) 
            print("=================================================================================================================")

            ans_bonus = str(input("Enter your answer: ")).strip().upper() # answer is asked
            
            if ans_bonus == first_bonus_question["answer"]:  # if ans is correct
                print("Correct answer!")
                score += 3000 # score is added
            elif ans_bonus != first_bonus_question["answer"]: # if ans is incorrect
                print(f'Sorry, wrong answer!, the correct answer is: {first_bonus_question["answer"]}') #prints the correct answer
            else:
                print("Invalid input! Choose a letter from A - D! ")        
            break

        elif "3" <= yes_or_no <= "5":# if answer is between 3-5
            
            
            for i in range (2): #iterates 2 times
                current_bonus_question = bonus_questions[i] 
                #prints the questions and choices
                print("=====================================================================================")
                print("Question:", current_bonus_question["question"])  # Print the question
                print("A:", current_bonus_question["choices"]["A"])  # Print option A
                print("B:", current_bonus_question["choices"]["B"])  # Print option B
                print("C:", current_bonus_question["choices"]["C"])  # Print option C
                print("D:", current_bonus_question["choices"]["D"])  # Print option D
                print("=====================================================================================")
            
                bonus_ans = str(input("Enter your answer: ")).strip().upper() #ans is asked
                
                if bonus_ans == current_bonus_question["answer"]: #if ans is correct
                    score += 2000 #score is added
                    print("Correct answer!")
                    print(f"Your current prize is {score}") #prints score
                
                elif bonus_ans != current_bonus_question["answer"]: #if ans is incorrect
                    print(f'Sorry, wrong answer!, the correct answer is: {current_bonus_question["answer"]}') #prints the correct answer
                    print(f"Your current prize is {score}") #prints score
                else: 
                    print("Invalid input! Choose a letter from A - D!")
            break
        

        elif "6" <= yes_or_no <= "8": # if answer is between 5-8
            
            for i in bonus_questions: #iterates 3 times

                # prints the questions and choices
                print("=====================================================================================")
                print(i["question"])  
                print("A:", i["choices"]["A"])  
                print("B:", i["choices"]["B"])  
                print("C:", i["choices"]["C"])  
                print("D:", i["choices"]["D"])  
                print("=====================================================================================")
                
                bonus_ans = str(input("Enter your answer: ")).strip().upper() #ans is asked
                if bonus_ans == i["answer"]: #if ans is correct
                    score += 2000 # score is added
                    print("Correct answer!")
                    print(f"Your current prize is {score}") # score is printed
                    
                elif bonus_ans != i["answer"]: #if ans is incorrect
                    print(f'Sorry, wrong answer!, the correct answer is: {i["answer"]}') # prints correct ans
                    print(f"Your current prize is {score}") # prints score 
                else: 
                    print("Invalid input! Choose a letter from A - D!") 
            break       

        else: #if input is invalid, this is executed
            print("Invalid input! Enter an int from [0-8]!")
            yes_or_no = str(input("How many Harry Potter movies have you watched? [Enter an int from (0 - 8)]: "))
            
            break
    
    print("=====================================================================================")  
    print(f"Your final prize is: Php {score} ")
    print("That ends the game!\n")
    print("Please press [4] to save your score to the leaderboard")

    return score

def save_to_leaderboards():

    name = str(input("What is your name? ")).strip() #answer is asked

    Filefunctions.save_leaderboard(leaderboard, name, score) #the save_leaderboard function is laoded

def view_leaderboards():
    leaderboard = Filefunctions.load_leaderboard() #create the leaderboard list by accessing load_leaderboard_from_file function 
    Filefunctions.view_leaderboards(leaderboard) #perform the view_leaderboards function in the filefunctions

def score_prize():
    print(score) #score is printed

def exit():
    import Filefunctions

    print("Thank you for playing the Harry Potter Quiz Game!")
    print("Always remember!")

    print("=================================================================================================================")
    Filefunctions.end_quote() #gets 1 single quote from the end_quote() function
    print("=================================================================================================================")

    print()
    
def main(): #main funtion
    game  = True
    while True:
        print("==========================================")
        print("HELLO WIZARD!")
        print("Welcome to Who Wants to be a Wizard game!!")
        print("==========================================")
        print("\t[1] Rules and guidelines ")
        print("\t[2] Lifelines" )
        print("\t[3] Play game")
        print("\t[4] Save to leaderboards")
        print("\t[5] View leaderboards")
        print("\t[6] View score/prize")
        print("\t[0] Exit")
        print("==========================================\n")

        choice = str(input("Enter a number: "))
        
        if choice == "1": 
            rules_and_guidelines()
        
        elif choice == "2":
            lifelines()
        
        elif choice == "3": 

            if game: #if game = True
                easy_questions()
                average_questions()
                difficult_questions()
                extra_bonus_questions(score)
                game = False #makes sure the game is only played once
            
            elif not game:
                print("You can only play the game once!")
                print("Please save your data to the leaderbeoard and exit the game!")
            
        elif choice == "4":
            save_to_leaderboards()
        
        elif choice == "5":
            view_leaderboards()
        
        elif choice == "6":
            score_prize()
        
        elif choice == "0":
             exit()
             break             
        else: 
            print("Invalid input! please enter an integer from [0 - 6]!")

main()