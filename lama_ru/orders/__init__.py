from enum import IntEnum

__all__ = ['HTTPStatus']

class HTPPStatus(IntEnum):
    def __new__(cls, value, phrase, description=''):
        obj = int.__new__(cls, value)
        obj.__value__ = value

        obj.phrase = phrase
        obj.description = description
        return obj
# redirection
SEE_OTHER = 303, 'See Other', 'Object moved -- see Method and URL list'