#trainees = ["John", [2, ["James","Mary"]]]
#1. Display 2 from the list.
#2. Output James  from the list.
#3. Using a method add 56 at the end of the list.
#4. Using a method add the name Mike between James and Mary
#5. Change the value of 2 to 8
#6. Remove John and Mary from the list.
#7. Using a function, determine the length of the list

trainees=["John", [2, ["James","Mary"]]]
trainees=["John", [2, ["James","Mary"]]]
print(trainees[1][1][0])
# print(trainees[0][2])
# print(trainees[1][0])

trainees.append(56)
print(trainees)
#trainees.insert([0],"Mike",)
#print(trainees)
trainees=['John', [2, ['James', 'Mary']], 56]
#trainees.insert(["James"],"Mike")
trainees[1][1].insert(1,'Mike')
print(trainees)
#Change the value of 2 to 8
trainees[1][0]=8
print(trainees)
#Remove John and Mary from the list.
trainees=['John', [8, ['James', 'Mike', 'Mary']], 56]
trainees.remove('John')
print(trainees)
trainees=[[8, ['James', 'Mike', 'Mary']], 56]
trainees[0][1].remove('Mary')
print(trainees)
 #Using a function, determine the length of the list
trainees=[[8, ['James', 'Mike']], 56]
print(len(trainees))
#2. Output James  from the list.
trainees=[[8, ['James', 'Mike']], 56]
print(trainees[0][1][0])


