#!/bin/bash
cd /home/runner/work/pixelfacts-agents/pixelfacts-agents/items/veille-20261126-4
P="3D glossy cartoon style, bright cyan blue yellow and pink colors, no text, no logo, no real person, no brand"
while IFS='|' read -r name seed prompt; do
  for try in 1 2 3 4 5 6; do
    curl -sL -m 120 -o img/$name.jpg "https://image.pollinations.ai/prompt/$(python3 -I -c 'import sys,urllib.parse;print(urllib.parse.quote(sys.argv[1]))' "$prompt, $P")?width=1080&height=1920&nologo=true&seed=$seed"
    if file img/$name.jpg | grep -q JPEG; then echo ok $name; sleep 8; break; else sleep 20; fi
  done
done <<'L'
a|51|colorful cartoon physics playground with bouncy wooden mannequins tumbling softly on trampolines and soft foam blocks, playful, bright sky
b|52|calendar pages and a glowing pumpkin autumn scene turning into winter, cartoon, time passing, bright
c|53|huge crowd of tiny cheerful cartoon cubes gathered in a giant bright arena, aerial view, confetti
d|54|giant glowing cartoon heart and star icons floating over a sky blue gradient with sparkles
e|55|cartoon thumbs up balloons floating in a bright sunny sky, celebration, confetti
L
echo done

