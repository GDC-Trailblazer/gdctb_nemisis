"""
This module provides errors/exceptions and warnings of general use.

Exceptions that are specific to a given package should **not** be here,
but rather in the particular package.

This code is based on that provided by SunPy see
    licenses/SUNPY.rst
"""

import warnings

__all__ = [
    "nemisisDeprecationWarning",
    "nemisisPendingDeprecationWarning",
    "nemisisUserWarning",
    "nemisisWarning",
    "warn_deprecated",
    "warn_user",
]


class nemisisWarning(Warning):
    """
    The base warning class from which all GDCTB NEMISIS warnings should inherit.

    Any warning inheriting from this class is handled by the GDCTB NEMISIS
    logger. This warning should not be issued in normal code. Use
    "nemisisUserWarning" instead or a specific sub-class.
    """


class nemisisUserWarning(UserWarning, nemisisWarning):
    """
    The primary warning class for GDCTB NEMISIS.

    Use this if you do not need a specific type of warning.
    """


class nemisisDeprecationWarning(FutureWarning, nemisisWarning):
    """
    A warning class to indicate a deprecated feature.
    """


class nemisisPendingDeprecationWarning(PendingDeprecationWarning, nemisisWarning):
    """
    A warning class to indicate a soon-to-be deprecated feature.
    """


def warn_user(msg, stacklevel=1):
    """
    Raise a `nemisisUserWarning`.

    Parameters
    ----------
    msg : str
        Warning message.
    stacklevel : int
        This is interpreted relative to the call to this function,
        e.g. ``stacklevel=1`` (the default) sets the stack level in the
        code that calls this function.
    """
    warnings.warn(msg, nemisisUserWarning, stacklevel + 1)


def warn_deprecated(msg, stacklevel=1):
    """
    Raise a `nemisisDeprecationWarning`.

    Parameters
    ----------
    msg : str
        Warning message.
    stacklevel : int
        This is interpreted relative to the call to this function,
        e.g. ``stacklevel=1`` (the default) sets the stack level in the
        code that calls this function.
    """
    warnings.warn(msg, nemisisDeprecationWarning, stacklevel + 1)
