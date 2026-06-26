class User:
    #using init special function, we construct the object. we initialize the object
    # and every time an object is created, this init function is called nad we can give the object attributes.
    #we can set hte attributes manually like writing each attribute and set it to a string or int, but using the constructor,
    #we automatically set each object its attributes everytime the object is created.
    def __init__(self, user_id, username):
        #initialize attributes
        #the parameters are the attributes (like user_id)
        self.id = user_id
        self.username = username
        #we can initialize a default value to our object when our object is created
        #we don't need to add a special parameter like "followers" for it so
        #we don't always for example write 0 in the User() like (User("001", "Dana", 0). it seems wasteful.
        self.followers = 0
        self.following = 0

    #now we go for the functions. it's like other functions but this time its called Method!
    #Methods can change attributes.
    #it needs to have self parameter so that it knows the object that called it.
    def follow(self, user):
        user.followers += 1
        self.following += 1

def function():
    pass


user_1 = User("001", "Dana")
user_2 = User("002", "Sadaf")
#how to add attributes?
# we tab into the object, and give it an attribute like user's id
# user_1.id = "001"
# user_1.username = "Dana"

#in here, the object which has called the method gets to increase their following counts and
#the object which is passed into the method gets to increase their followers counts
user_1.follow(user_2)
print(user_2.followers)
print(user_1.following)


