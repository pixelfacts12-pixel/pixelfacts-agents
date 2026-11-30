#!/bin/bash
cd /home/runner/work/pixelfacts-agents/pixelfacts-agents/items/veille-20261126-1
P="3D glossy cartoon style, bright cyan blue yellow and pink colors, no text, no logo, no real person, no brand"
while IFS='|' read -r name seed prompt; do
  for try in 1 2 3 4 5 6; do
    curl -sL -m 120 -o img/$name.jpg "https://image.pollinations.ai/prompt/$(python3 -I -c 'import sys,urllib.parse;print(urllib.parse.quote(sys.argv[1]))' "$prompt, $P")?width=1080&height=1920&nologo=true&seed=$seed"
    if file img/$name.jpg | grep -q JPEG; then echo ok $name; sleep 8; break; else sleep 20; fi
  done
done <<'L'
a|31|cartoon explorer path through a glowing pixel forest with a treasure chest and a tiny sword and shield icons, golden hour, adventure map
b|32|retro 8-bit pixel art style old game cartridge-shaped grey box floating, sparkles, nostalgic sunset sky, no logo
c|33|cute cartoon slime monsters and a small knight silhouette parade on rolling green hills, bright sunny fantasy
d|34|giant golden trophy surrounded by confetti and glowing hundred counter style stacks of colorful boxes, celebration
e|35|castle on a hill under a starry night sky with a long path of lanterns going to the horizon, cozy nostalgic
L
echo done
