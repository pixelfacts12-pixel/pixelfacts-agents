#!/bin/bash
cd "$(dirname "$0")"
P="3D glossy cartoon style, bright cyan blue yellow and pink colors, no text, no logo, no real person"
while IFS='|' read -r name seed prompt; do
  for try in 1 2 3 4; do
    curl -sL -m 120 -o img/$name.jpg "https://image.pollinations.ai/prompt/$(python3 -I -c 'import sys,urllib.parse;print(urllib.parse.quote(sys.argv[1]))' "$prompt, $P")?width=1080&height=1920&nologo=true&seed=$seed"
    if file img/$name.jpg | grep -q JPEG; then echo ok $name; sleep 20; break; else sleep 20; fi
  done
done <<'L'
a|61|two glowing colorful race tracks side by side with a checkered finish line, speed lines, bright arena, confetti
b|62|giant golden stopwatch with sparkles floating over a calendar of colorful cubes, bright sky
c|63|glowing trophy on a podium with fireworks, a shining number one, cheerful bright background
d|64|big red and blue balloons banner and a huge shining one million coin pile, celebration, bright
e|65|friendly sky with fluffy clouds and floating colorful cubes, cheerful, soft sunset
L
echo done
