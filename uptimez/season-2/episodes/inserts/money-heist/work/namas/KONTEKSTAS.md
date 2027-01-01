# Shared context (read first)
UptimeZ season 2, mini-arc "the money heist": vertical 9:16 comic shorts (TikTok, YouTube Shorts), about 24-28 s each, loops, flat cartoon, readable WITHOUT sound. The owner is Tomas.

## Tomas's order, 2027-01-01 13:13 (his words, translated)
"We populate the building, and then every next episode can start from the same frame, as Filipe falls. On the fifth floor is UPTIMEZ; fourth: the politician, a child can play, Suzan can watch, the politician can run around; on the fourth lives the detective; third Vale; first the dentist. Look at how best to lay them out across the episodes, where which action happens, which sheets to prepare and for whom."
He named the fourth floor twice (politician AND detective) and did not name the second. Our reading: they are NEIGHBOURS on the fourth floor, with a wall between them; the second is free. The other reading (detective on 3, Vale on 2) is possible: say if one is clearly better.

## The building picture (the establishing shot)
/home/claude/ag/heist/ep4/st2/02.png (1080x1920). Top floor lit, 5 panes, UPTIMEZ. Below it three rows of 4 dark windows (floors 4, 3, 2). Ground floor (1): a wide window left of the doors, entrance, UPTIMEZ plate, a wide window right, two narrow ones round the corner. Rope hangs at x 866 (between column 4 and the corner). Filipe is at about y 560-700. Ruby with microphone and a cameraman stand bottom left and cover the left part of the ground floor; Don's red convertible is bottom right. Filipe falls in an arc from the rope, leftwards, past Vale, onto the car's BONNET (x about 573, y about 1480).
Window boxes at 1080: columns x 210-338, 373-502, 538-668, 706-843; rows y 345-497 (floor 4), 565-718 (floor 3), 787-950 (floor 2); ground windows x 198-367 and 738-868, y 1095-1312.
Vale is at the moment drawn in column 3 of the lowest row. Zoom code: /home/claude/ag/heist/ep4/planai_v1.py (facade, zoom), stills code kadrai_v2.py, lib4.py.
Phone dead zones at 1080x1920: top y<190, caption y>1440, button column x>940 for y 760-1720.

## The arc now
1 We're Closed (finished, do not touch). 2 Guard This (working title): the politician Cain leaves the cash bag (green, sticker YES.) on a table in the empty UPTIMEZ office, the robot scans everybody "Zero results.", guards an empty table while Filipe steals the bag; Pam walks in; he leaves by the window. 3 One Sip: Pam wants one sip of coffee, the thief wants to get down, one rope tied to her desk joins them; she cuts it; he flies past Vale ("Obviously."), lands on Don's car behind Ruby who is live; detective: "Whose is this?". 4 Not Mine: everybody wants the money, nobody wants the question; Dad: "We're open."
Main documents (Projects tool, method project_read): claude/pinigu-vagyste-brief-v1.md (section "NAUJAS SIUŽETAS" at the top is the valid one), claude/e10-pity-concept-v1.md, claude/uptimez-eile-v1.md. Use project_search for more.

## People
Filipe (thief, white suit) | Pam (old, deadpan, purple cardigan, never gets to finish her coffee) | the robot | the Client (CEO) | Mike Cain (politician, half red half blue suit, WIG that jumps when he lies) | Suzan (his wife) | their son | Zoe (waitress, secretly his daughter: NOT shown in this arc) | the detective (Mr. Mustard: old man, flat cap, mustard jacket) | Mr. Vale (podcast, black coat, teal scarf, "Obviously.") | Dr. Otto (dentist, drill) | Ruby (reporter) | Don | Dad (club boss).
Secrets that must hold until the finale: nobody says "Dad"/"club" aloud, or whose money it is; Cain does not know Zoe is his daughter; nobody says a floor number (canon elsewhere says UPTIMEZ is the SIXTH floor and Cain the FIFTH; the finale "The Wrong Floor" depends on it; in the picture he is simply one floor below UPTIMEZ). Nobody is hurt.

## Style rules
Comedy by pictures first. Few words (about 2.5 words a second). Held poses and sudden changes. Code never bends a figure: new poses come from Gemini sheets Tomas makes himself (free for us): one example picture + one prompt, 16 poses in 4x4 on flat green #3C9657, no text. Fewer sheets is better. No Runway spending.

## Repos (read only, never commit, never push, never check out another branch)
/home/claude/ag/heist-wt (animator repo; sparse checkout) and /home/claude/uptimez (canon). Read files that are not checked out with:
git -c core.packedGitWindowSize=16m -c core.packedGitLimit=128m -c gc.auto=0 -C <repo> ls-tree -r --name-only origin/main   and   ... show origin/main:<path> > /your/folder/file
Python with cv2, numpy, cairo: run `. /tmp/cv/env.sh` first. Memory is tight: one heavy process at a time, no clones, no video rendering. Write only inside your own folder.
