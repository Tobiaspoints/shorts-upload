# Rebrand and upload steps (Studio, on Johnathan's MacBook Air only)
Channel id UCXg6WSBGWayxHwFJDFyGhYQ, currently "Still Unexplained" @StillUnexplained-e6w. CHECK the channel id before every change; the same login also holds Milo's What Ifs.
Raw base: https://raw.githubusercontent.com/Tobiaspoints/shorts-upload/claude/project-thread-u03qys/btw/night/out/
Texts: btw/night/metadata.md (same branch).

1. Customisation > Profile: name, handle (first free one listed), description, picture (profile-picture.png), banner (banner.png). Publish. Reload the public page to confirm it saved; an earlier rename on the other channel silently did not.
2. Settings > Upload defaults: category Education.
3. Upload the long video. It is stored in two parts to stay under GitHub's file limit: fetch night.mp4.part0 and night.mp4.part1, then `new File([a,b],'night.mp4',{type:'video/mp4'})`. Final size must be 147092339 bytes. Set title, description, tags, thumbnail (video-1-thumbnail.png), not made for kids, language English (UK). In Altered content choose No (it is a cartoon, nothing realistic). Publish public straight away once checks finish. It is 8:19 long, so chapters come from the description.
4. Upload the 5 Shorts (s_<name>.mp4), related video = the long one, scheduled one a day at 17:00 UK: toly 28 Dec, strangers 29 Dec, fleas 30 Dec, nightmare 31 Dec, curfew 1 Jan.
5. Do not delete or hide the old mystery Shorts unless Johnathan has said yes in the project.
6. Never edit or touch the Milo's What Ifs channel.
engine/upload.js is the earlier upload script to adapt; run it inline in each call (eval and localStorage code are blocked). Wait for "Checks complete" before leaving the page.
