from . import core  # noqa: F401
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
