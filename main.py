"""Seven-Day Desk-Break Plan.

Writes one short text to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR when set, otherwise /output): a day-by-day
seven-day desk-break plan for office workers, one routine per day
of five minutes or less, no equipment, with stretches, eye rest,
posture work and a breathing reset.
"""

import os

ENTRY_TEXT = """7-Day Desk-Break Plan, 5 min/day, no kit. Sit tall, feet flat; move gently; stop if it hurts.
Day 1 10:00 Neck/shoulders: ear-to-shoulder 20s/side; shoulder rolls 8+8; chin tucks 8x3s; gaze 20ft away 20s; 4 breaths in4/out6.
Day 2 13:30 Eyes/posture: gaze 20ft away 20s, blink 10x, x3; squeeze shoulder blades 8x5s; clasp hands behind back 20s; 4 breaths in4/out6.
Day 3 15:30 Back/hips: hold chair: small back bend 5x; seated figure-4 30s/side; march in place 60s; 4 breaths in4/out6.
Day 4 10:30 Wrists: prayer stretch 20s; reverse prayer 20s; wrist circles 8 each way; shake hands 10s; gaze far 20s; 4 breaths in4/out6.
Day 5 16:00 Legs: by chair: calf raises 12x; heel-toe rocks 10x; knee lifts 8/side; ankle circles 8/side; 4 breaths in4/out6.
Day 6 12:30 Spine: seated cat-cow 6x; seated twist 20s/side; side bend 15s/side; gaze far 20s; 4 breaths in4/out6.
Day 7 16:45 Reset: box breathing 4x (in4 hold4 out4 hold4); ear-to-shoulder 4/side; shrug-drop 6x; palms on eyes 20s; sit tall 30s.
"""


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    text = ENTRY_TEXT.strip() + "\n"
    assert 1 <= len(text) <= 1000, len(text)
    assert text.strip()
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
