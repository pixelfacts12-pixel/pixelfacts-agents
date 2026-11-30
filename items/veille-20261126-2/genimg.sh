#!/bin/bash
cd /home/runner/work/pixelfacts-agents/pixelfacts-agents/items/veille-20261126-2
P="3D glossy cartoon style, bright cyan blue yellow and pink colors, no text, no logo, no real person, no brand"
while IFS='|' read -r name seed prompt; do
  for try in 1 2 3 4 5 6; do
    curl -sL -m 120 -o img/$name.jpg "https://image.pollinations.ai/prompt/$(python3 -I -c 'import sys,urllib.parse;print(urllib.parse.quote(sys.argv[1]))' "$prompt, $P")?width=1080&height=1920&nologo=true&seed=$seed"
    if file img/$name.jpg | grep -q JPEG; then echo ok $name; sleep 8; break; else sleep 20; fi
  done
done <<'L'
a|41|cute cartoon robot-like glowing machines drifting over a snowy futuristic landscape, aurora sky, sci-fi adventure
b|42|giant glowing stacked colorful cubes forming an ascending staircase to the sky, celebration confetti
c|43|snowy frozen trail winding through icy mountains with sparkling crystals, bright blue and pink sunset
d|44|futuristic city skyline with rising bar towers made of glowing blocks, sunrise, optimistic
e|45|cartoon rocket ship launching from a colorful planet surface with sparkles and stars
L
echo done
