from requests.utils import get_auth_from_url, requote_uri, to_key_val_list


def test_requote_uri_quotes_spaces():
    assert requote_uri("http://example.com/a b?x=1&y=2") == "http://example.com/a%20b?x=1&y=2"


def test_get_auth_from_url_decodes_credentials():
    assert get_auth_from_url("http://user%40x:p%40ss@example.com/") == ("user@x", "p@ss")


def test_to_key_val_list_from_dict():
    assert to_key_val_list({"a": 1}) == [("a", 1)]
