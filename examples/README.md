# Synthetic demos

These examples were written for the Community Edition. They are hypothetical briefs and expected text outcomes, not model-generated video, external reviews or benchmark measurements.

## Bronze key · continuous live-action scene

Brief: an eight-second continuous shot of a courier dropping a bronze key in a puddle, noticing its reflection, and retrieving it. Image 1 is the key shape. No dialogue or cuts.

Example prompt:

> One continuous eight-second shot on a quiet wet sidewalk at dusk. Frame the courier at waist level as a bronze key slips from their gloved hand and falls into a shallow puddle. The camera tilts down with the key, following the ripples as the courier crouches and notices the brass reflection. Hold the hand entering the water; it retrieves the same key. Finish with water dripping from the key held above the puddle. Image 1 defines the key silhouette only. Muted street light, readable reflections, consistent gloves. No cuts or spoken dialogue.

## Lost kite · three-shot animation

A child chases a red kite across a grassy slope. Total 12 seconds.
- 0–4s: wide shot; child runs uphill, kite drifts left.
- 4–8s: mid shot; string catches on a low branch, child stops and reaches.
- 8–12s: low angle; child releases the string from the branch and smiles as the kite rises again, still moving left.

The character and kite remain the same; the cuts do not reverse travel direction.

## Correction · reference role mix-up

The sample prompt uses image 1 for the cyclist's clothes and image 2 for the alley geometry, but a prior output swapped them. Change only the reference-role sentence; do not rewrite the action, location, wardrobe, or ending unless the user requests it.

## Manual evaluation cases

- Model name in a comparison is not the selected model.
- User correction of one prop leaves all other scene requirements intact.
- A request for one continuous shot should not add cuts.
- A missing image cannot be described as inspected.
- Exact dialogue in either Russian or English is preserved.
- A filmmaker can choose a model-neutral draft instead of an invented provider setting.
