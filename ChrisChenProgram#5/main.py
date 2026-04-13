# Chris Chen
# CS302 – Program 5
# Main menu program. Creates accounts, stores them in the BST, lets the user
# search, switch accounts, add posts, view stats, and remove/display accounts.
from social_media import instagram, tiktok, youtube
from bst import bst

#chrische@pdx.edu, chris chen, cs302 program #5


def main():
    #user first creates all 3 accounts 
    tree = bst()
    
    print("Welcome to your Social Media collection!\n")

    username = input("Enter your username: ")


    print("\n--- Setup Instagram Profile ---")
    #if user types any invalid input he must restart till he creates a object with valid input
    while True:
        try:
            ig_followers = int(input("Instagram followers: "))
            ig_likes = int(input("Total likes: "))
            ig_following = int(input("How many people you follow: "))
            ig = instagram(username, ig_followers, ig_likes, ig_following)
            tree.insert(ig)
            break
        except Exception as e:
            print("Invalid input. Please try again.\n")


    print("\n--- Setup TikTok Profile ---")
    while True:
        try:
            tk_followers = int(input("TikTok followers: "))
            tk_views = int(input("Total views: "))
            tk_comments = int(input("Total comments: "))
            tk = tiktok(username, tk_followers, tk_views, tk_comments)
            tree.insert(tk)
            break
        except Exception as e:
            print("Invalid input. Please try again.\n")


    print("\n--- Setup YouTube Profile ---")
    while True:
        try:
            yt_followers = int(input("YouTube subscribers: "))
            yt_videos = int(input("Total videos: "))
            yt_watch = int(input("Total watch time: "))
            yt = youtube(username, yt_followers, yt_videos, yt_watch)
            tree.insert(yt)
            break
        except Exception as e:
            print("Invalid input. Please try again.\n")
    
    #main menu choice for user to choose from
    print("Pick a choice below:")
    choice = input(
        "1. Instagram\n"
        "2. TikTok\n"
        "3. Youtube\n"
        "4. Display ALL accounts\n"
        "5. Remove an account by username\n"
        "6. quit\n"
        "choice: "
    )
    #if choice is 6 user quits
    while choice != "6":
    
        
        if choice == "1":
            while True:
                print("Welcome to Instagram pick a option below")
                i_choice = input(
                    "0. search for a account to use\n"
                    "1. add a new post\n"
                    "2. display your stats\n"
                    "3. unfollow people\n"
                    "4. buy fake likes\n"
                    "5. create a new instagram account\n"
                    "6. return to main menu\n"
                    "choice: "
                )
                
                if i_choice == "6":
                    break

                if i_choice == "0":
                    find_username = input("search for an account to use:\n")
                    found = tree.retrieve(find_username)
                    
                    if found:
                        ig = found
                        print("Switched to account:", ig._username)
                    else:
                        print("Account not found")
                
                elif i_choice == "1":
                    description = input("what are you posting:")
                    ig.add_post(description)
            
                elif i_choice == "2":
                    ig.display()
                
                elif i_choice == "3":
                    try:
                        amount = int(input("How many people do you want to unfollow: "))
                        ig.unfollow(amount)
                    except Exception as e:
                        print("Invalid input. Please try again.\n")
                
                elif i_choice == "4":
                    try:
                        fake_likes = int(input("How many likes do you want to buy: "))
                        ig.buy_likes(fake_likes)
                    except Exception as e:
                        print("Invalid input. Please try again.\n")
                
                elif i_choice == "5":
                    new_username = input("Enter your username: ")
                    print("\n--- Setup your new Instagram Profile ---")
                    try:
                        ig_followers = int(input("Instagram followers: "))
                        ig_likes = int(input("Total likes: "))
                        ig_following = int(input("How many people you follow: "))
                        ig = instagram(new_username, ig_followers, ig_likes, ig_following)
                        tree.insert(ig)
                    except Exception as e:
                        print("Invalid input. Please try again.\n")


        #if choice = 2 then user steps into tiktok
        if choice == "2":
            while True:
                print("Welcome to TikTok pick a option below")
                t_choice = input(
                    "0. search for an account to use\n"
                    "1. add a new post\n"
                    "2. display your stats\n"
                    "3. show engagement rate\n"
                    "4. buy fake views\n"
                    "5. create a new tiktok account\n"
                    "6. return to main menu\n"
                    "choice: "
                )

                #return back to main menu 
                if t_choice == "6":
                    break
                
                if t_choice == "0":
                    find_username = input("search for an account to use:\n")
                    found = tree.retrieve(find_username)
                    
                    if found:
                        tk = found
                        print("Switched to account:", tk._username)
                    else:
                        print("Account not found")
                
                elif t_choice == "1":
                    description = input("what are you posting:")
                    tk.add_post(description)
            
                elif t_choice == "2":
                    tk.display()
                
                elif t_choice == "3":
                    print("Engagement rate:", tk.engagement_rate())
                
                elif t_choice == "4":
                    try:
                        fake_views = int(input("How many views do you want to buy: "))
                        tk.buy_views(fake_views)
                    except Exception as e:
                        print("Invalid input. Please try again.\n")
                
                elif t_choice == "5":
                    new_username = input("Enter your username: ")
                    print("\n--- Setup your new TikTok Profile ---")
                    try:
                        tk_followers = int(input("TikTok followers: "))
                        tk_views = int(input("Total views: "))
                        tk_comments = int(input("Total comments: "))
                        tk = tiktok(new_username, tk_followers, tk_views, tk_comments)
                        tree.insert(tk)
                    except Exception as e:
                        print("Invalid input. Please try again.\n")



        #if choice is 3 step into youtube
        if choice == "3":
            while True:
                print("Welcome to YouTube pick a option below")
                y_choice = input(
                    "0. search for an account to use\n"
                    "1. add a new post\n"
                    "2. display your stats\n"
                    "3. view accomplishments\n"
                    "4. see average views\n"
                    "5. create a new youtube account\n"
                    "6. return to main menu\n"
                    "choice: "
                )

                if y_choice == "6":
                    break
                
                if y_choice == "0":
                    find_username = input("search for an account to use:\n")
                    found = tree.retrieve(find_username)
                    #if account is found then we switch over to using that returned acc
                    if found:
                        yt = found
                        print("Switched to account:", yt._username)
                    else:
                        print("Account not found")
                
                elif y_choice == "1":
                    description = input("what are you posting:")
                    yt.add_post(description)
            
                elif y_choice == "2":
                    yt.display()
                
                elif y_choice == "3":
                    yt.accomplishments()
                
                elif y_choice == "4":
                    print("average views per video:", yt.average_views())
                
                elif y_choice == "5":
                    new_username = input("Enter your username: ")
                    print("\n--- Setup your new YouTube Profile ---")
                    try:
                        yt_followers = int(input("YouTube followers: "))
                        yt_videos = int(input("Total videos: "))
                        yt_watch_time = int(input("Total channel watch time: "))
                        yt = youtube(new_username, yt_followers, yt_videos, yt_watch_time)
                        tree.insert(yt)
                    except Exception as e:
                        print("Invalid input. Please try again.\n")



        #calls the display all function and shows everything in the tree
        if choice == "4":
            print("\n--- ALL ACCOUNTS ---")
            tree.display()

        #removes account based on username input 
        if choice == "5":
            try:
                name = input("Enter USERNAME of account to remove: ")
                tree.remove(name)
                print("Removed account with username =", name)
            except Exception as e:
                print("Invalid input. Please try again.\n")

        # ask again
        print("\nPick a choice below:")
        choice = input(
            "1. Instagram\n"
            "2. TikTok\n"
            "3. Youtube\n"
            "4. Display ALL accounts\n"
            "5. Remove an account by username\n"
            "6. quit\n"
            "choice: "
        )


        
        
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    """
    profile = instagram("Chris", 1, 1 ,1)
    profile2 = instagram("Christina", 1, 1, 1)
    
    #profile.display()
    #profile2.display()
    
    
    tree = bst()
    
    tree.insert(profile)
    tree.insert(profile2)
    
    #tree.display()
    
    search = input("What is the username of the profile you want to search for?: ")
    tree.retrieve(search)
    """
    
    
    
if __name__ == "__main__":
    main()
