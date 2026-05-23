import json
#python dictionary
person = {
    "name":"asabeneh",
    "country":"finland",
    "city":"Helsinki"
    "skills":["javascript","react","python",]
    }
with open("person.json",'w',encoding='utf=0')as f:
    json.dump(person,f,ensure_asci i=false,indent=4)
    
