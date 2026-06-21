tasks_list = input ("enter your tasks for today spearted by common : ").split(" ,")
done_tasks = []
ignoring_tasks = []
for i in tasks_list :
    print (f"\n{i}\n")
    question = input (f"Did you finish {i} already? (yes/no) \n").lower()
    if question == "yes" :
        print ("Nice Job")
        done_tasks.append(i)
        print ("------------------------")
    else :
        print ("Try not to put it off")
        ignoring_tasks.append(i)
        print ("------------------------")
#another question out of for loop
progress = input("Do you want to see your today's progress ? (yes/no)\n").upper()
if progress == "YES" :
      print ("\n           ******Done Tasks*******\n")
      print (done_tasks)
      print ("\n           ******Ignoring Tasks*******\n")
      print (ignoring_tasks)      
else :
    input("press enter to exit ")