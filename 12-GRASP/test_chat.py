import pytest

from chat import ChatRoom, ChatUser


def make_room(*names):
    room = ChatRoom()
    users = [ChatUser(name) for name in names]
    for user in users:
        room.join(user)
    return (room, *users)


def test_message_goes_to_everyone_except_sender():
    _, ann, bob, cid = make_room("Ann", "Bob", "Cid")
    ann.say("привіт")
    assert bob.inbox == ("Ann: привіт",) == cid.inbox
    assert ann.inbox == ()


def test_leaving_stops_messages():
    room, ann, bob = make_room("Ann", "Bob")
    room.leave(bob)
    ann.say("ти тут?")
    assert bob.inbox == ()


def test_say_outside_room_raises_runtime_error():
    lonely = ChatUser("Zed")
    with pytest.raises(RuntimeError):
        lonely.say("є хто?")
    room, ann, _ = make_room("Ann", "Bob")
    room.leave(ann)
    with pytest.raises(RuntimeError):
        ann.say("я пішла")


def test_users_do_not_know_each_other():
    _, ann, bob = make_room("Ann", "Bob")
    assert not any(isinstance(v, ChatUser) for v in vars(ann).values())
    assert not any(isinstance(v, ChatUser) for v in vars(bob).values())


def test_alone_in_room_nobody_receives():
    _, ann = make_room("Ann")
    ann.say("ехо?")
    assert ann.inbox == ()


def test_join_and_leave_errors():
    room, ann = make_room("Ann")
    with pytest.raises(ValueError):
        room.join(ann)
    room.leave(ann)
    with pytest.raises(ValueError):
        room.leave(ann)
    with pytest.raises(ValueError):
        make_room("A")[1].say(" ")
