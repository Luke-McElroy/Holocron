# Skill image prompts

Reference prompts for the 16-bit skill images in `assets/skills/`, displayed in the README skills table. Use this file to regenerate or revise an image and keep the set consistent.

## Generation record

- Tool. Google Gemini image generation, Nano Banana 3, as reported by the person who generated the images.
- Date. 20 December 2026.
- Source files. Eleven 1024x1024 JPEGs downloaded to `~/Downloads` as `Gemini_Generated_Image.jpeg` and `Gemini_Generated_Image(1).jpeg` through `Gemini_Generated_Image(10).jpeg`, in prompt order.
- Processing. Each JPEG was resized to 512x512 and converted to WebP at quality 85. Outputs are `assets/skills/<skill-id>.webp`.
- Swap correction. The last two downloads were swapped relative to prompt order. File `(9)` shows the bear trap for `never-again`, and file `(10)` shows the quill and scroll for `docs-without-slop`. The mapping table below records the corrected assignment.

## Shared style suffix

Append this block to every subject prompt when regenerating.

```
16-bit pixel art sprite, SNES-era JRPG item icon, chunky visible pixels, limited palette of deep navy, holocron blue, amber, mint green, and warm cream, solid very dark navy background, single centered subject filling 70 percent of the frame, crisp silhouette readable at thumbnail size, no text, no letters, no numbers, no watermark, no photorealism, no 3D render, no smooth gradients
```

Negative prompt, where the tool supports one.

```
text, letters, words, typography, watermark, signature, photorealistic, 3D render, blurry, gradient, cluttered background, multiple objects
```

## File mapping

| # | Skill | Download source | Output |
| --- | --- | --- | --- |
| 1 | git-archaeologist | Gemini_Generated_Image.jpeg | assets/skills/git-archaeologist.webp |
| 2 | fork-in-the-road | Gemini_Generated_Image(1).jpeg | assets/skills/fork-in-the-road.webp |
| 3 | trust-no-one | Gemini_Generated_Image(2).jpeg | assets/skills/trust-no-one.webp |
| 4 | ducktective | Gemini_Generated_Image(3).jpeg | assets/skills/ducktective.webp |
| 5 | show-me-the-receipts | Gemini_Generated_Image(4).jpeg | assets/skills/show-me-the-receipts.webp |
| 6 | test-drive | Gemini_Generated_Image(5).jpeg | assets/skills/test-drive.webp |
| 7 | you-shall-not-merge | Gemini_Generated_Image(6).jpeg | assets/skills/you-shall-not-merge.webp |
| 8 | less-spaghetti | Gemini_Generated_Image(7).jpeg | assets/skills/less-spaghetti.webp |
| 9 | zoom-out | Gemini_Generated_Image(8).jpeg | assets/skills/zoom-out.webp |
| 10 | docs-without-slop | Gemini_Generated_Image(10).jpeg | assets/skills/docs-without-slop.webp |
| 11 | never-again | Gemini_Generated_Image(9).jpeg | assets/skills/never-again.webp |

Rows 10 and 11 are swapped in download order, so download `(10)` feeds row 10 and download `(9)` feeds row 11.

## Prompts

### 1. git-archaeologist

```
A tiny pixel archaeologist in a hooded cloak and glasses kneeling in layered dirt strata, brushing dust off a glowing blue cube half buried in the ground, cracked ancient scrolls and stone tablets leaning nearby, small dust puffs, warm lantern light
```

### 2. fork-in-the-road

```
A weathered wooden signpost at a fork in a dirt road, two blank arrow boards pointing left and right with no writing on them, the left road leading to a small pixel castle and the right road to a cave, a tiny hooded traveler standing at the crossroads looking back and forth, glowing blue crystals marking both paths
```

### 3. trust-no-one

```
A heavy fortified castle gate with a huge padlock and crossed chains barring the entrance, a glowing blue cube protected behind the gate, a suspicious hooded stranger standing outside the gate with empty open hands, a row of torches marking the boundary line, shadows with pairs of watchful eyes in the dark beyond
```

### 4. ducktective

```
A yellow rubber duck wearing a brown detective fedora, holding a magnifying glass up to a cracked pixel beetle bug with red error cracks, a desk lamp shining on the scene, small evidence marker flags stuck in the ground beside the bug, stern determined expression
```

### 5. show-me-the-receipts

```
A chunky pixel cash register printing one very long curling paper receipt covered in green checkmark symbols and tally marks with no words, a large green wax seal stamp pressed onto the receipt, a neat stack of printed receipts beside the register, coins and a glowing blue cube on the counter
```

### 6. test-drive

```
A small pixel race car with a steering wheel driving a looped test track, checkered checkpoint flags on posts along the track, orange traffic cones marking the course, motion dust puffs behind the wheels, a finish arch overhead, speed lines showing the car in motion
```

### 7. you-shall-not-merge

```
A tall robed wizard with a wide brimmed hat raising a glowing staff, standing on a stone bridge that blocks a highway where two lanes merge into one, a red glowing barrier stretched across the merge point, the wizard's other hand raised in a firm stop gesture, dramatic stance
```

### 8. less-spaghetti

```
A pixel bowl of spaghetti tangled into a chaotic noodle nest on one side, a fork lifting a single clean straight strand up out of the tangle, a neat bundle of perfectly parallel straight noodles tied with a band on the other side of the bowl, steam curls rising
```

### 9. zoom-out

```
A tiny pixel traveler stepping back onto a hilltop looking out at a vast valley, a huge unfolded pixel map spread across the landscape below with a sprawling castle town and winding rivers, a brass telescope on a tripod beside the traveler aimed at the distant landscape, wide sense of scale
```

### 10. docs-without-slop

```
A feather quill pen writing neat straight lines on an open parchment scroll, gray scribble blob creatures fleeing off the edge of the page, an eraser sweeping away fuzzy gray smudge marks, inkpot beside the scroll, clean crisp page with sparkle accents where the writing is clean
```

### 11. never-again

```
A chunky pixel bear trap snapped permanently shut and held closed by a heavy chain and a new padlock, a white bandage wrapped around the trap's metal jaw, a small crossed-out circular arrow symbol carved on a wooden sign beside it, one snapped broken loop link on the ground
```

## Regeneration notes

- Generate square images, one at a time, and append the shared style suffix each time.
- Use `ducktective` as the style reference for the set if the tool supports style references.
- Describe characters generically. Named copyrighted characters get refused or mangled.
- Keep text out of the image. The skill ID sits under the image in the README.
- Resize outputs to 512x512 WebP before committing, and keep them under `assets/skills/`, which `.gitignore` whitelists for README images.

Known issues in the current set:

- The `docs-without-slop` scroll carries gibberish placeholder text. It reads as scribble lines at the 120px display size in the README table. Regenerate with blank parchment and no writing if a clean full-size image matters.
- Most images include a glowing blue cube that was not in the prompts. Gemini added it across the set. It matches the Holocron theme, so the current images keep it.
