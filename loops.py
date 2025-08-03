list_of_cloud = ["aws","azure","gcp","digital ocean","utho","alibaba","oracle"]
cloud = "gcp" #variable
print(list_of_cloud)

# add a new cloud Salesforce

list_of_cloud.append("Salesforce")

# add a new cloud IBM

list_of_cloud.append("IBM")

print(list_of_cloud)

list_of_cloud.insert(2,"Heroku")
print(list_of_cloud)


print(len(list_of_cloud))

list_of_cloud.insert(0,"Hello cloud")
print(list_of_cloud)

#iteration of list
for cloud in list_of_cloud:
    print(" ")
    print(cloud)
     
for i in range (1,11):
    print("hello dosto")