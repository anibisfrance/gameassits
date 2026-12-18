# Ghost Lap Graffiti

Pack 001 browser prototype built from the uploaded specification. It is a touch-friendly async ghost-racing slice with neon dusk visuals, segment gates, boost, spray tagging, lap progression, and generated audio hooks.

## Run
Serve this folder over HTTP so audio loads: `python3 -m http.server 8080`.

## Assets
PNG character/environment/prop source art is still to be generated and imported for the production pass. The playable slice uses code-rendered placeholders so mechanics can be tested immediately.

## QA
- Keyboard: arrows/A-D, Space boost, Enter spray.
- Touch: on-screen controls and drag steering.
- Audio: `audio/boost.wav`, `audio/spray.wav`, `audio/win.wav`.
