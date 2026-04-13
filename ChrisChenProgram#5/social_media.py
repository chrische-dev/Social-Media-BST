# Chris Chen
# CS302 – Program 5
# SocialMedia base class + Instagram, TikTok, YouTube derived classes.
# Handles all input validation and user stats used in the BST.
import random

class SocialMedia:
    #constructor, we pass in arguments to copy over to our data members
    def __init__(self, username: str, followers: int):
        
        #if username input is not a string or is empty
        if not isinstance(username, str) or username.strip() == "":
            raise ValueError("username must be a non-empty string")

        #if follower input is not a integer
        if not isinstance(followers, int):
            raise TypeError("followers must be an int")

        # follower input can't be negative
        if followers < 0:
            raise ValueError("followers must be >= 0")

        #data members are protected, we copy over the data we passed into the constructor
        self._username = username
        self._followers = followers
        self._posts = []
        
    def __eq__(self, username_input):
        if not isinstance(username_input, SocialMedia):
            return False
        return self._username == username_input

    def __lt__(self, username_input):
        if not isinstance(username_input, SocialMedia):
            return False
        return self._username < username_input

    def __gt__(self, username_input):
        if not isinstance(username_input, SocialMedia):
            return False
        return self._username > username_input


    def add_post(self, description: str):
        #user gives description of their post, is input is not a string or is empty raise error
        if not isinstance(description, str) or description.strip() == "":
            raise ValueError("description must be a non empty string")
        
        self._posts.append(description)


    def change_username(self, newname: str):
        
        #change username, if name input is not a string or is empty raise error
        if not isinstance(newname, str) or newname.strip() == "":
            raise ValueError("username cannot be empty")

        #otherwise copy over data
        self._username = newname

    def new_followers(self):
        #add followers after every post you make randomized
        self._followers += random.randint(1, 50)

    def display(self):
        print(f"User: {self._username}")
        print(f"Followers: {self._followers}")
        print("Posts:")
        #for loop to loop through list to display every index until empty
        for i in self._posts:
            print(f" - {i}")


class instagram(SocialMedia):
    def __init__(self, username: str, followers: int, likes: int, following: int):
        #call base class constructor to initialize it's data members
        super().__init__(username, followers) 

        #if likes inout is not a integer raise value error
        if not isinstance(likes, int):
            raise TypeError("input must be a integer")
        
        # or if likes is negative, it cannot be negative
        if likes < 0:
            raise ValueError("likes cannot be negative")

        # if following count input is not a integer raise type error
        if not isinstance(following, int):
            raise TypeError("input must be a int")
        
        #if following input is negative raise value error
        if following < 0:
            raise ValueError("input can't be negative")

        # otherwise copy into our data members
        # one underscore for protected 
        self._likes = likes
        self._following = following

    def unfollow(self, amount):
        
        #if input is not a integer raise type error
        if not isinstance(amount, int):
            raise TypeError("input must be a integer")

        #if amount input is negative raise value error
        if amount < 0:
            raise ValueError("input can't be negative")

        # if amount of people to unfollow is greater than yur following raise value error
        if amount > self._following:
            raise ValueError("cannot unfollow more people than you follow")

        #otherwise take off following count
        self._following -= amount

    def buy_likes(self, fake_likes):
        #if fake_likes input is not a integer raise type error
        if not isinstance(fake_likes, int):
            raise TypeError("input must be a integer")
        
        # if fake_likes you want to buy is less than 0 raise value error
        if fake_likes < 0:
            raise ValueError("input can't be negative")

        #otherwise add fake likes
        self._likes += fake_likes

    #new likes and following after every post random
    def new_likes(self):
        self._likes += random.randint(1, 1000)
        self._following += random.randint(1, 300)


    def display(self):
        super().display()
        print(f"Likes: {self._likes}")
        print(f"Following: {self._following}")


class tiktok(SocialMedia):
    def __init__(self, username: str, followers: int, views: int, comments: int):
        super().__init__(username, followers)

        if not isinstance(views, int):
            raise TypeError("input must be a integer")
        if views < 0:
            raise ValueError("input can't be negative")

        if not isinstance(comments, int):
            raise TypeError("input must be a integer")
        if comments < 0:
            raise ValueError("input can't be negative")

        self._views = views
        self._comments = comments

    def engagement_rate(self):
        if self._views == 0:
            return 0
        return self._comments / self._views * 100

    def buy_views(self, fake_views):
        if not isinstance(fake_views, int):
            raise TypeError("input must be a integer")
        if fake_views < 0:
            raise ValueError("input can't be negative")
        if fake_views > 100000:
            raise ValueError("you can't buy that many views at once")

        self._views += fake_views

    def new_views(self):
        self._views += random.randint(100, 10000)
        self._comments += random.randint(1, 1000)

    def display(self):
        super().display()
        print(f"Views: {self._views}")
        print(f"Comments: {self._comments}")


class youtube(SocialMedia):
    def __init__(self, username: int, followers: int, videos: int, watch_time: int):
        super().__init__(username, followers)

        if not isinstance(videos, int):
            raise TypeError("input must be a integer")
        if videos < 0:
            raise ValueError("input can't be negative")

        if not isinstance(watch_time, int):
            raise TypeError("input must be a integer")
        if watch_time < 0:
            raise ValueError("input can't be negative")

        self._videos = videos
        self._watch_time = watch_time

    def accomplishments(self):
        
        if self._followers < 100000:
            print("you don't have any plaques yet, keep grinding!")

        if self._followers >= 100000:
            print("you have the silver play button!")

        if self._followers >= 1000000:
            print("you have the gold play button!")

        if self._followers >= 10000000:
            print("you have the diamond play button!")

    def revenue(self):
        self._watch_time += random.randint(1, 24)
        self._followers += random.randint(1,1000)

    def average_views(self):
        if self._videos == 0:
            return 0

        average = self._watch_time / self._videos
        return average

    def display(self):
        super().display()
        print(f"Videos: {self._videos}")
        print(f"Watch time: {self._watch_time}")
