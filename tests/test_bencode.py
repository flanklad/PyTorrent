from pytorrent.bencode import decode
import pytest

def test_decode_integer():
    assert decode(b'i42e') == (42,4) #tuple

def test_decode_string():
    assert decode(b"4:spam") == (b"spam", 6)

def test_decode_list():
    assert decode(b"l4:spam4:eggse") == ([b"spam", b"eggs"], 14)

def test_decode_dictionary():
    assert decode(b"d3:cat4:meow3:dog4:woofe") == (
        {b"cat": b"meow", b"dog": b"woof"}, 24
    )
def test_decode_nested_dictionary():
    assert decode(b"d4:infod4:name4:testee") == (
        {b"info": {b"name": b"test"}}, 22
    )

def test_invalid_integer():
    with pytest.raises(ValueError):
        decode(b"i12")


def test_invalid_string_length():
    with pytest.raises(ValueError):
        decode(b"5:cat")


def test_invalid_token():
    with pytest.raises(ValueError):
        decode(b"x123")

def test_integer_leading_zero():
    with pytest.raises(ValueError):
        decode(b"i03e")

def test_negative_zero():
    with pytest.raises(ValueError):
        decode(b"i-0e")

def test_string_leading_zero():
    with pytest.raises(ValueError):
        decode(b"03:cat")

def test_unsorted_dictionary():
    with pytest.raises(ValueError):
        decode(b"d3:dog1:a3:cat1:be")