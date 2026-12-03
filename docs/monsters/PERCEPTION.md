# Perception — how monsters find the player

Everything a monster knows about the player and how it comes to know it: the base SDK's sight, hearing,
state machine and squads as they are, and the stealth model this mod adds on top. Built: Concealment,
Suspicion and where it gates, Perception Profiles, the readout, the quiet crouch, damage filling the
meter, the Backstab, witnesses and the Disturbance, the Search (tested 2026-09-18), the captain's notice
lift and the level-change reset. Not built: the give-up. Read it before touching `Look`, `Listen`, the
sound list, the state machine or squads.

## Action points

**Build**
- The give-up (5b): after `suspicion_giveup` (10 s) with no sight and no player damage, drop the enemy, jump to 0.75, say `HG_LOST`, search the LKP, settle ALERT on the floor; contact squad-wide. See [_ag](PERCEPTION_ag.md#losing-the-player--the-give-up-settled-2026-09-17-not-built).

**Verify in game**
- The level-change reset (5g): monsters carried across a transition clear Suspicion and return to IDLE.
- The captain's notice lift: a member crossing Noticed lifts the squad to the line, leader says `HG_LOST`.

**Tune and judge**
- Every Part 2 number is a first guess and a cvar; none judged in play. See [Tuning](PERCEPTION_ag.md#tuning).
- If the stealth player's advantage proves too thin in play, a second Backstab tier is the lever.

**Art**
- Voice lines for the assassin, alien grunt and alien slave, who search in silence ([ART_DEBT.md](../debt/ART_DEBT.md)).
- The readout icon: `flash_full` stands in ([ART_DEBT.md](../debt/ART_DEBT_ag.md#the-concealment-readout--icon)).

**Before generalising Suspicion to monster-versus-monster**
- Resolve the muzzle-flash asymmetry (monsters firing light nothing), then check faction fights. See [Deliberately not generalised](PERCEPTION_ag.md#deliberately-not-generalised).

## Agreed

- Stealth is predator first: the loop is *unseen, kill, unseen again*; a witnessed kill ends in a vanilla fight.
- Concealment sets how fast Suspicion fills, never whether it fills; no Concealment term can ever reach zero.
- Only sight fills Suspicion. The two exceptions: player damage fills it outright, a witnessed kill jumps it to 0.75.
- The meter gates only the relationship bits, and only for the player; every other hostile is acquired instantly.
- Once a monster holds the player as its enemy, combat is vanilla, byte for byte. Aim stays on the LKP, not facing.
- Noise turns a monster toward the player; it never fills the meter. Firing is as loud crouched as standing.
- Suspicion is saved: a quickload calms no one. A level change does reset it.
- A monster out of the player's PVS does not drain: forgetting costs time in the room.
- One jump for a witness and a give-up: 0.75, draining to a permanent floor of 0.3 until a level change.
- Witnesses and the Disturbance come from player-dealt kills only. Only Trained profiles hear a Disturbance.
- Silent Kill removes the Disturbance and nothing else; a squadmate in sight is still a witness.
- A squad sends its nearest member to a body; loners all go. A monster's Post is where it stood when it heard.
- No squad-level Suspicion: each monster's own meter is the one source of truth; the leader writes to it.
- Killing the leader dissolves the squad. No promotion, and no node for it.
- "Dumber" means a worse Perception Profile, never a bypass. Profile scales are constants; a profile is reached through a virtual.
- A scripted monster's meter is frozen; `SF_MONSTER_IGNORE_CONCEALMENT` (1024) lets a mapper force a set piece.
- The readout has three states (Unseen, Noticed, Spotted), counts monsters the player cannot see, and its warnings draw without a suit.
- The Backstab is positional, one tier, independent of the meter.
- The flashlight never registers to the light term; the Night Vision Module replaces it.

Detail for agents and the workflow: [PERCEPTION_ag.md](PERCEPTION_ag.md).
