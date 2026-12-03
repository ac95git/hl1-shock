# Technical Debt Register — agent detail

The human summary is [TECH_DEBT.md](TECH_DEBT.md). This file holds the detail agents and tools work from.

Each heading carries its status. Resolved entries are kept for the hazard they leave behind and the
reasoning behind the fix.

## Every Save Overruns A 64-Byte Stack Buffer In The Save Writer — RESOLVED 2026-09-18

`boolArray` in `CSave::WriteFields` is now a `std::vector<byte>` resized to each field, and the
entity-array branch clamps to `MAX_ENTITYARRAY` after its `ALERT` instead of overrunning. The save format
is unchanged.

### Scope
`dlls/util.cpp`, `CSave::WriteFields`, the `FIELD_BOOLEAN` branch; `dlls/saverestore.h`,
`MAX_ENTITYARRAY`; `dlls/player_skills.cpp`, the `m_bUnlocked256` save entry.

### The bug
`WriteFields` staged bools in `byte boolArray[MAX_ENTITYARRAY]`, with `MAX_ENTITYARRAY` 64, and the
`FIELD_BOOLEAN` branch (an upstream addition) had no size check. `CPlayerSkills` saves its unlocked array
as one `FIELD_BOOLEAN` field of `k_SkillIdCeiling` entries — 256 (`game_shared/skill_defs.h`, "The id
ceiling") — so every save of the player wrote 192 bytes past the buffer. A Debug build reports it as
*"stack around the variable 'entityArray' was corrupted"*, e.g. on a video resolution change, which saves
and reloads the level. The file itself was always written correctly, because `WriteData` is handed the
true length.

Nothing else in the codebase saves a bool array larger than 64, and no entity array exceeds 64
(`m_rgpPlayerItems` is `MAX_ITEM_TYPES`, the squad's is 4, the Nihilanth's spheres are `N_SPHERES`).

### Acceptance Criteria For Closure
A Debug build saves and reloads through a quicksave, a video restart and a level transition with no stack
check, and a save written before the fix loads with the same unlocked tree after it.

## The Dash Readout Repeats Across The Screen And Never Drains — OPEN, NOT REPRODUCED

Seen once by Andrei on the build after the Stealth wave (9d9ca70): the Dash bar after the Concealment icon
"copies itself to the right until the end of the screen" and does not drain when a charge is spent.
Situational; not reproduced since.

### Scope
`cl_dll/hud_dash.cpp` (`CHudDash::Draw`), `dlls/player.cpp` (`CBasePlayer::DashSync`), the physinfo
string.

### What is known
The draw loop runs once per charge, counted from the physinfo key `dsn`, which the server only ever
writes as 1 or 2 (`DashMaxCharges`). A screen of bars therefore means the client read something other than
what the server wrote, or the string was garbled. The only new thing touching physinfo in that build is
Phantom's `phs` key (`PhantomSync`), written on change only.

### The readout
`dash_debug` (a client console command added in `hud_dash.cpp` for this) prints the raw value of every
Dash key plus `phs` and `slj` as the HUD sees them. **When it reproduces, run `dash_debug` and paste the
output**: 1 or 2 for `dsn` blames the draw, anything else blames the string. Delete the command with the
entry.

### Acceptance Criteria For Closure
The cause is named from a capture, fixed, and the bar draws one bar per charge and drains on a spend
across a save and load.

## A Leaked Move-Wait Freezes A Monster For Up To 99 Seconds — RESOLVED 2026-09-14

**Base-game bug, present in unmodified Half-Life.** Fixed and verified in game.
`CBaseMonster::ChangeSchedule` (`dlls/schedule.cpp`) clears `m_flMoveWaitFinished` to `gpGlobals->time` —
the value `TASK_CLEAR_MOVE_WAIT` itself assigns — beside the other per-schedule state it resets, so a
freeze set by one schedule cannot outlive that schedule. The door-wait side effect (below) is accepted and
noted in the code comment. `debug_monster_aim` stays in `dlls/combat.cpp` as a diagnostic for post-aggro
stealth work.

### Scope
`dlls/schedule.cpp` (`ChangeSchedule`, the `TASK_FIND_COVER_*` family, `TASK_CLEAR_MOVE_WAIT`),
`dlls/monsters.cpp` (`CBaseMonster::Move`), `dlls/hgrunt.cpp` (`tlGruntGrenadeCover1`).

### The bug

`m_flMoveWaitFinished` is a monster-wide "do not move until this time" stamp, and `ChangeSchedule` did
not reset it, so one schedule could strand another. The grunt shows it via `tlGruntGrenadeCover1`:

| # | Task | Effect |
| --- | --- | --- |
| 1 | `TASK_FIND_COVER_FROM_ENEMY, 99` | sets `m_flMoveWaitFinished = time + 99` |
| 2 | `TASK_FIND_FAR_NODE_COVER_FROM_ENEMY, 384` | **`TaskFail()` when no node cover exists** |
| 3 | `TASK_PLAY_SEQUENCE, ACT_SPECIAL_ATTACK1` | the grenade drop |
| 4 | `TASK_CLEAR_MOVE_WAIT` | releases the freeze |

That `99` is a **freeze-in-place idiom**: hold him still through the animation, then release. It is the
only non-zero data value on any cover task, and `TASK_CLEAR_MOVE_WAIT` is used only at task 4 here. When
task 2 fails — routine on maps with sparse or missing node graphs — the schedule dies before its release
and the freeze leaks into the next schedule.

A frozen monster, because `Move` returns early: never turns (`MakeIdealYaw`/`ChangeYaw` are skipped);
keeps its old activity, so one frozen out of a firing burst keeps playing `ACT_RANGE_ATTACK1` and emitting
shot events; still shoots accurately, since aim comes from `m_vecEnemyLKP` via `ShootAtEnemy`, which
`CheckEnemy` refreshes to the player's exact origin within 256 units; and cycles failing schedules, which
throw debug sparks in Debug builds. Net effect: it fires through its own back, dead on target. A lone
grunt picks this schedule on a coin flip, and `m_flMoveWaitFinished` is saved as `FIELD_TIME`, so a leaked
freeze survived a save/load.

### Evidence

`debug_monster_aim` output from the frozen state: `mw` (the move-wait) counting down from 75 in real
time, `off+0` (no turn ever commanded), `->plr1.00` (the shot landing on a player behind him).

### Why This Is Debt

The mod's stealth makes breaking line of sight and repositioning routine, so this went from a freak state
to a common one, and it reads as three bugs (shooting backwards, frozen, sparks) that are one.

### Recommended Next Steps

1. Done: clear `m_flMoveWaitFinished` in `ChangeSchedule`.
2. **Known risk, accepted:** the same field carries the door wait set in `AdvanceRoute` (via
   `OpenDoorAndWait`). Clearing on a schedule change means a monster could step toward a door that has not
   finished opening. Minor and self-correcting, but a real behaviour change to watch for.
3. **Unverified lead, noted only so it is not re-investigated from scratch:** `m_flLastYawTime`
   (`dlls/basemonster.h`) is used by `ChangeYaw` to scale turn speed by elapsed time, and it is **not in
   the save table** (`dlls/monsters.cpp`). Ruled out as the cause here, but a stale stamp across a load
   could in principle make a turn go wrong. Worth a look only if yaw misbehaves specifically after a
   save/load.

### Acceptance Criteria For Closure

1. A grunt whose grenade-cover schedule fails at the node-cover task resumes moving on the next think —
   `debug_monster_aim` shows `mw0.00` rather than a large countdown.
2. A grunt that loses the player turns to face where it is shooting; `off` does not sit at `+0` while `plr`
   is negative.
3. No monster stays frozen in place for more than its intended wait, on a map with no node graph.
4. The debug sparks stop accompanying a lost player in Debug builds.
5. `OpenDoorAndWait`'s behaviour is unchanged for a door that is genuinely opening.

## Skill State Never Reaches Client-Side Weapon Code — RESOLVED 2026-08-31

`HUD_SetPredictedSkills` (`cl_dll/hl/hl_weapons.cpp`) fills the client player's `m_skills` from the
unlocked mask, and `CPlayerSkills::ApplyUnlockedMask` — the inverse of `BuildUnlockedMask`, beside it in
`dlls/player_skills.h` — does the unpacking. Both go through the `SkillMaskGet`/`SkillMaskSet` pair in
`skill_defs.h`, so the packing is defined once. `dlls/crowbar.cpp` has no `#ifndef CLIENT_DLL` around
Crowbar Reach, and `FastReload` is wired through `CBasePlayerWeapon::DefaultReload`.

**How it works, and why:**

1. **The mask is fed from the message, not from `clientdata_t`.** `cd->iuser3` and `cd->iuser4` are
   claimed: `HUD_TxferPredictionData` (`cl_dll/entity.cpp`) labels them *duck prevention* and *fire
   prevention*, and `pm_shared.cpp` reads `pmove->iuser3`. The `fuser`/`vuser` floats would cap the id
   space at 24 bits. `gmsgSkillTree` is already sent on spawn and on every change, and the mask is not
   frame-varying state, so nothing needs reconciling per frame. `CHudAmmo::MsgFunc_SkillTree` has two
   independent consumers — the panel and the predicted player — and prediction does not depend on the
   VGUI panel existing. The mask is sized to a fixed `k_SkillIdCeiling`, so the message length does not
   move with the Skill count.

2. **Tuning cvars in predicted code go through `dlls/skill_tuning.h`.** The cvars are registered in
   `dlls/game.cpp`, which is not in the client project. A `CSkillTuning` looks the cvar up **by name**
   through `CVAR_GET_POINTER`, which resolves in both DLLs because `HUD_InitClientWeapons` points
   `g_engfuncs` at the engine's cvar functions, and a listen server shares one registry. The fallback is
   the *neutral* value — the Skill reads as not held — so there is no second set of defaults to keep in
   step with `game.cpp`. Only knobs a predicted value depends on belong there; a server-only effect keeps
   reading its `cvar_t` from `game.h`.

**What this does not unblock:** movement Skills — `pm_shared/` runs from `playermove_t` and cannot reach
`m_skills` through any of this. `CrowbarSpeed` (11) stays reserved for a separate reason: `CCrowbar::Swing`
reads `m_flNextPrimaryAttack` to tell a first swing (full damage) from a follow-up (half), so shortening
the cadence silently makes every swing a follow-up. That is a damage-rule problem, not a prediction one.

### Scope
`cl_dll/hl/hl_weapons.cpp` (`HUD_WeaponsPostThink`), `dlls/client.cpp` (`UpdateClientData`), and every
weapon file that compiles into both DLLs.

### The bug
Weapon code compiles into **both** DLLs so the client can predict it. The client's `CBasePlayer`
(`static CBasePlayer player` in `hl_weapons.cpp`) had its `m_skills` never populated, so any Skill that
changes a value the client predicts — reload time, attack rate, movement speed — makes the two copies
disagree. It is a silent failure: a new Skill that touches a predicted value compiles, links and runs; it
just desyncs, only under latency, and only sometimes.

### What is *not* the problem

- **Not linkage.** `CPlayerSkills::HasSkill` is inline in `dlls/player_skills.h` and includes only
  `game_shared/skill_defs.h`, which compiles into both DLLs
  ([ADR-0008](../adr/0008-skill-definitions-are-shared-not-networked.md)).
- **Not storage.** The field exists in the client's player object because `hl_weapons.cpp` includes
  `player.h`.
- **Not the wire.** `gmsgSkillTree` already carries the unlocked mask to `CHudAmmo::MsgFunc_SkillTree` in
  `cl_dll/ammo.cpp`.

### Why This Is Debt
Do **not** solve skill prediction per feature: a mask on the predicted player serves every Skill through
the same `HasSkill` call the server uses, which keeps the `PulseWindowFor` / `PulseRechargeFor` pattern
(read the modifier where the value is computed) intact on both sides.

### Recommended Next Steps
Done. Skill ids are frozen and only ever grow; the ceiling is `k_SkillIdCeiling`.

### Acceptance Criteria For Closure
- `m_pPlayer->m_skills.HasSkill(...)` returns the same answer in `cl_dll` and `dlls` for the local player.
- `dlls/crowbar.cpp` has no `#ifndef CLIENT_DLL` around Crowbar Reach, and no swing at the extended reach
  plays a miss animation for a hit that landed.
- One reserved prediction-blocked Skill is unreserved, wired, and shows no visible hitch under artificial
  latency.
- No Skill effect is applied twice — the client predicts it, the server decides it, and they agree.

## The Pulse Discharge Bypasses Every `TraceAttack` Damage Rule — RESOLVED 2026-08-02

`FireDischarge` copies `gMultiDamage` to a local, runs `ClearMultiDamage` → `pHit->TraceAttack(...)` →
`ApplyMultiDamage(...)` on a clean accumulator, and restores the original. All the rule sets below apply
to a Discharge. The `TraceResult` from the Discharge's own traceline is passed through, so hitgroups —
head shots, helmets, armour plates — resolve normally.

**The hazard remains: `gMultiDamage` is a single global and `ApplyMultiDamage` leaves it live**, so any
code that deals damage from inside a `TakeDamage` handler needs the same save/restore. Do not
special-case an entity; the nesting is the fix.

### Scope
`dlls/player_pulse.cpp`, `FireDischarge`. Affects every entity that implements damage rules by overriding
`TraceAttack`.

### The bug
`FireDischarge` runs from inside `CBasePlayer::TakeDamage`, itself normally called from `ApplyMultiDamage`
(`dlls/weapons.cpp`), so it used a direct `pHit->TakeDamage(...)` to avoid corrupting the sequence in
flight — which skips all per-entity logic in `TraceAttack`:

| Entity | Rule in `TraceAttack` |
| --- | --- |
| `CISlave` (`islave.cpp`) | immune to `DMG_SHOCK` |
| `CBigMomma` (`bigmomma.cpp`) | only hitgroup 1 is vulnerable |
| `CApache` (`apache.cpp`) | blades ignore beam/bullet/club |
| `COsprey` (`osprey.cpp`) | per-engine damage caps |
| `CHGrunt` (`hgrunt.cpp`) | helmet absorbs 20 |
| `CAGrunt` (`agrunt.cpp`) | armour plate ricochets |
| `CBarney` (`barney.cpp`) | chest/stomach halve damage |
| `CBaseTurret` (`turret.cpp`) | armour hitgroup |
| `CNihilanth` (`nihilanth.cpp`) | irritation state machine |
| `CGargantua`, `CGMan`, `CBreakable` | ricochets, sparks, death handling |
| `CBaseMonster` (`combat.cpp`) | hitgroup multipliers |

The Discharge deals `DMG_ENERGYBEAM`, which nothing is immune to — a design decision in
[adr/0006](../adr/0006-the-discharge-vents-at-the-crosshair.md), not part of this fix.

### Why This Is Debt
Any future entity whose damage rules live in `TraceAttack` is mis-handled silently by a direct
`TakeDamage`, with no compile error.

### Recommended Next Steps
1. Done: save and restore `gMultiDamage` (`MULTIDAMAGE` in `dlls/weapons.h`, a plain POD) around a proper
   nested sequence.
2. The rejected alternative, deferring the Discharge to `PostThink`, would cost the "fires in the same
   frame the hit lands" property [adr/0006](../adr/0006-the-discharge-vents-at-the-crosshair.md) describes.

### Acceptance Criteria For Closure
- A Discharge into an HGrunt's helmet or an AGrunt's armour plate behaves like any other hit there.
- Hitgroup multipliers apply, or their absence is a documented decision rather than a side effect.

## A Deflected Melee Attack Still Reports As A Hit To The Attacker — RESOLVED 2026-09-20

Not verified in game. `CheckTraceHullAttack` (and the Gargantua's private copy) carries `TakeDamage`'s
answer out through an optional `bool* pbLanded`, and every melee site — the zombie's three slashes, the
alien slave's two claws, the maddened miner, the Panthereye, both alien grunt punches and the Gargantua's
slash — plays its hit-flesh sound only when the blow landed. The alien grunt's `AGruntPunchDeflected`
helper is replaced by the same flag. The bullsquid's bite and tail whip play no sound of their own and are
untouched; its zero-damage throw asks for no damage and reads as landed.

**What binds:**

- **The Pulse blocks the damage, not the blow.** The shove stays and the view kick stays scaled, not
  suppressed: the victim is still returned on a refusal, and only the sound is gated.
- **No miss sound on a deflect either.** The blow connected with a Shield; the Pulse's own clang is its
  sound. Returning `NULL` on a refusal would drop the shove and play the miss whoosh, so it is not done.
- **Consequences, judged correct:** a blow inside a Last Stand window is silent; a blow on something that
  takes no damage at all — the world, a `func_wall` — plays neither the hit-flesh nor the miss sound.
- **The hazard left:** any *new* melee site that calls `CheckTraceHullAttack` without reading `pbLanded`
  is back to the old behaviour, silently.

**The view kick on a deflect** is scaled by `pulse_deflect_punch` (default `0.25`; `0` removes it, `1`
restores vanilla): a deflect with no reaction reads as a miss, a small nudge as a glance.
`CPlayerPulse::DampenDeflectPunch` is called from `UpdateClientData` (`dlls/client.cpp`) rather than the
player's think, because the attacker writes `punchangle` *after* the player has thought — the player is
entity 1 and runs first. `UpdateClientData` runs once every entity has thought, so the client never sees
the undamped kick. Only the delta the attacker added is scaled.

### Scope
`dlls/combat.cpp` `CBaseMonster::CheckTraceHullAttack`, and every monster that acts on its return value.

### The bug
`CheckTraceHullAttack` called `pEntity->TakeDamage(...)` and returned `pEntity` whether or not the damage
was taken, so reactions (hit sounds, `punchangle`) fired on a deflected blow. The blood half was already
fixed for `TraceAttack` (`dlls/player.cpp`).

### Why This Is Debt
A successful deflect should feel like nothing touched you.

### Recommended Next Steps
Done, in the reconciled form above.

### Acceptance Criteria For Closure
- A deflected melee attack produces no hit-flesh sound; the view kick is scaled by `pulse_deflect_punch`.
- Monsters still react normally when they strike something they genuinely damaged.

## `IN_INVENTORY` Is Silently Truncated And Never Reaches The Server — RESOLVED 2026-09-14

The constant is gone, `CL_ButtonBits` no longer sets it, the inventory key is a plain client-local
`kbutton_t` with a comment saying so, and `common/in_buttons.h` states the `unsigned short` ceiling and
names the two reclaimable bits.

### Scope
[common/in_buttons.h](../../common/in_buttons.h), [cl_dll/input.cpp](../../cl_dll/input.cpp).

### The bug
`usercmd_t.buttons` is an `unsigned short` ([common/usercmd.h](../../common/usercmd.h)), so `cmd->buttons
= CL_ButtonBits(true)` discards every bit above 15. `IN_INVENTORY` was `(1 << 16)` and arrived at the
server as zero; the panel opens and closes locally on the client, so it did no work.

### Why This Is Debt
Bits 0–15 are **fully allocated**. `IN_ALT1` (bit 14) and `IN_CANCEL` (bit 6) are set by the client and
read by nothing in `dlls/`, making them the only reclaimable bits. This is why the Pulse uses
`impulse 150` rather than a button bit — see [PILLARS.md](../design/PILLARS.md) pillar 2 — and why its
`+pulse`/`-pulse` pair sends a second impulse on release rather than reading a button: the Defense Matrix
needs the hold, and there is no bit to carry it.

### Recommended Next Steps
Done.

### Acceptance Criteria For Closure
- No `IN_` constant exists above bit 15.
- `common/in_buttons.h` states the `unsigned short` limit.

## VGUI Draw Order: All Sprites, Then All Text

### Scope
Every VGUI panel that draws both sprites and text in one pass — currently
[cl_dll/vgui_inventory.cpp](../../cl_dll/vgui_inventory.cpp),
[cl_dll/vgui_inventory_grid.cpp](../../cl_dll/vgui_inventory_grid.cpp),
[cl_dll/vgui_skilltree.cpp](../../cl_dll/vgui_skilltree.cpp).

### The rule
**Draw every sprite first, then every piece of text.** Text drawn before a later
`SPR_DrawAdditive` gets overwritten — the sprite renders in place of the glyphs.

Interleaving per row or per item looks natural and is wrong:

```cpp
for (auto& row : rows) { DrawSprite(row); DrawText(row); }   // text is eaten
```

Collect the text during the sprite pass and flush it at the end of `paintBackground`, through
`CDeferredText` in `cl_dll/vgui_deferred_text.h` (`Add`, `Flush`), which the inventory panel and the grid
view use. The Skill Tree's and the Status tab's own text ordering was left as it is.

This applies across the *whole* paint, not just within one helper: a panel that draws text and then calls
a sub-view which draws sprites has the same bug. That is why the ammo readout collects its counts in the
left column and draws them after the Grid.

### Why This Is Debt
The underlying cause is not understood — it is presumed to be text cursor / render state left behind by
the VGUI1 text path, which the sprite path then trips over. Every call site works around the symptom, and
the workaround is easy to forget because interleaved drawing is the obvious way to write it.

### The same path, a second symptom: the engine scissor draws nothing
**`SPR_EnableScissor` around a sprite draw inside a VGUI paint draws nothing at all**, even with a clip
rect that contains the whole draw (measured on the Skill Tree's node icons with `skilltree_icon_debug`).
Presumably the scissor is compared in true screen space while the paint's coordinates are translated by
the panel's position; not confirmed.

The rule is: **never scissor a sprite drawn from a VGUI paint. Clip it by cutting the rect**, in the
scaled frame's own pixels — the rect a scaled `SPR_DrawGeneric` takes is in pixels of the *requested*
size, not of the sprite, which is the model the header comment of `cl_dll/spr_fit.h` sets out with the
four observations behind it. `SPR_DrawFittedClipped` there is the one implementation, and the tree's icons
go through it. Cutting a sub-rect in sprite pixels makes the icons drift.

### Recommended Next Steps
1. Find the actual state leak between `drawPrintText`/`drawSetTextPos` and `SPR_DrawAdditive`.
2. If it can be reset explicitly, wrap it in one helper and delete the deferral lists.
3. Done, not verified in game: the shared `CDeferredText` collector.

### Acceptance Criteria For Closure
- A panel can draw sprites and text in natural order without text loss.
- The deferral lists are gone.

## Skill Tree Tooltip Layout Reliability — RESOLVED 2026-08-02

`CSkillTreeView::BuildTooltip` is the single layout function. It measures with the real font metrics —
[`utils/vgui/include/VGUI_Font.h`](../../utils/vgui/include/VGUI_Font.h) exposes `getTextSize(text, wide,
tall)` and `getTall()` — wraps the body to a **pixel** width, and returns a `TooltipLayout` carrying the
final rect, the line height and the laid-out lines together, so the box cannot disagree with what is drawn
into it. No fixed per-character widths remain.

It is one pass: wrap at the maximum allowed width, then shrink the box to the widest line produced.
Shrinking to a line's own width can never make that line overflow. Explicit `\n` breaks a line; a word
wider than the box is broken by character. The bubble is clamped to the tree area on all four sides,
flipping to the other side of the node before clamping. Low-resolution *layout* is handled by the
fit-to-area scaling described in PILLARS pillar 4.

### Scope
- Client skill tree UI in [cl_dll/vgui_skilltree.cpp](../../cl_dll/vgui_skilltree.cpp)
- Specifically the hover tooltip bubble shown for skill descriptions

### Acceptance Criteria For Closure
- No title overflow at supported resolutions.
- Description wraps predictably with consistent left/right padding.
- Tooltip height always fits content with stable top/bottom spacing.
- Tooltip remains clamped to skill-tree panel bounds.

## Inventory Grid Placement Consistency — RESOLVED 2026-08-01

Closed by deletion rather than by fixing. The client-side placement solver (`NormalizeGridLayout`) no
longer exists: the server owns each Entry's position, the client renders what it is told, and nothing
re-packs the Grid behind the player's back. See
[adr/0004-the-server-owns-the-inventory.md](../adr/0004-the-server-owns-the-inventory.md).

The criteria are met structurally:

- No overlap/overflow across all Entry widths — enforced by `CPlayerInventory::CanPlaceAt`.
- A drag is a request for one specific Cell, accepted or rejected; there is no solver.
- Nothing but an explicit `inv_move` changes a position.

The Grid width is a multiple of the weapon width, so no Cell is stranded at a row end.
