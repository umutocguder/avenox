#!/bin/sh
/Library/Frameworks/Python.framework/Versions/3.14/bin/python3 /Users/umut/mycodespaces/avenox/beyin.py update
beyin_update_exit=$?
printf "\nKapatmak icin Enter tusuna basin. "
read -r beyin_update_reply || true
exit "$beyin_update_exit"
