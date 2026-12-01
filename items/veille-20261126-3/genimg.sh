#!/bin/bash
cd /home/runner/work/pixelfacts-agents/pixelfacts-agents/items/veille-20261126-3
P="3D glossy cartoon style, bright cyan blue yellow and pink colors, no text, no logo, no real person, no brand"
while IFS='|' read -r name seed prompt; do
  for try in 1 2 3 4 5 6 7 8; do
    curl -sL -m 120 -o img/$name.jpg "https://image.pollinations.ai/prompt/$(python3 -I -c 'import sys,urllib.parse;print(urllib.parse.quote(sys.argv[1]))' "$prompt, $P")?width=1080&height=1920&nologo=true&seed=$seed"
    if file img/$name.jpg | grep -q JPEG; then echo ok $name; sleep 46; break; else sleep 46; fi
  done
done <<'L'
a|51|colorful race track with glowing finish line in a bright sky, confetti, speed lines, cheerful game-night mood
b|52|cozy living room at night with a generic glowing handheld game console shape floating, soft lights, sofa, cheerful
c|53|giant calendar pages and clocks flying through a bright blue sky, time passing fast, cartoon
d|54|podium with golden silver bronze steps and sparkling stars, trophies, celebration confetti
e|55|cute cartoon rocket shooting up past a giant stack of cardboard boxes, bright sky, sales celebration
L
echo done
