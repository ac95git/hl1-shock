/***
*
*	Copyright (c) 1996-2001, Valve LLC. All rights reserved.
*
*	This product contains software technology licensed from Id
*	Software, Inc. ("Id Technology").  Id Technology (c) 1996 Id Software, Inc.
*	All Rights Reserved.
*
*   Use, distribution, and modification of this source code and/or resulting
*   object code is restricted to non-commercial enhancements to products from
*   Valve LLC.  All other use, distribution, or modification is prohibited
*   without written permission from Valve LLC.
*
****/

#include "extdll.h"
#include "util.h"
#include "cbase.h"
#include "shake.h"
#include "UserMessages.h"
#include "skill_defs.h"
#include "record_defs.h"

void LinkUserMessages()
{
	// Already taken care of?
	if (0 != gmsgCurWeapon)
	{
		ALERT(at_console, "[LinkUserMessages] Already registered, gmsgInventoryItem=%d\n", gmsgInventoryItem);
		return;
	}

	ALERT(at_console, "[LinkUserMessages] Starting registration...\n");

	gmsgCurWeapon = REG_USER_MSG("CurWeapon", 3);
	gmsgGeigerRange = REG_USER_MSG("Geiger", 1);
	// 3 bytes since the Night Vision Module: on/off, battery, then which
	// device that is -- 0 flashlight, 1 night vision (docs/systems/SKILL_TREE.md,
	// "The Night Vision Module"). cl_dll's MsgFunc_Flashlight reads the same
	// three.
	gmsgFlashlight = REG_USER_MSG("Flashlight", 3);
	gmsgFlashBattery = REG_USER_MSG("FlashBat", 1);
	gmsgHealth = REG_USER_MSG("Health", 2);
	gmsgDamage = REG_USER_MSG("Damage", 12);
	// Two shorts: the armour value, then the player's maximum. The maximum is
	// sent because Battery Capacity can raise it above MAX_NORMAL_BATTERY, and
	// the HUD bar has to know what "full" means to draw it.
	gmsgBattery = REG_USER_MSG("Battery", 4);
	gmsgTrain = REG_USER_MSG("Train", 1);
	gmsgHudText = REG_USER_MSG("HudText", -1);
	gmsgSayText = REG_USER_MSG("SayText", -1);
	gmsgTextMsg = REG_USER_MSG("TextMsg", -1);
	gmsgWeaponList = REG_USER_MSG("WeaponList", -1);
	gmsgResetHUD = REG_USER_MSG("ResetHUD", 1);
	gmsgInitHUD = REG_USER_MSG("InitHUD", 0);
	gmsgShowGameTitle = REG_USER_MSG("GameTitle", 1);
	gmsgDeathMsg = REG_USER_MSG("DeathMsg", -1);
	gmsgScoreInfo = REG_USER_MSG("ScoreInfo", 9);
	gmsgTeamInfo = REG_USER_MSG("TeamInfo", -1);
	gmsgTeamScore = REG_USER_MSG("TeamScore", -1);
	gmsgGameMode = REG_USER_MSG("GameMode", 1);
	gmsgMOTD = REG_USER_MSG("MOTD", -1);
	gmsgServerName = REG_USER_MSG("ServerName", -1);
	gmsgAmmoPickup = REG_USER_MSG("AmmoPickup", 2);
	gmsgWeapPickup = REG_USER_MSG("WeapPickup", 1);
	gmsgItemPickup = REG_USER_MSG("ItemPickup", -1);

	ALERT(at_console, "[LinkUserMessages] A: gmsgItemPickup=%d\n", gmsgItemPickup);

	gmsgHideWeapon = REG_USER_MSG("HideWeapon", 1);
	gmsgSetFOV = REG_USER_MSG("SetFOV", 1);
	gmsgShowMenu = REG_USER_MSG("ShowMenu", -1);

	ALERT(at_console, "[LinkUserMessages] B: gmsgShowMenu=%d\n", gmsgShowMenu);

	gmsgShake = REG_USER_MSG("ScreenShake", sizeof(ScreenShake));
	gmsgFade = REG_USER_MSG("ScreenFade", sizeof(ScreenFade));

	ALERT(at_console, "[LinkUserMessages] C: gmsgShake=%d gmsgFade=%d\n", gmsgShake, gmsgFade);

	gmsgAmmoX = REG_USER_MSG("AmmoX", 2);
	gmsgTeamNames = REG_USER_MSG("TeamNames", -1);
	gmsgStatusText = REG_USER_MSG("StatusText", -1);
	gmsgStatusValue = REG_USER_MSG("StatusValue", 3);

	ALERT(at_console, "[LinkUserMessages] D: gmsgStatusValue=%d\n", gmsgStatusValue);

	gmsgWeapons = REG_USER_MSG("Weapons", 8);

	ALERT(at_console, "[LinkUserMessages] E: gmsgWeapons=%d\n", gmsgWeapons);

	gmsgInventoryItem = REG_USER_MSG("InvItem", 2);

	ALERT(at_console, "[LinkUserMessages] Done: gmsgInventoryItem=%d\n", gmsgInventoryItem);

	// Fixed size: the unlocked mask, unspent Skill Points, banked Reset
	// Tokens, then the open-gates bitmask (one byte, 2026-09-15).
	// Registering the exact length rather than -1 makes a client/server
	// disagreement about k_MaxSkills an engine-level error instead of a silent
	// misread.
	gmsgSkillTree = REG_USER_MSG("SkillTree", k_SkillMaskBytes + 3);

	ALERT(at_console, "[LinkUserMessages] Done: gmsgSkillTree=%d\n", gmsgSkillTree);

	// Fixed size for the same reason as SkillTree.
	gmsgSkillStats = REG_USER_MSG("SkillStats", k_SkillStatsBytes);

	gmsgInventory = REG_USER_MSG("Inventory", -1);

	// Fixed size for the same reason as SkillTree: a client and server that
	// disagreed about k_MaxRecords would misread the found-set silently,
	// and the found-set is what opens a record_lock.
	gmsgRecords = REG_USER_MSG("Records", k_RecordMaskBytes);

	gmsgRecordRead = REG_USER_MSG("RecordRead", 2);

	// Variable length since 2026-09-18: three bytes of ids, then the
	// mapper's prompt_title and prompt_action, each usually empty. The one
	// place strings cross the wire, and affordable because a Prompt is only
	// sent when what the player is looking at changes.
	gmsgPickupPrompt = REG_USER_MSG("PickupHint", -1);

	gmsgPulse = REG_USER_MSG("Pulse", 2);

	gmsgMatrix = REG_USER_MSG("Matrix", 2);

	gmsgPulseHit = REG_USER_MSG("PulseHit", 6);

	gmsgConceal = REG_USER_MSG("Conceal", 1);

	gmsgStatusIcon = REG_USER_MSG("StatusIcon", -1);
}
