import json
# Open and load the file
with open('users.json','r') as file:
   data=json.load(file)
#print(data[0]['hobbies'])
print(data['user1']['hobbies'])
# data[0]['age']=26
# data[1]['hobbies']=["cricket"]
# data[1]['hobbies'].append("codding")
# print(data[0]['age'])

data['user1']['age']=26
data['user2']['hobbies']=["cricket"]
data['user2']['hobbies'].append("codding")
data["user2"]["hobbies"].append("reading")
#a dict can have double or single quote and json should must have double quote


print(data['user1']['age'])

with open('users.json','w') as file:
    json.dump(data,file,indent=4)#converting back to json and saving the updated data in that json file
 

 