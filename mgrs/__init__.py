from . import core
from ._native import MGRS as _NativeMGRS

__version__ = "1.7.1"


class MGRS(_NativeMGRS):
    """Coordinate conversions and cell geometries with decimal/DMS helpers."""

    def ddtodms(self, dd):
        """Take in dd string and convert to dms"""
        negative = dd < 0
        dd = abs(dd)
        minutes, seconds = divmod(dd * 3600, 60)
        degrees, minutes = divmod(minutes, 60)
        if negative:
            if degrees > 0:
                degrees = -degrees
            elif minutes > 0:
                minutes = -minutes
            else:
                seconds = -seconds
        return (degrees, minutes, seconds)

    def dmstodd(self, dms):
        """Convert compact DMS such as '321942.29N' to decimal degrees.

        A trailing or leading hemisphere letter or a leading sign sets the
        sign; W, S and '-' are negative.
        """
        text = dms.strip().upper()
        is_negative = "W" in text or "S" in text or text.startswith("-")
        number = text.translate(str.maketrans("", "", "WENS+-"))

        whole, _, fraction = number.partition(".")
        digits = whole + fraction
        # at least one degree digit, then two for the minutes and the seconds
        if len(whole) < 5 or not (digits.isascii() and digits.isdigit()):
            raise core.MGRSError(
                "unable to parse '%s' to decimal degrees" % dms
            )

        seconds = float("%s.%s" % (whole[-2:], fraction))
        dd = float(whole[:-4]) + float(whole[-4:-2]) / 60.0 + seconds / 3600.0
        return -dd if is_negative else dd
