# -*- encoding=utf8 -*-
__author__ = "yahya.hardiyanto"

from airtest.core.api import *

auto_setup(__file__)

# Stop or terminate Running AUT
stop_app("com.ferrero.applayduGP")
# Launch AUT
start_app("com.ferrero.applayduGP")
sleep(20)