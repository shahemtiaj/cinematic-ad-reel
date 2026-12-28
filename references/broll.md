# Footage, photos, screens, logos

## The literal test

For each shot write down the word being said and what a viewer must recognise. A clip passes only if somebody who sees it muted would name the topic.

Two that the client sent back:

| Word | Rejected | Accepted instead |
|---|---|---|
| Business | a man in a fruit shop | a presenter in front of charts at a whiteboard |
| Docker | a container port | a terminal running `docker build` on a real laptop |

Others that passed: a line of code moving on a screen for testing, a hooded person at a code screen for security, server racks for VPS, a rocket launch for deployment, a smiling student with headphones for live classes, hands on a laptop full of code for "build it yourself".

From the second ad: code screens for "AI driven cyber security", a focused analyst with a headset for "ethical hacking" (a hooded person means the attacker, not the student), a laptop with a teacher in a video call for "live online course", a phone with an API response for "API", a login that breaks for "SQL injection".

Metaphors are fine when everybody knows them (rocket for deployment). When in doubt, show the real tool on a real screen.

People in the clips should fit the audience. For a Bangladeshi course: South Asian students and offices first.

## Sources

- **Pexels** video and photos: free to use, no credit required. Find ids through its search pages or web search, then look at them with `python3 tools/stock.py work/s.jpg ids.txt` and choose with your eyes.
- Skip anything labelled or looking AI-generated (melted fingers, nonsense text on screens). The user wants real footage.
- No photos of public figures, no film stills, no other creators' videos.
- When a site asks for proof of being human, stop and use another source or ask the user to download. Do not try to get around it.
- Write down id, page and author for each clip in `clips/SOURCES.md`.

**Think of the caption while choosing.** It stands between y 650 and 1240 (or 286 and 800 when it hangs from the top), so the face, the screen or the hands must fit into the free part. Clips with the subject in the upper half are worth more. A subject in the middle can be moved: crop position in `prep/clips.py`, then `dy` in `foot()`.

Choose vertical, or horizontal 4K that survives a 9:16 crop. After the crop there should be at least 1000 px of height, better 1900.

## Preparing

`prep/clips.py`: name, file, start, length, crop centre, zoom, speed, look. Give every clip 0.5 s more than its shot. Speed 1.2 makes sleepy stock feel alive. Keep one shared look (`DARK`), adjust gamma per clip so neighbours match.

`prep/photos.py`: with a person set the flag to 1 to get depth.

Check each result in a preview at the start, the middle and the end of the shot. Look for the subject leaving the crop.

## Your own UI on a real screen

1. Find footage where the screen is plain and bright and at least three of its edges stay in frame. Green or white screens are ideal. A slow camera is easier than a static one with reflections.
2. Build the UI in `ui/screens.html` in the proportions of that screen, `python3 tools/shot.py ui/screens.html`. Few, big elements: it will be seen small, for two seconds.
   Helpers for `ui=`: `appear` rows one by one, `bubbles` a chat, `seq` whole pages after each other, `lines` a terminal that prints. `big=1.007` hides a bright rim of the old screen.
3. `prep/screen.py frames`, `track`, `comp`. Look at every check picture. If the track wobbles, tighten `spans` so they avoid fingers and rounded corners, or start from a frame (`i0`) where all edges are sharp.
4. In the scene use `<name>_c`. Pick the crop so the text on the screen is readable.

No real company's interface. An invented app in the client's colours is fine. Names in chats are invented first names.

## Logos

`python3 tools/logos.py openai claude gemini langchain mcp python docker` draws them from open icon packages, colour and white. White versions on dark footage and on the brand colour, colour versions on white. Do not recolour, stretch or animate parts of a logo.

The client's logo: from the website or the user's files, as PNG with transparency or SVG through `tools/shot.py`.
