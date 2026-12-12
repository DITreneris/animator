#!/usr/bin/env bash
# Rebuilds UptimeZ Inc. episodes (540x960 animatics, 30 fps, 15 s) from src/.
# Usage: ./build.sh pt43            one episode (15 s keys below)
#        ./build.sh s131a | s131b    Saved to Cloud A/B test (15 s, 540x960)
#        ./build.sh s136 | s136n     Saved to Cloud release, 1080x1920 (with / without the sniff tag)
#        ./build.sh dlx | dlx_tag    Downloads Expedition v10, 1080x1920, BT.709 (clean / with the promptanatomy.app card)
#        ./build.sh day1 | day1_thumb   How Sofía Survived Day One loop v3, 1080x1920, BT.709 / its cover
#        ./build.sh iwry | iwry_thumb   I Will Replace You animatic v3 (540x960) / its cover
#        ./build.sh iwry_anim           I Will Replace You full animation, release: 540 rough + 1080
#        ./build.sh xmas                Happy Compliance (Christmas special): mix, 540 + 1080, cover
#        ./build.sh tg                  Raises for Everyone (Thanksgiving) v2: mix, lip-sync, 540 + 1080, cover
#        ./build.sh tg_v1               the same, animation v1 (before the framing fixes)
#        ./build.sh mf                  Mandatory Fun: mix, lip-sync, 540 + 1080 (animation v2), cover
#        ./build.sh ss                  Secret Santa v2 (Don lip-synced): mix, lip-sync, 540 + 1080, cover
#        ./build.sh ss_v1               the same, animation v1 (Don's lines on his fixed face)
#        ./build.sh on                  Office Noir: The Secret of a Stolen Heart: timing + mix (jazz-noir cue) from the
#                                       kept takes, animatics, animation at 540 and native 1080, cover
#        ./build.sh xmas2               Happy Compliance v2 (Pam v4, curved tails, no cropped signs): 540 + 1080, cover v2
#        ./build.sh on2                 Office Noir 2: The Shadow of Fate (New Year special), motion test at 540 and the
#                                       release drawn natively at 1080 from the kept takes, cover
#        ./build.sh bc                  The Best Candidate, animation v3: timing + mix from the kept takes, the bubble
#                                       checks on the board and on every drawing, then 540x960 and the 1080 master
#        ./build.sh ob                  The Onboarding, animation ob_anim.V (v19): timing + mix (sparse vibes) from the kept takes,
#                                       the bubble, tail and badge checks, speech recognition on the final mix (needs
#                                       sherpa-onnx and Whisper base.en, see src/qa_ob_speech.py), 540x960 and the 1080 master
#        ./build.sh all             every episode
#        ./build.sh sheets          brand marks + character sheets
# Needs: python3 (pycairo, numpy, soundfile, kokoro-onnx), ffmpeg,
#        Kokoro model files in $KOKORO_DIR (default: src/models/), Lilita One + Inter fonts.
set -euo pipefail
cd "$(dirname "$0")"
ROOT=../..
HERE=$(pwd)
export KOKORO_DIR=${KOKORO_DIR:-$HERE/src/models}

# Hands canon copies must match uptimez/canon.lock (DITreneris/uptimez). Drift = edit in uptimez, then
# python3 ../tools/canon_sync.py --pull <uptimez checkout>. Plant: python3 ../tools/canon_sync.py --plant
python3 "$HERE/../tools/canon_sync.py"

# fonts used by the kit (installed per-user if missing)
for f in LilitaOne-Regular.ttf Inter-400.ttf Inter-700.ttf Inter-800.ttf PermanentMarker-Regular.ttf SpecialElite-Regular.ttf; do
  if [ -f "$ROOT/fonts/$f" ] && ! fc-list | grep -qi "${f%%[-.]*}"; then
    mkdir -p ~/.fonts && cp "$ROOT/fonts/$f" ~/.fonts/ && fc-cache -f >/dev/null
  fi
done

# audio chains: v04.3 is louder (compress + limit); earlier cuts use loudnorm
LOUD_OLD="loudnorm=I=-15:TP=-2:LRA=11"
LOUD_43="acompressor=threshold=-24dB:ratio=4:attack=4:release=80:makeup=2,volume=14dB,alimiter=limit=0.60:attack=1:release=50:level=false"

# key | sound script | mix name | output folder | output file | audio chain
EPISODES="
s3|sound.py|s3|storyboards|uptime_S3_check_downloads_storyboard.mp4|OLD
s1|sound.py|s1|storyboards|uptime_S1_saved_to_cloud_storyboard.mp4|OLD
s3b|sound2.py|s3b|storyboards|uptime_S3B_downloads_shadow_ending.mp4|OLD
s3c|sound2.py|s3c|storyboards|uptime_S3C_downloads_role_reversal.mp4|OLD
s1v2|sound2.py|s1v2|storyboards|uptime_S1v2_saved_to_cloud_search_history.mp4|OLD
pta|sound_pt.py|pta|prompt-telephone|uptime_PT_A_bold.mp4|OLD
ptb|sound_pt.py|pta|prompt-telephone|uptime_PT_B_bald.mp4|OLD
pt4|sound_pt4.py|pt4|prompt-telephone|uptime_PT_v04_1.mp4|OLD
pt42|sound_pt42.py|pt42|prompt-telephone|uptimez_PT_v04_2.mp4|OLD
pt43|sound_pt43.py|pt43|prompt-telephone|uptimez_PT_v04_3.mp4|43
s131a|sound_s131.py|s131|saved-to-cloud|uptimez_S131_saved_to_cloud_a.mp4|43
s131b|sound_s131.py|s131|saved-to-cloud|uptimez_S131_saved_to_cloud_b.mp4|43
"

build_one() {
  local line; line=$(echo "$EPISODES" | grep "^$1|") || { echo "unknown episode: $1"; exit 1; }
  IFS='|' read -r key snd mix dir out chain <<<"$line"
  local outdir=${OUT_DIR:-$HERE/$dir}; mkdir -p "$outdir"
  local af=$LOUD_OLD; [ "$chain" = 43 ] && af=$LOUD_43
  ( cd src
    python3 "$snd" "$mix"
    python3 engine.py "$key" | ffmpeg -y -v error \
      -f rawvideo -pix_fmt bgra -s 540x960 -r 30 -i - -i "${mix}_mix.wav" \
      -af "$af" -c:v libx264 -crf 20 -pix_fmt yuv420p -c:a aac -b:a 192k \
      -shortest -movflags +faststart "$outdir/$out.tmp.mp4"
    mv "$outdir/$out.tmp.mp4" "$outdir/$out" )
  echo "Wrote $outdir/$out"
}

# Saved to Cloud release: S1v3.2 audio -> spliced, rebalanced mix; drawn at 2x (needs Noto Color Emoji)
build_release() {
  local m=$1 out; out=${OUT_DIR:-$HERE/saved-to-cloud}; mkdir -p "$out"
  local name=uptimez_S136_saved_to_cloud_$([ "$m" = s136n ] && echo notag || echo tag)_1080.mp4
  ( cd src
    python3 sound_s131.py s131 && python3 sound_s132.py s132 && python3 sound_s136.py "$m"
    python3 engine_hd.py "$m" | ffmpeg -y -v error \
      -f rawvideo -pix_fmt bgra -s 1080x1920 -r 30 -i - -i "${m}_mix.wav" \
      -af "acompressor=threshold=-24dB:ratio=4:attack=4:release=80:makeup=2,volume=18.5dB,alimiter=limit=0.55:attack=1:release=50:level=false" \
      -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k \
      -shortest -movflags +faststart "$out/$name.tmp.mp4"
    mv "$out/$name.tmp.mp4" "$out/$name" )
  echo "Wrote $out/$name"
}

# Downloads Expedition: voice-first mix (sound_dlx.py), automatic layout checks, drawn at 2x
build_dlx() {
  local end=$1 out; out=${OUT_DIR:-$HERE/downloads-expedition}; mkdir -p "$out"
  local name=uptimez_DLX10_expedition${2:+_tag}_1080.mp4
  ( cd src
    python3 sound_dlx.py "$end"
    python3 qa_dlx.py "dlx_${end,,}"
    TAG=${2:+1} python3 engine_hd.py "dlx_${end,,}" | ffmpeg -y -v error \
      -f rawvideo -pix_fmt bgra -s 1080x1920 -r 30 -i - -i "dlx_${end,,}_mix.wav" \
      -af "acompressor=threshold=-24dB:ratio=3:attack=4:release=80:makeup=1,volume=17dB,alimiter=limit=0.6:attack=1:release=50:level=false" \
      -vf scale=out_color_matrix=bt709:out_range=tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv \
      -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 \
      -shortest -movflags +faststart "$out/$name.tmp.mp4"
    mv "$out/$name.tmp.mp4" "$out/$name" )
  echo "Wrote $out/$name"
}

# How Sofía Survived Day One: phoneme mouth shapes + looping mix (sound_day1_v4.py), drawn at 2x
build_day1() {
  local out=${OUT_DIR:-$HERE/sofia-day-one} name=uptimez_day1_loop_v3_1080.mp4; mkdir -p "$out"
  ( cd src
    python3 sound_day1_v4.py
    local I G
    I=$(ffmpeg -hide_banner -i day1_mix_v4.wav -af ebur128 -f null - 2>&1 | grep "I:" | tail -1 | awk '{print $2}')
    G=$(python3 -c "print(round(-15.3-($I),2))")
    python3 engine_hd.py day1_anim_v2 | ffmpeg -y -v error \
      -f rawvideo -pix_fmt bgra -s 1080x1920 -r 30 -i - -i day1_mix_v4.wav \
      -af "volume=${G}dB,alimiter=limit=0.5:attack=1:release=40:level=false" \
      -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv \
      -c:v libx264 -preset veryfast -crf 18 -c:a aac -b:a 192k -ar 48000 -t 25 \
      -movflags +faststart "$out/$name.tmp.mp4"
    mv "$out/$name.tmp.mp4" "$out/$name" )
  echo "Wrote $out/$name"
}

# I Will Replace You: storyboard v2 + voiced mix (robot B, de-essed whisper, Don's soft shout)
build_iwry() {
  local out=${OUT_DIR:-$HERE/i-will-replace-you} name=uptimez_iwry_animatic_v3.mp4; mkdir -p "$out"
  ( cd src
    ROBOT=B WHISPER=2 DONSHOUT=2 python3 sound_iwry.py mix
    local I G
    I=$(ffmpeg -hide_banner -i iwry_mix_B_w2_d2.wav -af ebur128 -f null - 2>&1 | grep "I:" | tail -1 | awk '{print $2}')
    G=$(python3 -c "print(round(-15.6-($I),2))")
    python3 engine_v.py iwry_sb_v2 | ffmpeg -y -v error \
      -f rawvideo -pix_fmt bgra -s 540x960 -r 30 -i - -i iwry_mix_B_w2_d2.wav \
      -af "volume=${G}dB,alimiter=limit=0.5:attack=1:release=40:level=false" \
      -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv \
      -c:v libx264 -preset veryfast -crf 18 -c:a aac -b:a 192k -ar 48000 -t 25 \
      -movflags +faststart "$out/$name.tmp.mp4"
    mv "$out/$name.tmp.mp4" "$out/$name" )
  echo "Wrote $out/$name"
}

build_iwry_release() {
  # Full animation (lip-sync, blinks, eased motion) at 540 (rough) and 1080 (release).
  local out=${OUT_DIR:-$HERE/i-will-replace-you}; mkdir -p "$out"
  ( cd src
    ROBOT=B WHISPER=2 DONSHOUT=2 LIPS=1 python3 sound_iwry.py mix
    python3 iwry_visemes.py
    local I G
    I=$(ffmpeg -hide_banner -i iwry_mix_B_w2_d2.wav -af ebur128 -f null - 2>&1 | grep "I:" | tail -1 | awk '{print $2}')
    G=$(python3 -c "print(round(-15.6-($I),2))")
    python3 engine_v.py iwry_anim | ffmpeg -y -v error \
      -f rawvideo -pix_fmt bgra -s 540x960 -r 30 -i - -i iwry_mix_B_w2_d2.wav \
      -af "volume=${G}dB,alimiter=limit=0.5:attack=1:release=40:level=false" \
      -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 \
      -c:a aac -b:a 192k -ar 48000 -t 25 -movflags +faststart "$out/uptimez_iwry_anim_v2.mp4.tmp.mp4"
    mv "$out/uptimez_iwry_anim_v2.mp4.tmp.mp4" "$out/uptimez_iwry_anim_v2.mp4"
    python3 engine_hd.py iwry_anim | ffmpeg -y -v error \
      -f rawvideo -pix_fmt bgra -s 1080x1920 -r 30 -i - -i iwry_mix_B_w2_d2.wav \
      -af "volume=${G}dB,alimiter=limit=0.5:attack=1:release=40:level=false" \
      -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 \
      -c:a aac -b:a 192k -ar 48000 -t 25 -movflags +faststart "$out/uptimez_iwry_anim_v2_1080.mp4.tmp.mp4"
    mv "$out/uptimez_iwry_anim_v2_1080.mp4.tmp.mp4" "$out/uptimez_iwry_anim_v2_1080.mp4" )
  echo "Wrote $out/uptimez_iwry_anim_v2.mp4 and $out/uptimez_iwry_anim_v2_1080.mp4"
}

build_xmas() {
  # Happy Compliance: mix (+ lip-sync data), then the full animation at 540 (rough) and 1080 (release), and the cover.
  local out=${OUT_DIR:-$HERE/happy-compliance}; mkdir -p "$out"
  ( cd src
    python3 sound_xmas.py mix
    python3 xmas_visemes.py
    local I G
    I=$(ffmpeg -hide_banner -i xmas_mix_v1.wav -af ebur128 -f null - 2>&1 | grep "I:" | tail -1 | awk '{print $2}')
    G=$(python3 -c "print(round(-15.6-($I),2))")
    for res in 540 1080; do
      local eng=engine_v.py size=540x960 name=uptimez_xmas_anim_v1.mp4
      [ $res = 1080 ] && eng=engine_hd.py size=1080x1920 name=uptimez_xmas_anim_v1_1080.mp4
      python3 $eng xmas_anim | ffmpeg -y -v error \
        -f rawvideo -pix_fmt bgra -s $size -r 30 -i - -i xmas_mix_v1.wav \
        -af "volume=${G}dB,alimiter=limit=0.5:attack=1:release=40:level=false" \
        -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 \
        -c:a aac -b:a 192k -ar 48000 -t 28.9 -movflags +faststart "$out/$name.tmp.mp4"
      mv "$out/$name.tmp.mp4" "$out/$name"
    done
    python3 thumb_xmas.py "$out/xmas_thumbnail.png" )
  echo "Wrote $out/uptimez_xmas_anim_v1.mp4, _1080.mp4 and the cover"
}

build_tg() {
  # Raises for Everyone: mix (+ lip-sync data), then the full animation at 540 (rough) and 1080 (release), and the cover.
  # $1 = v2 (default: tg_anim.py, the framing fixes) or v1 (tg_anim_v1.py, as first released).
  local v=${1:-v2} mod=tg_anim
  [ "$v" = v1 ] && mod=tg_anim_v1
  local out=${OUT_DIR:-$HERE/raises-for-everyone}; mkdir -p "$out"
  ( cd src
    python3 sound_tg.py mix
    python3 tg_visemes.py
    local I G
    I=$(ffmpeg -hide_banner -i tg_mix_v2.wav -af ebur128 -f null - 2>&1 | grep "I:" | tail -1 | awk '{print $2}')
    G=$(python3 -c "print(round(-15.6-($I),2))")
    for res in 540 1080; do
      local eng=engine_v.py size=540x960 name=uptimez_tg_anim_$v.mp4
      [ $res = 1080 ] && eng=engine_hd.py size=1080x1920 name=uptimez_tg_anim_${v}_1080.mp4
      python3 $eng $mod | ffmpeg -y -v error \
        -f rawvideo -pix_fmt bgra -s $size -r 30 -i - -i tg_mix_v2.wav \
        -af "volume=${G}dB,alimiter=limit=0.5:attack=1:release=40:level=false" \
        -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p \
        -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv \
        -c:v libx264 -preset veryfast -crf 18 -c:a aac -b:a 192k -ar 48000 -t 36.6 -movflags +faststart "$out/$name.tmp.mp4"
      mv "$out/$name.tmp.mp4" "$out/$name"
    done
    python3 thumb_tg.py "$out/tg_thumbnail.png" )
  echo "Wrote $out/uptimez_tg_anim_$v.mp4, _1080.mp4 and the cover"
}

build_mf() {
  # Mandatory Fun: mix (voices, jingle, effects) + lip-sync data, then animation v2 at 540 (rough) and 1080 (release),
  # and the cover.
  local out=${OUT_DIR:-$HERE/mandatory-fun}; mkdir -p "$out"
  ( cd src
    python3 sound_mf.py mix
    python3 mf_visemes.py
    local I G
    I=$(ffmpeg -hide_banner -i mf_mix_v1.wav -af ebur128 -f null - 2>&1 | grep "I:" | tail -1 | awk '{print $2}')
    G=$(python3 -c "print(round(-15.6-($I),2))")
    for res in 540 1080; do
      local eng=engine_v.py size=540x960 name=uptimez_mf_anim_v2.mp4
      [ $res = 1080 ] && eng=engine_hd.py size=1080x1920 name=uptimez_mf_anim_v2_1080.mp4
      python3 $eng mf_anim | ffmpeg -y -v error \
        -f rawvideo -pix_fmt bgra -s $size -r 30 -i - -i mf_mix_v1.wav \
        -af "volume=${G}dB,alimiter=limit=0.5:level=false" \
        -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p \
        -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv \
        -c:v libx264 -preset veryfast -crf 18 -c:a aac -b:a 192k -ar 48000 -shortest -movflags +faststart "$out/$name.tmp.mp4"
      mv "$out/$name.tmp.mp4" "$out/$name"
    done
    python3 thumb_mf.py "$out/mf_thumbnail.png" )
  echo "Wrote $out/uptimez_mf_anim_v2.mp4, _1080.mp4 and the cover"
}

build_on2() {
  # Office Noir 2: The Shadow of Fate (New Year special). The kept takes are in src/on2_voices/ (not re-recorded).
  # on2_motion.py: timing from the takes, the picture (the first Noir's look: LOOK3), the mix; "release" draws 1080.
  local out=${OUT_DIR:-$HERE/office-noir-2}; mkdir -p "$out"
  ( cd src
    python3 on2_motion.py A2
    python3 on2_motion.py A2 release
    python3 thumb_on2.py "$out/on2_cover_v3.png"
  )
}

build_on() {
  # Office Noir: The Secret of a Stolen Heart. The kept takes are in src/on_voices/ (sound_on.py takes / extra re-records
  # them; not needed to rebuild). on_anim.py: timing from the measured takes, the mix (jazz-noir cue, rain, effects) and
  # the two animatics; on_film.py: the animation at 540 and the release drawn natively at 1080 (stereo master, BT.709).
  local out=${OUT_DIR:-$HERE/office-noir}; mkdir -p "$out"
  ( cd src
    python3 on_anim.py F
    python3 on_film.py preview
    python3 on_film.py release
    python3 thumb_on.py "$out/on_cover_v3.png"                          # v3 (thumb_on_v2.py draws v2)
    mv on_animatic_voiced.mp4 on_animatic_silent.mp4 "$out/"
    mv on_film_preview.mp4 "$out/uptimez_on_anim.mp4"
    mv on_film_1080.mp4 "$out/uptimez_on_anim_1080.mp4"
    rm -f on_mix_master.wav )
  echo "Wrote $out/uptimez_on_anim.mp4, _1080.mp4, the animatics and the cover"
}

build_bc() {
  # The Best Candidate, animation v3. The kept takes are in src/bc_voices/ (sound_bc.py takes re-records them with
  # Kokoro; not needed to rebuild, though the model files must be present: sound_iwry.py loads them on import).
  # bc_anim.py: timing from the measured takes; sound_bc_mix.py: the mix and its
  # -14 LUFS master; qa_bc.py: the bubble rules on rendered pixels, first on the 64 board panels (with its self-test),
  # then on every drawing of the film. Either check failing stops the build before anything is rendered.
  local out=${OUT_DIR:-$HERE/the-best-candidate}; mkdir -p "$out"
  ( cd src
    python3 bc_anim.py timing >/dev/null
    python3 sound_bc_mix.py
    python3 bc_anim.py pushes >/dev/null
    python3 qa_bc.py
    python3 bc_anim.py qa all
    python3 bc_anim.py render bc_anim_silent.tmp.mp4 540
    # no -shortest: with AAC it drops the last video frames, and the last frame is the loop's join
    ffmpeg -y -v error -i bc_anim_silent.tmp.mp4 -i bc_mix_master.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k \
      -movflags +faststart "$out/uptimez_bc_anim_v3.tmp.mp4"
    mv "$out/uptimez_bc_anim_v3.tmp.mp4" "$out/uptimez_bc_anim_v3.mp4"
    # the master: the same drawings, drawn natively at 1080 x 1920 (bubble boxes are sized at 540 scale, so they match)
    BC_PRESET=medium BC_CRF=17 python3 bc_anim.py render bc_anim_silent.tmp.mp4 1080
    ffmpeg -y -v error -i bc_anim_silent.tmp.mp4 -i bc_mix_master.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k \
      -movflags +faststart "$out/uptimez_bc_anim_v3_1080.tmp.mp4"
    mv "$out/uptimez_bc_anim_v3_1080.tmp.mp4" "$out/uptimez_bc_anim_v3_1080.mp4"
    rm -f bc_anim_silent.tmp.mp4 bc_mix_master.wav )
  echo "Wrote $out/uptimez_bc_anim_v3.mp4 and _1080.mp4"
}

build_ob() {
  # The Onboarding. The version is ob_anim.py's V (v19 is the release): every file name below comes from it, so a
  # picture can never wear another version's name. The kept takes are in src/ob_voices/film_v10 (sound_ob.py records
  # them with Kokoro; not needed to rebuild, though the model files must be present: the sound modules load them on import).
  # qa_ob.py: bubbles, tails beside the mouth and name badges on rendered pixels, with its self-test; a miss stops the
  # build before anything is rendered (run directly: ob_anim.py imported twice moved the VISITOR sticker and passed v19).
  # ob_anim.py film: the mix at -14 LUFS and the 1080 master (not committed). The 540 preview is the same drawings and
  # the same mix. qa_ob_speech.py: every line, heard in the finished file.
  local out=${OUT_DIR:-$HERE/the-onboarding}; mkdir -p "$out"
  ( cd src
    local v; v=$(python3 -c 'import ob_anim; print(ob_anim.V)')
    python3 ob_anim.py timing >/dev/null
    python3 qa_ob.py
    python3 qa_ob_hands.py --plant >/dev/null   # the hand gate must still fail v19's four hands in 1.5
    python3 qa_ob_hands.py                      # one hand per wrist; a hand that shows shows its forearm
    ! python3 qa_ob_picture.py --plant >/dev/null   # the picture pass must still fail v19's hands
    python3 qa_ob_picture.py                    # every skin shape of a hand's size is a canon hand
    ! python3 qa_ob_frame.py --plant >/dev/null     # the frame gate must still fail Pam pushed out of 9.1
    python3 qa_ob_frame.py                      # nobody further out of the frame than in v19
    python3 qa_ob_hand_size.py plant >/dev/null # the size gate must still fail the 7 Dec 17:40 state (hands plan v2)
    python3 qa_ob_hand_size.py plant_card >/dev/null   # the held-thing check must still fail a card off the pads
    python3 qa_ob_hand_size.py plant_blind >/dev/null   # the held-thing check must still fail a card off the pads
    python3 qa_ob_hand_size.py check            # one hand size per person; pinch and phone sides; a held card at its pads
    python3 ob_anim.py film "$out/uptimez_ob_anim_${v}_1080.mp4"
    python3 ob_anim.py render ob_anim_silent.tmp.mp4 540
    # no -shortest: with AAC it drops the last video frames, and the last frame is the loop's join
    ffmpeg -y -v error -i ob_anim_silent.tmp.mp4 -i "ob_anim_mix_${v}.wav" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k \
      -movflags +faststart "$out/uptimez_ob_anim_${v}.tmp.mp4"
    mv "$out/uptimez_ob_anim_${v}.tmp.mp4" "$out/uptimez_ob_anim_${v}.mp4"
    rm -f ob_anim_silent.tmp.mp4
    python3 qa_ob_speech.py "$out/uptimez_ob_anim_${v}.mp4" "ob_anim_timing_${v}.json"
    echo "Wrote $out/uptimez_ob_anim_${v}.mp4 and _1080.mp4" )
}

build_xmas2() {
  # Happy Compliance v2: xmas_anim2.py wraps the approved v1 panels (Pam v4, curved tails, no cropped signs, the razor,
  # the badge); same mix and loudness chain as v1.
  local out=${OUT_DIR:-$HERE/happy-compliance}; mkdir -p "$out"
  ( cd src
    python3 sound_xmas.py mix
    python3 xmas_visemes.py
    for res in 540 1080; do
      local eng=engine_v.py size=540x960 name=uptimez_xmas_anim_v2.mp4
      [ $res = 1080 ] && eng=engine_hd.py size=1080x1920 name=uptimez_xmas_anim_v2_1080.mp4
      python3 $eng xmas_anim2 | ffmpeg -y -v error \
        -f rawvideo -pix_fmt bgra -s $size -r 30 -i - -i xmas_mix_v1.wav \
        -af "volume=0.9dB,alimiter=limit=0.5:attack=1:release=40:level=false" \
        -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 \
        -c:a aac -b:a 192k -ar 48000 -t 28.9 -movflags +faststart "$out/$name.tmp.mp4"
      mv "$out/$name.tmp.mp4" "$out/$name"
    done
    python3 thumb_xmas2.py "$out/xmas_thumbnail_v2.png" )
  echo "Wrote $out/uptimez_xmas_anim_v2.mp4, _1080.mp4 and cover v2"
}

build_ss() {
  # $1 = v2 (ss_anim.py) or v1 (ss_anim_v1.py). Secret Santa: mix (the kept takes in src/ss_takes/, jingle-bell bed, effects) + lip-sync data, then animation v1
  # at 540 (rough) and 1080 (release), and the cover. ss_takes.py re-records the takes (not needed to rebuild).
  local out=${OUT_DIR:-$HERE/secret-santa}; mkdir -p "$out"
  ( cd src
    python3 ss_sound.py
    python3 ss_visemes.py
    ffmpeg -y -v error -i ss_mix_v1.wav -af "volume=2.2dB,alimiter=limit=0.5:level=disabled" -c:a aac -b:a 192k ss_audio.tmp.m4a
    local mod=ss_anim; [ "$1" = v1 ] && mod=ss_anim_v1
    for res in 540 1080; do
      local eng=engine_v.py size=540x960 name=uptimez_ss_anim_$1.mp4 crf="-preset veryfast -crf 20"
      [ $res = 1080 ] && eng=engine_hd.py size=1080x1920 name=uptimez_ss_anim_$1_1080.mp4 crf="-preset medium -crf 18"
      python3 $eng $mod | ffmpeg -y -v error \
        -f rawvideo -pix_fmt bgra -s $size -r 30 -i - -i ss_audio.tmp.m4a -map 0:v -map 1:a \
        -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p \
        -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv \
        -c:v libx264 $crf -c:a copy -shortest -movflags +faststart "$out/$name.tmp.mp4"
      mv "$out/$name.tmp.mp4" "$out/$name"
    done
    rm -f ss_audio.tmp.m4a
    python3 thumb_ss.py "$out/ss_thumbnail.png" )
  echo "Wrote $out/uptimez_ss_anim_$1.mp4, _1080.mp4 and the cover"
}

build_xmas_final() {
  # Happy Compliance, the final (v11): xmas_anim11.py (background life: tree twinkle, bunting sway, pompom bob, Sofía's hair, robot blinks; Don and Pam breathe) over xmas_anim10.py (the bar rides Don and leaves for the door, HR scans Don, Pam winds up, round robot mouth, breathing) over xmas_anim9.py over xmas_anim8.py over v7/v6/v5/v4/v3 (each kept) over v2 (xmas_anim2.py). Sound: v2's mix
  # (sound_xmas.py mix -> xmas_mix_v1.wav), 0.8 s later, with the cold open's and the ending's effects
  # (sound_xmas8.py -> xmas_mix_v8.wav: v2's mix rebuilt without its off-screen THUD, with new beats cut in; BT.709 encoded through scale). -t, not -shortest: the last frame is the loop's join.
  local out=${OUT_DIR:-$HERE/happy-compliance}; mkdir -p "$out"
  ( cd src
    python3 sound_xmas.py mix
    python3 xmas_visemes.py
    python3 sound_xmas8.py
    python3 sound_xmas10.py
    local dur; dur=$(python3 -c "import xmas_anim11 as M; print(M.DURATION)")
    for res in 540 1080; do
      local eng=engine_v.py size=540x960 name=uptimez_xmas_anim_v11.mp4
      [ $res = 1080 ] && eng=engine_hd.py size=1080x1920 name=uptimez_xmas_anim_v11_1080.mp4
      python3 $eng xmas_anim11 | ffmpeg -y -v error \
        -f rawvideo -pix_fmt bgra -s $size -r 30 -i - -i xmas_mix_v10.wav \
        -af "volume=1.3dB,alimiter=limit=0.5:attack=1:release=40:level=false,lowpass=f=16000" \
        -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p \
        -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv \
        -c:v libx264 -preset veryfast -crf 18 \
        -c:a aac -b:a 256k -ar 48000 -t "$dur" -movflags +faststart "$out/$name.tmp.mp4"
      mv "$out/$name.tmp.mp4" "$out/$name"
    done )
  echo "Wrote $out/uptimez_xmas_anim_v11.mp4 and _1080.mp4"
}

case "${1:-}" in
  ss)         build_ss v2 ;;
  ss_v1)      build_ss v1 ;;
  tg)         build_tg v2 ;;
  tg_v1)      build_tg v1 ;;
  mf)         build_mf ;;
  xmas)       build_xmas ;;
  xmas2)      build_xmas2 ;;
  xmas_final) build_xmas_final ;;
  bc)         build_bc ;;
  ob)         build_ob ;;
  on)         build_on ;;
  on2)        build_on2 ;;
  iwry)       build_iwry ;;
  iwry_anim)  build_iwry_release ;;
  iwry_thumb) ( cd src && python3 thumb_iwry.py "${OUT_DIR:-$HERE/i-will-replace-you}/iwry_thumbnail.png" ) ;;
  day1)       build_day1 ;;
  day1_thumb) ( cd src && python3 thumb_day1.py "${OUT_DIR:-$HERE/sofia-day-one}/day1_thumbnail.png" ) ;;
  dlx)     build_dlx B ;;
  dlx_tag) build_dlx B tag ;;
  s136|s136n) build_release "$1" ;;
  all)    for k in $(echo "$EPISODES" | cut -d'|' -f1); do build_one "$k"; done ;;
  sheets) ( cd src && python3 brand.py && python3 charsheets.py ) ;;
  "")     sed -n 2,6p "$0" ;;
  *)      build_one "$1" ;;
esac
