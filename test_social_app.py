from main import User, Admin, Post, Feed, simple_log
import time

def test_user_registration():
    user = User.register(1, 'yulia', 'yulia@gmail.com', '12345')
    assert user.username == 'yulia'
    assert user.email == 'yulia@gmail.com'
    assert user._password == '12345'

def test_user_login():
    user = User(1, 'yulia', 'yulia@gmail.com', '12345')
    assert user.login('12345') is True
    assert user.login('11111') is False

def test_user_following():
    u1 = User(1, 'yulia', 'yulia@gmail.com', '12345')
    u2 = User(2, 'alex', 'alex@icloud.com', '132103')

    u2.follow(u1)

    assert u1 in u2.following
    assert u2 in u1.followers
    assert len(u1.notifications) == 1
    assert 'started following you' in u1.notifications[0].message

def test_user_unfollowing():
    u1 = User(1, 'yulia', 'yulia@gmail.com', '12345')
    u2 = User(2, 'alex', 'alex@icloud.com', '132103')

    u1.follow(u2)
    u1.unfollow(u2)

    assert u2 not in u1.following
    assert u1 not in u2.followers

def test_create_post():
    user = User(1, 'yulia', 'yulia@gmail.com', '12345')
    post = user.create_post('Smth creative')

    assert post.content == 'Smth creative'
    assert post.author is user
    assert post in user.posts

def test_post_likes():
    u1 = User(1, 'yulia', 'yulia@gmail.com', '12345')
    u2 = User(2, 'alex', 'alex@icloud.com', '132103')

    post = u1.create_post('Some creative content')
    post.add_like(u2)
    assert u2 in post.likes
    assert len(u1.notifications) == 1
    assert 'liked your post' in u1.notifications[0].message

def test_post_comments():
    u1 = User(1, 'yulia', 'yulia@gmail.com', '12345')
    u2 = User(2, 'alex', 'alex@icloud.com', '132103')

    post = u1.create_post('Some content')
    comment = post.add_comment(u2, '🔥🔥🔥')
    assert len(post.comments) == 1
    assert comment.content == '🔥🔥🔥'
    assert comment.author is u2
    assert len(u1.notifications) == 1
    assert 'commented on your post' in u1.notifications[0].message

def test_feed_order():
    u1 = User(1, 'yulia', 'yulia@gmail.com', '12345')
    u2 = User(2, 'alex', 'alex@icloud.com', '132103')

    u2.follow(u1)

    p1 = u1.create_post('old')
    time.sleep(1)  # Ensure a time difference between posts
    p2 = u1.create_post('new')

    feed = Feed(u2)
    posts = feed.get_feed_posts()

    assert posts[0].content == 'new'
    assert posts[1].content == 'old'

def test_simple_log_basic():
    @simple_log
    def hello():
        return "ok"

    assert hello() == "ok"

def test_user_notification():
    user = User.register(1, 'yulia', 'yulia@gmail.com', '12345')
    
    user.notify('Some notification...')

    assert len(user.notifications) == 1
    assert user.notifications[0].message == 'Some notification...'
    assert user.notifications[0].seen is False

def test_mark_notification_as_seen():
    user = User.register(2, 'alex', 'alex@icloud.com', '132103')
    user.notify('Message...')
    
    n = user.notifications[0]
    n.mark_as_seen()

    assert n.seen is True

def test_admin_notify_no_crash():
    admin = Admin(1, 'yulia', 'yulia@gmail.com', '12345')
    admin.notify("Test message")