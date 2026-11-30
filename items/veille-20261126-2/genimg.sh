#!/bin/bash
cd /home/runner/work/pixelfacts-agents/pixelfacts-agents/items/veille-20261126-2
P="3D glossy cartoon style, bright cyan blue yellow and pink colors, no text, no logo, no real person, no brand"
while IFS='|' read -r name seed prompt; do
  for try in 1 2 3 4 5 6; do
    curl -sL -m 120 -o img/$name.jpg "https://image.pollinations.ai/prompt/$(python3 -I -c 'import sys,urllib.parse;print(urllib.parse.quote(sys.argv[1]))' "$prompt, $P")?width=1080&height=1920&nologo=true&seed=$seed"
    if file img/$name.jpg | grep -q JPEG; then echo ok $name; sleep 8; break; else sleep 20; fi
  done
done <<'L'
a|41|glowing futuristic cartoon rocket-powered city skyline at dusk with floating supply crates and a big glowing number stack, sci-fi adventure
b|42|snowy mountain pass with a cute cartoon robot scout walking a trail, frozen blue ice crystals, winter
c|43|cartoon sales chart style: colorful tall bars of boxes growing upwards like skyscrapers, confetti, cheerful
d|44|cute friendly cartoon robots celebrating with confetti under a big golden number sign without text, bright
e|45|calendar pages flying through a bright sky, autumn leaves and snowflakes, time passing, cartoon
L
echo done

