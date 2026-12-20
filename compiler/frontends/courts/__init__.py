"""Court decisions front end (courts family). Importing the package applies the per-country rule switch list
(ports.py) to the adapter once."""
from . import adapter as _adapter, ports as _ports

_ports.apply(_adapter)
