** start of main.py **

def get_longest_word(sentence):
    r=sentence.replace(".","")
    AsList=r.split()
    i=0
    

    first=AsList[0]
    firstcount=len(first)
 

    while i<len(AsList):
        word=AsList[i]
        j=0
        count=0
        while j <len(word):
            count+=1
            j+=1
        if(count>firstcount):
            first = word
            firstcount = count
        
        i+=1




    return first


** end of main.py **

