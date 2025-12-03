from datetime import datetime
from abc import ABC, abstractmethod

def simple_log(func): #in console we see what method is called    
    def wrapper(*args, **kwargs):
        print(f"Method called: {func.__name__}")
        return func(*args, **kwargs)
    return wrapper

class Notifiable(ABC): #abstract class for objects that can receive notifications
    @abstractmethod
    def notify(self, message):
        pass

class User(Notifiable):
    def __init__(self, id, username, email, password):
        self.id = id
        self.username = username
        self.email = email
        self._password = password
        self.followers = set()
        self.following = set()
        self.posts = []
        self.notifications = []

    @staticmethod 
    def register(id, username, email, password): #static because it doesn't use 'self' or 'cls'
        return User(id, username, email, password) 
    
    def login(self, password): 
        return self.check_password(password)

    def check_password(self, password): #checking if provided password matches   
        return password == self._password 
    
    @simple_log
    def follow(self, user):
        if user != self and user not in self.following: #check for user not to follow him/herself and not to be already followed
            self.following.add(user) #adding the user to the followings
            user.followers.add(self) #adding followers to the user
            user.notify(f"{self.username} started following you") #to notify about new follower

    @simple_log
    def unfollow(self, user):
        if user in self.following: #check if user is in the followings
            self.following.remove(user) 
            user.followers.discard(self) #discard avoids error if not present

    @simple_log 
    def create_post(self, content):
        post = Post(author=self, content=content) #new instance of the Post class
        self.posts.append(post) #adding the post to the list of posts
        return post #to get the post object for further operations
    
    def notify(self, message): #receiving a notification       
        self.notifications.append(Notification(self, message))

    def __repr__(self): #for not showing the memory address, but readable string (representation)
        return f'User: {self.username}' 
    
class Post:
    def __init__(self, author, content) -> None:
        self.author = author
        self.content = content
        self.timestamp = datetime.now()
        self.likes = set() #storing the users who liked the post
        self.comments = []

    def add_like(self, user):
        if user not in self.likes: #to check if there already was this like
            self.likes.add(user) #adding the user to the set who liked the post
            self.author.notify(f"{user.username} liked your post") #to notify about new like

    def add_comment(self, author, content):
        comment = Comment(author=author, content=content) #new instance of the Comment class
        self.comments.append(comment) #adding the comment to the list of the comments
        self.author.notify(f"{author.username} commented on your post") #to notify that someone left a comment
        return comment #to get the comment object for further operations
    
    def __repr__(self): #for not showing the memory address, but readable string (representation)
        return f'Post: {self.content[:20]}... by {self.author}' #shortening the content not to be very long

class Notification:
    def __init__(self, reciever, message):
        self.reciever = reciever
        self.message = message
        self.timestamp = datetime.now() #to show the time when recieved
        self.seen = False #that for default it's nit written

    def mark_as_seen(self):
        self.seen = True 

    def __repr__(self):
        return f"Notification to {self.reciever.username}: {self.message}"

class Comment:
    def __init__(self, author, content):
        self.author = author
        self.content = content
        self.timestamp = datetime.now()

    def __repr__(self):
        return f"Comment by {self.author.username}: {self.content})"
    
class Feed:
    def __init__(self, user):
        self.user = user

    def get_feed_posts(self):
        posts = []
        for followed_user in self.user.following:
            posts.extend(followed_user.posts) #to add all the posts to the list of posts
        return sorted(posts, key=lambda p: p.timestamp, reverse=True) #to sort by time (new posts are upper)
    
class Admin(User):
    def notify(self, message):
        print(f'<ADMIN NOTIFICATION> {message}') #admin gets the notifications differently (User keeps the notifications in the list, while Admin gets the message in the console)
