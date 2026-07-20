import random
def main(chosen):
    secretclone=chosen
    result=[""]*5
    words=load_words()
    guess="SLATE"
    secret=secretclone.upper()
    result=checker(guess,secret)
    print(guess)
    print(result)
    print(" ")
    num_of_guesses=1
    if guess==secret:
            print("correct")
            print(num_of_guesses) 
            return num_of_guesses

    while True:
        num_of_guesses+=1

        ranked_words=filter(result,guess,words)
        sorted_words=sorted(ranked_words.items(),key=lambda pair: pair[1],reverse=True)
        secret=secretclone.upper()
        guess=sorted_words[0][0]
        words=list(ranked_words.keys())
        secret=list(secret)
        guess=list(guess)
        if num_of_guesses==2:
            guess="ROUND"
            result=checker(guess,secret)
        print(guess)
        print(result)
        print(" ")
        if guess==secret:
            print("correct")
            print(num_of_guesses) 
            return num_of_guesses
        result=checker(guess,secret)



def checker(guess,secret):
    result=[""]*5
    twin=list(secret) 
    for i in range (5):
        if guess[i]==twin[i]:
            result[i]="G"
            twin[i]=""
    for i in range(5):
        if result[i]=="":
            for j in range(5):
                if guess[i]==twin[j]:
                    result[i]="Y"
                    twin[j]=""
    for i in range(5):
        if result[i]=="": result[i]="B"
    return result



def filter(result, guess, words):
    keys=[]
    values=[]
    newwords=[]
    for word in words:
        if checker(list(guess),list(word))==result:
            values.append(makeval(word))
            keys.append(word)
    newwords=dict(zip(keys,values))
    return newwords

def makeval(word):
    rew=0
    lett=list(word)
    for i in range(5):
        if lett[i] in ["A", "E", "I", "O", "U", "R", "L", "T"]: rew+=1
        if i!=4 and lett[i]=="S": rew+=1
        if i==4 and lett[i]=="S": rew-=1
    if len(set(lett)) < 5:rew -= 2
    return rew





def load_words():
    with open("wordList.txt") as f:
        words = [word.strip().upper() for word in f]
    return words

def solver():
    choice=load_words()
    tot_words=len(choice)
    result=[""]*tot_words
    summ=0
    for i in range(tot_words):
        result[i]=main(choice[i])
    for i in range(tot_words):
        summ+=result[i]
    fin_avg=summ/tot_words
    return print(fin_avg)

solver()
