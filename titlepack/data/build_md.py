import json, posts
DRIVE = dict(A="1sDDfuTX6WoW7YAhaIeNCunnklGixCqAD",B="1xZ2TFOLSQjq5S8bIaMCxM4FXmdCvPI5H",C="1GPc54Fdye63xYi3fXoq9pzQhSbcbWJ-P",
  D="1fXYZWtGEt-KH9DJeK88qAx74YbF-WNkX",E="1x6qRQ4JoS2wHvk0KwNJxTasXeUnoerFn",F="1RMtzZg36xSRGH2G8jQJmc_7uTPCFMdcr",G="1y6eSAGYg65CcgptE3FjSYJZtdbZrfEXH")
VOICE = dict(PAUSE="Silence",WHISPER="Whisper",LOW="Low + slow",NORMAL="Normal",HIGH="GO HIGH / big energy",BREAK="Let it soften / crack")
FXNAME = dict(slam="Word Slam (title pack)",fly="Flying Words (title pack)",bulb="Lightbulb Pop (title pack)",wall="Headline Wall (text behind you)",cta="CTA sticker",reveal="Reveal",spot="Spotlight")
# Effect menus: team pick first, then alternates from the Editing Prompt Library (section numbers)
MENU = {
 "A":["⭐ Lightbulb Pop on rule 3 + numbers fly past (title pack)","Room changes mid-sentence: bedroom wipes to a sunlit Scandinavian loft on 'By March' (lib 1.3 wipe + 1.2)","Journal page turn transition between rules (lib 5 page turn)","Highlighter swipe behind 'proof', 'her', 'come back' (lib 3.6)","Time-lapse light: window goes night → morning on 'She gets up' (lib 1.6 / 1.3 time-lapse)","Doodle arrows + underline drawn on the journal page (lib 4.1)"],
 "B":["⭐ ONE Word Slam on 'I want you to watch.' then raw (title pack)","Spotlight: room dims warm on 'Burying my sister' (effects library)","Freeze frame + keep you in colour on 'Not a victim' (lib 6 freeze)","Slow push-in across the whole talk (lib 6 slow push-in)","Karaoke highlight captions, active word blush (lib 3.6)","Dust-dissolve exit on the last caption (lib 3.7)"],
 "C":["⭐ Flying Words: 2027 + each habit number fly past and slam (title pack)","Whip pan between every habit clip (lib 5 whip pan)","Split-screen: habit B-roll left, you counting right (lib 6 split-screen)","Checklist overlay ticking 1-7 (lib 8 checklist)","Speed ramp on the gym rep (lib 6 speed ramp)","Clones: three of you each doing a habit in one frame (lib 7 clones, needs clean plate)"],
 "D":["⭐ Headline Wall 'LAUGHED' behind you, struck through on 'pay for them' (lib 2.1 + 3.6)","Photo held to lens → zoom-through into today (lib 5 zoom-through)","Drawn-on crown appears on your head on 'makes me, me' (lib 4.9)","Stretch caption on 'STOP' (lib 3.6 stretch)","Hand-cover transition: your hand covers the lens on 'hiding' and reveals you smiling (lib 5 hand-cover)","Glass Type: frosted-glass 'HIDING' melts away (effects library)"],
 "E":["⭐ Walk-through wipe into the window chair (already planned)","Style = meaning: 'ugly' tiny, 'comeback' in gold (lib 3.1)","Scroll feed floating behind you as a 3D UI screen (lib 7 screen-in-the-room)","Paper tear from bed scene to chair scene (lib 5 paper tear)","Light sweep across the gold 'comeback' (lib 3.6 light sweep)","Counter: 22 → 34 numbers rolling (lib 8 animated stat)"],
 "F":["⭐ Pull Back Reveal from two hands to you alone + typewriter captions","Couch Wall: wall behind you fills with photos of you and Isabelle (effects library, confirm photos)","Sketch-to-real: a pencil drawing of two hands becomes the real shot (lib 4.4)","Doodle hearts and a drawn crown on 'Titi' (lib 4.1/4.9, kept small)","Warm light leak transition (lib 5 light leak)","Pastel dreamy grade with gentle halation (lib 9)"],
 "G":["⭐ Spotlight: dim warm on the NO, warm bloom + JUMP on 'I WON'","Record-scratch freeze on 'NO' with the frame desaturating except you (lib 6 freeze + 10)","Shatter: the 'NO' frame shatters like glass into the win (lib 7 shatter)","Stamp effect: 'DENIED' stamp, later 'APPROVED' stamp (lib 8 motion graphics)","Speed ramp into the jump, 20% at the peak (lib 6 speed ramp)","Particle burst of gold dust on 'WON' (lib 7 particle burst)"],
}
HIGGS = {
 "A":"Base frame: your bed + journal. WHO: your saved character. WHERE: your real bedroom image. WHAT STAYS: you, outfit, journal, framing. WHAT CHANGES: on the slam, a soft dust burst off the pages and the window light flares warm for 6 frames. LOOK: warm natural, real camera. DON'T: no new objects, no face change, no cold tones.",
 "B":"Not recommended: this formula wins because it is raw. No Higgsfield on B.",
 "C":"Cold-open coffee hang (only if the real 240fps take doesn't freeze well): WHO: none (objects only). WHERE: your kitchen counter frame. WHAT STAYS: mug, journal, counter, light. WHAT CHANGES: coffee lifts out of the mug and hangs mid-air 8 frames as the journal lands. LOOK: real slow motion. DON'T: no CGI-looking liquid, no extra props.",
 "D":"Zoom-through option: WHO: your saved character. WHERE: base frame = old photo held at the lens. WHAT STAYS: your face today, your top, the wall. WHAT CHANGES: camera pushes into the photo and comes out on you today, one continuous move. LOOK: warm, real. DON'T: don't alter the old photo's face.",
 "E":"Not needed: the walk-through is a real move. Optional 5-sec test: pages rippling higher on the cold open.",
 "F":"Pull-back reveal (if the real move isn't smooth): WHO: your saved character. WHERE: your couch image. WHAT STAYS: you, sweater, lamp, couch. WHAT CHANGES: start tight on two hands, slow drone-style pull back to a medium shot of you alone. LOOK: soft warm lamplight. DON'T: never generate Isabelle's face; hands only.",
 "G":"I WON jump bloom: WHO: your saved character. WHERE: your plain wall image. WHAT STAYS: you, outfit, the jump itself (your real footage). WHAT CHANGES: warm light floods the room from the left as you land, faint gold dust in the air. LOOK: warm cinematic. DON'T: no cold blue, no fake background.",
}
def md(p):
    k=p["key"]; L=[]
    L.append(f'<callout icon="🎬" color="pink_bg">\n<b>EDIT PACK v2 (Nov 27): everything for this Reel in one place.</b> Example video, what to say and HOW to say it, every move, effects menu, music, sound effects, B-roll, Higgsfield prompts, and the exact message to send your team after filming.\n</callout>')
    L.append("## ▶ Example video (watch first)")
    L.append(f'<video source="https://drive.google.com/file/d/{DRIVE[k]}/preview">Storyboard example: the stand-in shows every beat, your voice level, and what to do. The title styles are the real ones the team will use.</video>')
    L.append("This is a storyboard made by the team (free). If you want a realistic AI version of you acting it out, add Higgsfield credits and run the prompt in the Higgsfield section below.")
    L.append(f"**Formula:** {p['formula']}  \n**Signature move:** {p['signature']}  \n**Cold open (film first):** {p['cold_open']}")
    L.append(f"**Wear:** {p['wear']}  \n**Where:** {p['where']}")
    L.append("## 🎙 Voice + body map (say this, HOW, do this)")
    L.append('<table header-row="true">\n<tr><td>Time</td><td>Say</td><td>Voice</td><td>Do</td><td>Edit / effect</td><td>Sound</td></tr>')
    for (t,d,line,v,body,fx,sfx) in p["beats"]:
        fxs = "" if not fx else FXNAME.get(fx.split(":")[0],fx) + (": " + fx.split(":",1)[1].split("|")[0] if ":" in fx else "")
        esc=lambda s:s.replace("<","&lt;").replace(">","&gt;")
        L.append(f"<tr><td>{t:.1f}-{t+d:.1f}s</td><td>{esc(line)}</td><td>{VOICE[v]}</td><td>{esc(body)}</td><td>{esc(fxs)}</td><td>{esc(sfx)}</td></tr>")
    L.append("</table>")
    L.append("## ✨ Effects menu (team pick ⭐ + options from your Editing Prompt Library)")
    L += [f"- {m}" for m in MENU[k]]
    L.append("Say \"go with yours\" or name any option. Rotation rule: no look repeats from the last 3 Reels.")
    L.append(f"## 🎨 Look\n{p['look']}. Captions never red or orange; inside the safe zone (top 250 px, bottom 420 px clear).")
    L.append(f"## 🎵 Music match\n{p['music']} The editor picks the exact trending sound in Instagram Edits on posting day (trending audio changes daily), matched to this BPM and mood.")
    L.append("## 🎞 B-roll to grab while you film")
    L += [f"- {b}" for b in p["broll"]]
    L.append(f"## 📣 CTA (said AND shown)\n- **Say:** \"{p['cta_verbal']}\"\n- **Show:** {p['cta_visual']}\n- **Keyword:** {p['cta_word']}")
    L.append(f"## 🤖 Higgsfield prompt (add credits when ready; 5-second test first)\n{HIGGS[k]}")
    url = f"https://app.notion.com/p/{p['page']}" if p['page'] else "(this page)"
    L.append("## 📤 After filming: paste this to your team")
    L.append("```\ncreator-os edit: " + p['title'] + "\nPage: " + url + "\nFootage: [attach clips]  ·  Reference: example video on the page\nCold open: as written on the page  ·  Effects: " + MENU[k][0].replace('⭐ ','') + "\nRun Edit Pack v2 exactly: voice map timings, title-pack styles (Remotion), SFX map, music match.\nTools cleared: DaVinci, CapCut, Eddie AI, Higgsfield (credits added).\nCut every repeat and gap over 0.15 s, voice -14 LUFS even. Run /edit-qa before I see it.\n```")
    L.append("## ✅ Before it reaches you\n/edit-qa by Sterling on the exported file: hook inside 1 s, no keyword-rule words, no halo/grey edge, no cold look, no sad piano, no red/orange captions, voice even start to finish, CTA visible AND spoken.")
    return "\n".join(L)
out={p["key"]:md(p) for p in posts.POSTS}
json.dump(out,open("packs.json","w"))
print({k:len(v) for k,v in out.items()})
