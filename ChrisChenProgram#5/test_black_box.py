# Chris Chen
# CS302 – Program 5
# Black box and glass box tests for my SocialMedia classes and BST.
# Makes sure all input validation, inserts, retrieves, and removals work correctly.
import pytest
import random
from social_media import SocialMedia, instagram, tiktok, youtube
from bst import bst

#BLACK BOX TESTS
# --------------------------------------------------
# SOCIAL MEDIA
# --------------------------------------------------

def test_add_post():
    sm = SocialMedia("Chris", 100)
    sm.add_post("first post")
    assert len(sm._posts) == 1
    assert sm._posts[0] == "first post"

def test_change_username():
    obj = SocialMedia("Chris", 100)
    obj.change_username("chris")
    assert obj._username == "chris"

def test_new_follower():
    obj = SocialMedia("Chris", 100)
    obj.new_followers()
    assert obj._followers > 100

# INVALID INPUTS
def test_invalid_username_empty():
    with pytest.raises(ValueError):
        SocialMedia("", 100)

def test_invalid_username_not_string():
    with pytest.raises(ValueError):
        SocialMedia(123, 100)

def test_invalid_followers_not_int():
    with pytest.raises(TypeError):
        SocialMedia("Chris", "hello")

def test_invalid_followers_negative():
    with pytest.raises(ValueError):
        SocialMedia("Chris", -1)


# --------------------------------------------------
# INSTAGRAM
# --------------------------------------------------

def test_unfollow():
    obj = instagram("Chris", 100, 100, 100)
    obj.unfollow(10)
    assert obj._following == 90

def test_buy_likes():
    obj = instagram("Chris", 100, 100, 100)
    obj.buy_likes(10)
    assert obj._likes == 110

def test_new_likes():
    obj = instagram("Chris", 100, 100, 100)
    obj.new_likes()
    assert obj._likes > 100
    assert obj._following > 100

# INVALID INPUTS
def test_instagram_invalid_likes_type():
    with pytest.raises(TypeError):
        instagram("Chris", 100, "hello", 10)

def test_instagram_invalid_likes_negative():
    with pytest.raises(ValueError):
        instagram("Chris", 100, -10, 10)

def test_instagram_invalid_following_type():
    with pytest.raises(TypeError):
        instagram("Chris", 100, 10, "ten")

def test_instagram_invalid_following_negative():
    with pytest.raises(ValueError):
        instagram("Chris", 100, 10, -5)

def test_instagram_unfollow_negative_amount():
    ig = instagram("Chris", 100, 100, 100)
    with pytest.raises(ValueError):
        ig.unfollow(-5)

def test_instagram_unfollow_too_much():
    ig = instagram("Chris", 100, 100, 10)
    with pytest.raises(ValueError):
        ig.unfollow(20)

def test_instagram_unfollow_type_error():
    ig = instagram("Chris", 100, 100, 100)
    with pytest.raises(TypeError):
        ig.unfollow("ten")

def test_instagram_buy_likes_negative():
    ig = instagram("Chris", 100, 100, 100)
    with pytest.raises(ValueError):
        ig.buy_likes(-10)

def test_instagram_buy_likes_type_error():
    ig = instagram("Chris", 100, 100, 100)
    with pytest.raises(TypeError):
        ig.buy_likes("hello")


# --------------------------------------------------
# TIKTOK
# --------------------------------------------------

def test_engagement_rate():
    obj = tiktok("Chris", 100, 100, 100)
    assert obj.engagement_rate() == obj._comments / obj._views * 100

def test_buy_views():
    obj = tiktok("Chris", 100, 100, 100)
    obj.buy_views(100)
    assert obj._views == 200

def test_new_views():
    obj = tiktok("Chris", 100, 100, 100)
    obj.new_views()
    assert obj._views > 100
    assert obj._comments > 100

# INVALID INPUTS
def test_tiktok_invalid_views_type():
    with pytest.raises(TypeError):
        tiktok("Chris", 100, "hello", 50)

def test_tiktok_invalid_views_negative():
    with pytest.raises(ValueError):
        tiktok("Chris", 100, -5, 50)

def test_tiktok_invalid_comments_type():
    with pytest.raises(TypeError):
        tiktok("Chris", 100, 100, "wow")

def test_tiktok_invalid_comments_negative():
    with pytest.raises(ValueError):
        tiktok("Chris", 100, 100, -10)

def test_tiktok_buy_views_negative():
    tk = tiktok("Chris", 100, 100, 100)
    with pytest.raises(ValueError):
        tk.buy_views(-1)

def test_tiktok_buy_views_type_error():
    tk = tiktok("Chris", 100, 100, 100)
    with pytest.raises(TypeError):
        tk.buy_views("hello")

def test_tiktok_buy_views_too_large():
    tk = tiktok("Chris", 100, 100, 100)
    with pytest.raises(ValueError):
        tk.buy_views(200000)


# --------------------------------------------------
# YOUTUBE
# --------------------------------------------------

def test_accomplishments(capsys):
    obj = youtube("Chris", 50000, 0, 100)
    obj.accomplishments()
    output = capsys.readouterr().out
    assert "you don't have any plaques yet" in output

def test_silver_accomplishments(capsys):
    yt = youtube("Ninja", 100000, 0, 100)
    yt.accomplishments()
    output = capsys.readouterr().out
    assert "silver" in output.lower()

def test_gold_accomplishments(capsys):
    yt = youtube("Ninja", 1000000, 0, 100)
    yt.accomplishments()
    output = capsys.readouterr().out
    assert "silver" in output.lower()
    assert "gold" in output.lower()

def test_revenue():
    yt = youtube("Ninja", 100, 100, 100)
    yt.revenue()
    assert yt._watch_time > 100
    assert yt._followers > 100

def test_average_views():
    yt = youtube("Ninja", 100, 100, 100)
    assert yt.average_views() == yt._watch_time / yt._videos

# INVALID INPUTS
def test_youtube_invalid_videos_type():
    with pytest.raises(TypeError):
        youtube("Chris", 100, "hello", 50)

def test_youtube_invalid_videos_negative():
    with pytest.raises(ValueError):
        youtube("Chris", 100, -1, 50)

def test_youtube_invalid_watch_time_type():
    with pytest.raises(TypeError):
        youtube("Chris", 100, 10, "sixty")

def test_youtube_invalid_watch_time_negative():
    with pytest.raises(ValueError):
        youtube("Chris", 100, 10, -20)



