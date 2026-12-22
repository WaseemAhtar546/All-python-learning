
#Practicale Questions 
#Find the Specific word in a file
word = "programing"
with open("practice.txt","r") as f:
    data = f.read()
    if(data.find(word) != -1):
        print("found")
    else:
        print("not found")
        
 #replacement of a word to other word
 
with open("practice.txt")as f:
        data = f.read()   
new_data =data.replace("python","Java")  
print(new_data)

#Searching for" a that at which line word that where it exist
def check_for_line():
    word = "learning"
    line_no = 1

    with open("practice.txt", "r") as f:
        while True:
            data = f.readline()

            if data == "":
                print(-1)
                return

            if word in data:
                print(line_no)
                return

            line_no += 1


            return -1
        
check_for_line()

            

