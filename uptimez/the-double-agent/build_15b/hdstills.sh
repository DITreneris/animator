cd /home/claude/src/animator/uptimez/src; E=/tmp/da_15b_end_canon_desk_gem_low_seat; A="canon desk gem low seat"
cp $E/da_s8_final_v17.png /tmp/b15/keep_s8.png
HD=1 PYTHONPATH=. python3 da_split_end.py pam $E $A leans > /tmp/b15/h1.log 2>&1
HD=1 PYTHONPATH=. python3 da_split_end.py pam $E $A > /tmp/b15/h2.log 2>&1
HD=1 PYTHONPATH=. python3 da_split_end.py rest $E $A > /tmp/b15/h3.log 2>&1
echo done > /tmp/b15/hd.done
