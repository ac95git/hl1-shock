/***
*
*	Copyright (c) 1996-2002, Valve LLC. All rights reserved.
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
//
// hud.cpp
//
// implementation of CHud class
//

#include "hud.h"
#include "cl_util.h"
#include <string.h>
#include <stdio.h>
#include "parsemsg.h"
#include "vgui_int.h"
#include "vgui_TeamFortressViewport.h"

#include "demo.h"
#include "demo_api.h"
#include "vgui_ScorePanel.h"
#include "suit_defs.h"
#include "records.h"
#include <keydefs.h>

#include "const.h"
#include "entity_state.h"
#include "cl_entity.h"

hud_player_info_t g_PlayerInfoList[MAX_PLAYERS_HUD + 1];	// player info from the engine
extra_player_info_t g_PlayerExtraInfo[MAX_PLAYERS_HUD + 1]; // additional player info sent directly to the client dll

class CHLVoiceStatusHelper : public IVoiceStatusHelper
{
public:
	void GetPlayerTextColor(int entindex, int color[3]) override
	{
		color[0] = color[1] = color[2] = 255;

		if (entindex >= 0 && entindex < sizeof(g_PlayerExtraInfo) / sizeof(g_PlayerExtraInfo[0]))
		{
			int iTeam = g_PlayerExtraInfo[entindex].teamnumber;

			if (iTeam < 0)
			{
				iTeam = 0;
			}

			iTeam = iTeam % iNumberOfTeamColors;

			color[0] = iTeamColors[iTeam][0];
			color[1] = iTeamColors[iTeam][1];
			color[2] = iTeamColors[iTeam][2];
		}
	}

	void UpdateCursorState() override
	{
		gViewPort->UpdateCursorState();
	}

	int GetAckIconHeight() override
	{
		return ScreenHeight - gHUD.m_iFontHeight * 3 - 6;
	}

	bool CanShowSpeakerLabels() override
	{
		if (gViewPort && gViewPort->m_pScoreBoard)
			return !gViewPort->m_pScoreBoard->isVisible();
		else
			return false;
	}
};
static CHLVoiceStatusHelper g_VoiceStatusHelper;


extern client_sprite_t* GetSpriteList(client_sprite_t* pList, const char* psz, int iRes, int iCount);

extern float IN_GetMouseSensitivity();
cvar_t* cl_lw = NULL;
cvar_t* cl_rollangle = nullptr;
cvar_t* cl_rollspeed = nullptr;
cvar_t* cl_bobtilt = nullptr;
cvar_t* r_decals = nullptr;

void ShutdownInput();

//DECLARE_MESSAGE(m_Logo, Logo)
int __MsgFunc_Logo(const char* pszName, int iSize, void* pbuf)
{
	return static_cast<int>(gHUD.MsgFunc_Logo(pszName, iSize, pbuf));
}

//DECLARE_MESSAGE(m_Logo, Logo)
int __MsgFunc_ResetHUD(const char* pszName, int iSize, void* pbuf)
{
	return static_cast<int>(gHUD.MsgFunc_ResetHUD(pszName, iSize, pbuf));
}

int __MsgFunc_InitHUD(const char* pszName, int iSize, void* pbuf)
{
	gHUD.MsgFunc_InitHUD(pszName, iSize, pbuf);
	return 1;
}

int __MsgFunc_ViewMode(const char* pszName, int iSize, void* pbuf)
{
	gHUD.MsgFunc_ViewMode(pszName, iSize, pbuf);
	return 1;
}

int __MsgFunc_SetFOV(const char* pszName, int iSize, void* pbuf)
{
	return static_cast<int>(gHUD.MsgFunc_SetFOV(pszName, iSize, pbuf));
}

int __MsgFunc_Concuss(const char* pszName, int iSize, void* pbuf)
{
	return static_cast<int>(gHUD.MsgFunc_Concuss(pszName, iSize, pbuf));
}

int __MsgFunc_Weapons(const char* pszName, int iSize, void* pbuf)
{
	return static_cast<int>(gHUD.MsgFunc_Weapons(pszName, iSize, pbuf));
}

int __MsgFunc_GameMode(const char* pszName, int iSize, void* pbuf)
{
	return static_cast<int>(gHUD.MsgFunc_GameMode(pszName, iSize, pbuf));
}

// TFFree Command Menu
void __CmdFunc_OpenCommandMenu()
{
	if (gViewPort)
	{
		gViewPort->ShowCommandMenu(gViewPort->m_StandardMenu);
	}
}

// TFC "special" command
void __CmdFunc_InputPlayerSpecial()
{
	if (gViewPort)
	{
		gViewPort->InputPlayerSpecial();
	}
}

void __CmdFunc_CloseCommandMenu()
{
	if (gViewPort)
	{
		gViewPort->InputSignalHideCommandMenu();
	}
}

void __CmdFunc_ForceCloseCommandMenu()
{
	if (gViewPort)
	{
		gViewPort->HideCommandMenu();
	}
}

// TFFree Command Menu Message Handlers
int __MsgFunc_ValClass(const char* pszName, int iSize, void* pbuf)
{
	if (gViewPort)
		return static_cast<int>(gViewPort->MsgFunc_ValClass(pszName, iSize, pbuf));
	return 0;
}

int __MsgFunc_TeamNames(const char* pszName, int iSize, void* pbuf)
{
	if (gViewPort)
		return static_cast<int>(gViewPort->MsgFunc_TeamNames(pszName, iSize, pbuf));
	return 0;
}

int __MsgFunc_Feign(const char* pszName, int iSize, void* pbuf)
{
	if (gViewPort)
		return static_cast<int>(gViewPort->MsgFunc_Feign(pszName, iSize, pbuf));
	return 0;
}

int __MsgFunc_Detpack(const char* pszName, int iSize, void* pbuf)
{
	if (gViewPort)
		return static_cast<int>(gViewPort->MsgFunc_Detpack(pszName, iSize, pbuf));
	return 0;
}

int __MsgFunc_VGUIMenu(const char* pszName, int iSize, void* pbuf)
{
	if (gViewPort)
		return static_cast<int>(gViewPort->MsgFunc_VGUIMenu(pszName, iSize, pbuf));
	return 0;
}

int __MsgFunc_MOTD(const char* pszName, int iSize, void* pbuf)
{
	if (gViewPort)
		return static_cast<int>(gViewPort->MsgFunc_MOTD(pszName, iSize, pbuf));
	return 0;
}

int __MsgFunc_BuildSt(const char* pszName, int iSize, void* pbuf)
{
	if (gViewPort)
		return static_cast<int>(gViewPort->MsgFunc_BuildSt(pszName, iSize, pbuf));
	return 0;
}

int __MsgFunc_RandomPC(const char* pszName, int iSize, void* pbuf)
{
	if (gViewPort)
		return static_cast<int>(gViewPort->MsgFunc_RandomPC(pszName, iSize, pbuf));
	return 0;
}

int __MsgFunc_ServerName(const char* pszName, int iSize, void* pbuf)
{
	if (gViewPort)
		return static_cast<int>(gViewPort->MsgFunc_ServerName(pszName, iSize, pbuf));
	return 0;
}

int __MsgFunc_ScoreInfo(const char* pszName, int iSize, void* pbuf)
{
	if (gViewPort)
		return static_cast<int>(gViewPort->MsgFunc_ScoreInfo(pszName, iSize, pbuf));
	return 0;
}

int __MsgFunc_TeamScore(const char* pszName, int iSize, void* pbuf)
{
	if (gViewPort)
		return static_cast<int>(gViewPort->MsgFunc_TeamScore(pszName, iSize, pbuf));
	return 0;
}

int __MsgFunc_TeamInfo(const char* pszName, int iSize, void* pbuf)
{
	if (gViewPort)
		return static_cast<int>(gViewPort->MsgFunc_TeamInfo(pszName, iSize, pbuf));
	return 0;
}

int __MsgFunc_Spectator(const char* pszName, int iSize, void* pbuf)
{
	if (gViewPort)
		return static_cast<int>(gViewPort->MsgFunc_Spectator(pszName, iSize, pbuf));
	return 0;
}

int __MsgFunc_SpecFade(const char* pszName, int iSize, void* pbuf)
{
	if (gViewPort)
		return static_cast<int>(gViewPort->MsgFunc_SpecFade(pszName, iSize, pbuf));
	return 0;
}

int __MsgFunc_ResetFade(const char* pszName, int iSize, void* pbuf)
{
	if (gViewPort)
		return static_cast<int>(gViewPort->MsgFunc_ResetFade(pszName, iSize, pbuf));
	return 0;
}

int __MsgFunc_AllowSpec(const char* pszName, int iSize, void* pbuf)
{
	if (gViewPort)
		return static_cast<int>(gViewPort->MsgFunc_AllowSpec(pszName, iSize, pbuf));
	return 0;
}

int CHud::KeyInput(int down, int keynum, const char *pszCurrentBinding)
{
    if (keynum == K_TAB)
    {
        //m_bTabPanelOpen = down ? true : false;
		m_bTabPanelOpen = true;
        return 1; // eat the key (prevents scoreboard)
    }

    return 0;
}

void CHud::DrawTabPanel()
{
    int x = ScreenWidth / 2 - 150;
    int y = ScreenHeight / 2 - 100;
    int w = 300;
    int h = 200;

    // Background
    FillRGBA(x, y, w, h, 0, 0, 0, 180);

    // Border
    FillRGBA(x, y, w, 2, 255, 255, 255, 255);
    FillRGBA(x, y + h - 2, w, 2, 255, 255, 255, 255);
    FillRGBA(x, y, 2, h, 255, 255, 255, 255);
    FillRGBA(x + w - 2, y, 2, h, 255, 255, 255, 255);

    // Text
    DrawHudString(x + 10, y + 10, 320, "TAB PANEL", 255, 255, 255);
    DrawHudString(x + 10, y + 30, 350, "Your content here", 255, 255, 255);
    DrawHudString(x + 10, y + 30, 350, "kk", 255, 255, 255);
}


// This is called every time the DLL is loaded
void CHud::Init()
{
	m_bTabPanelOpen = false;

	HOOK_MESSAGE(Logo);
	HOOK_MESSAGE(ResetHUD);
	HOOK_MESSAGE(GameMode);
	HOOK_MESSAGE(InitHUD);
	HOOK_MESSAGE(ViewMode);
	HOOK_MESSAGE(SetFOV);
	HOOK_MESSAGE(Concuss);
	HOOK_MESSAGE(Weapons);

	// TFFree CommandMenu
	HOOK_COMMAND("+commandmenu", OpenCommandMenu);
	HOOK_COMMAND("-commandmenu", CloseCommandMenu);
	HOOK_COMMAND("ForceCloseCommandMenu", ForceCloseCommandMenu);
	HOOK_COMMAND("special", InputPlayerSpecial);

	// records_reload, so records.txt can be rewritten and judged in place.
	RecordsInit();

	HOOK_MESSAGE(ValClass);
	HOOK_MESSAGE(TeamNames);
	HOOK_MESSAGE(Feign);
	HOOK_MESSAGE(Detpack);
	HOOK_MESSAGE(MOTD);
	HOOK_MESSAGE(BuildSt);
	HOOK_MESSAGE(RandomPC);
	HOOK_MESSAGE(ServerName);
	HOOK_MESSAGE(ScoreInfo);
	HOOK_MESSAGE(TeamScore);
	HOOK_MESSAGE(TeamInfo);

	HOOK_MESSAGE(Spectator);
	HOOK_MESSAGE(AllowSpec);

	HOOK_MESSAGE(SpecFade);
	HOOK_MESSAGE(ResetFade);

	// VGUI Menus
	HOOK_MESSAGE(VGUIMenu);

	CVAR_CREATE("hud_classautokill", "1", FCVAR_ARCHIVE | FCVAR_USERINFO); // controls whether or not to suicide immediately on TF class switch
	CVAR_CREATE("hud_takesshots", "0", FCVAR_ARCHIVE);					   // controls whether or not to automatically take screenshots at the end of a round


	m_iLogo = 0;
	m_iFOV = 0;

	CVAR_CREATE("zoom_sensitivity_ratio", "1.2", FCVAR_ARCHIVE);

	// The Gauss Katana's crescent (EV_KatanaArc, ev_hldm.cpp): the look of
	// the wave.  Client-side because the look is; every one of these is a
	// first guess to be dialled in by eye, which is why they are cvars.
	// katana_arc 0 turns it off.  Radius: of the circle the ")" is cut from.
	// Sweep: how much of that circle, in degrees (180 is a half moon).  Roll:
	// the tilt of the cut, in degrees, sign alternating swing to swing.
	// Lean: degrees the belly turns from facing the player (0, a ")" seen
	// face-on) toward pointing forward (90, a thrown blade seen edge-on).
	// How far and how fast it flies are NOT here: they are the wave's own
	// (katana_wave_range, katana_wave_full_range, katana_wave_speed, server
	// cvars in dlls/game.cpp), read by name, so the look cannot drift from
	// the damage.
	CVAR_CREATE("katana_arc", "1", 0);
	CVAR_CREATE("katana_arc_radius", "70", 0);
	CVAR_CREATE("katana_arc_sweep", "150", 0);
	CVAR_CREATE("katana_arc_roll", "30", 0);
	CVAR_CREATE("katana_arc_lean", "90", 0);
	// Cleave's air shock (EV_Cleave, ev_hldm.cpp).  How many quads the bow is
	// drawn with -- too few and the texture reads as a row of tiles; how
	// long the bow takes to cross the region, whatever its radius, in
	// seconds (0.25 was the first guess and visibly trailed the hit, which
	// lands at the swing); and the delay between the right end leaving the
	// weapon and the left end, which is what makes it cross the arc like the
	// swing rather than ring out of it.  Seconds.
	CVAR_CREATE("cleave_wave_segments", "32", 0);
	CVAR_CREATE("cleave_wave_time", "0.12", 0);
	CVAR_CREATE("cleave_wave_lag", "0.04", 0);
	// The band's height in units at the far edge; it grows to that from
	// about a third of it as it travels.  14 read as heavy, 2 is a line.
	CVAR_CREATE("cleave_wave_height", "2", 0);
	// The blade lights up on the swing: a dynamic light at the hand, and the
	// blade itself going HOT -- the viewmodel's hot skin family, whose blade
	// texture is drawn additive.  Life in seconds; 0 turns each off.  The
	// light decays over its life.  The hot skin holds, then cools into the
	// cold one over the last katana_glow_fade seconds of its life (0 for the
	// old hard switch); the crossfade is StudioModelRenderer's cooling pass.
	CVAR_CREATE("katana_glow_light", "3", 0);
	CVAR_CREATE("katana_glow_hot", "0.7", 0);
	CVAR_CREATE("katana_glow_fade", "0.5", 0);
	// The swing trail (katana_trail.cpp): the ribbon the blade sweeps, in
	// first person.  Life is how long a sample of the blade stays before it
	// has faded, in seconds, so it sets the trail's length; 0.12 was the
	// first guess against a half-second swing.  Taper is how much of the
	// blade's length the ribbon's inner edge has lost at the tail, 0 for a
	// band as wide as the blade all the way, 1 for a tail that narrows to
	// the point's path.  katana_trail 0 turns it off.
	// Speed is the point's speed through view space, in units a second, at
	// which the ribbon is full; nothing is drawn below half of it, so the
	// ribbon belongs to the cut and thins away in the recovery.  The cut
	// runs 300 to 700, the recovery 70 to 220 (measured on the crowbar's
	// animations); 300 is the first guess.  0 draws at full strength always.
	CVAR_CREATE("katana_trail", "1", 0);
	CVAR_CREATE("katana_trail_life", "0.12", 0);
	CVAR_CREATE("katana_trail_taper", "0.6", 0);
	CVAR_CREATE("katana_trail_speed", "300", 0);
	// The radius of the dynamic light each progression pickup carries so it
	// glows in the dark (cl_dll/entity.cpp, ProgressionLight).  A first guess;
	// 0 turns the lights off.
	CVAR_CREATE("progression_light", "100", 0);
	// Prints what the Suit Variant actually is, frame by frame: the raw skin
	// off the local player's entity state, and what the HUD made of it.  Here
	// because the value travels a route nothing else in this mod uses -- the
	// player's own entity state -- and two things about that route have to be
	// watched rather than assumed: that it reaches the client in single player
	// at all, and that it survives a changelevel.
	m_pCvarSuitDebug = CVAR_CREATE("cl_suit_debug", "0", 0);
	// Inventory Grid Icons. Fit: 1 scales each sprite to the Entry's Footprint
	// through SPR_DrawGeneric, so it looks the same at every resolution; 0 is
	// the old native-size draw, kept for comparison. Blend applies only to an
	// Entry still on its HUD sprite: 0 additive (the HUD's own look), 1
	// alpha-blended. A real Icon is always alpha-blended.
	CVAR_CREATE("inv_icon_fit", "1", 0);
	CVAR_CREATE("inv_icon_blend", "0", 0);
	// Gap between a fitted Icon and its Footprint's edge, as a share of the
	// Footprint's height. Tuned by eye against the first Icon (the katana).
	CVAR_CREATE("inv_icon_pad", "0.05", 0);
	// Prints each Inventory icon load and, once a second, the scaled draw's
	// parameters, so a blank tile can be told apart: not loaded, or loaded
	// and drawn invisibly.
	CVAR_CREATE("inv_icon_debug", "0", 0);
	// Force the Skill Tree's grid to at least this many columns and rows,
	// drawing a ghost cell wherever no node is, so a layout the Routes will
	// need (7x5, 9x4) can be judged at a real resolution before the nodes
	// exist. 0 is off: the grid is whatever k_SkillDefs places.
	CVAR_CREATE("skilltree_preview_cols", "0", 0);
	CVAR_CREATE("skilltree_preview_rows", "0", 0);
	// The grid step in pixels at full scale, both axes; 0 is the designed
	// value (k_Step). For judging node spacing by eye against a preview grid.
	CVAR_CREATE("skilltree_step", "0", 0);
	// 1 shows the board's region washes (docs/systems/SKILL_PANEL.md, "Regions"), 0
	// hides them, so "faint enough" can be judged with and without.
	CVAR_CREATE("skilltree_wash", "1", 0);
	// Prints, once per second per distinct sprite, the numbers each node icon
	// was drawn with, and every lookup that failed. inv_icon_debug's shape.
	CVAR_CREATE("skilltree_icon_debug", "0", 0);
	// Highlights any prerequisite edge whose two ends are not grid-adjacent
	// (see docs/systems/SKILL_TREE_ag.md, "The matrix") -- the mistake a ~180-row,
	// hand-placed table will eventually make. Off by default; when on it
	// draws the offending edge thick and red and lists it to the console
	// once, not every frame.
	CVAR_CREATE("cl_autowepswitch", "1", FCVAR_ARCHIVE | FCVAR_USERINFO);
	default_fov = CVAR_CREATE("default_fov", "90", FCVAR_ARCHIVE);
	m_pCvarStealMouse = CVAR_CREATE("hud_capturemouse", "1", FCVAR_ARCHIVE);
	m_pCvarDraw = CVAR_CREATE("hud_draw", "1", FCVAR_ARCHIVE);
	cl_lw = gEngfuncs.pfnGetCvarPointer("cl_lw");
	cl_rollangle = CVAR_CREATE("cl_rollangle", "2.0", FCVAR_ARCHIVE);
	cl_rollspeed = CVAR_CREATE("cl_rollspeed", "200", FCVAR_ARCHIVE);
	cl_bobtilt = CVAR_CREATE("cl_bobtilt", "0", FCVAR_ARCHIVE);
	r_decals = gEngfuncs.pfnGetCvarPointer("r_decals");

	m_pSpriteList = NULL;

	// Clear any old HUD list
	if (m_pHudList)
	{
		HUDLIST* pList;
		while (m_pHudList)
		{
			pList = m_pHudList;
			m_pHudList = m_pHudList->pNext;
			free(pList);
		}
		m_pHudList = NULL;
	}

	// In case we get messages before the first update -- time will be valid
	m_flTime = 1.0;

	// FIRST, deliberately. AddHudElem appends, so Init order is draw order and
	// later elements land on top. The Pulse draws a full-screen tint while a
	// Shield stands; registering it here keeps every other readout legible
	// above that tint instead of being washed out by it.
	m_Pulse.Init();

	m_Ammo.Init();
	m_Health.Init();
	m_SayText.Init();
	m_Spectator.Init();
	m_Geiger.Init();
	m_Train.Init();
	m_Battery.Init();
	m_Flash.Init();
	m_Message.Init();
	m_StatusBar.Init();
	m_DeathNotice.Init();
	m_AmmoSecondary.Init();
	m_TextMessage.Init();
	m_StatusIcons.Init();
	m_PickupPrompt.Init();
	// No ordering dependency: the Concealment icon lays itself out from
	// m_Pulse.RightEdge() at draw time, not from anything Init sets up.
	m_Conceal.Init();
	// Lays itself out from m_Conceal.RightEdge() at draw time, like the above.
	m_Dash.Init();
	GetClientVoiceMgr()->Init(&g_VoiceStatusHelper, (vgui::Panel**)&gViewPort);

	m_Menu.Init();

	MsgFunc_ResetHUD(0, 0, NULL);

#ifdef STEAM_RICH_PRESENCE
	gEngfuncs.pfnClientCmd("richpresence_gamemode\n"); // reset
	gEngfuncs.pfnClientCmd("richpresence_update\n");
#endif
}

// CHud destructor
// cleans up memory allocated for m_rg* arrays
CHud::~CHud()
{
	delete[] m_rghSprites;
	delete[] m_rgrcRects;
	delete[] m_rgszSpriteNames;

	if (m_pHudList)
	{
		HUDLIST* pList;
		while (m_pHudList)
		{
			pList = m_pHudList;
			m_pHudList = m_pHudList->pNext;
			free(pList);
		}
		m_pHudList = NULL;
	}
}

// GetSpriteIndex()
// searches through the sprite list loaded from hud.txt for a name matching SpriteName
// returns an index into the gHUD.m_rghSprites[] array
// returns 0 if sprite not found
//=========================================================
// The Suit Variant, client side
//
// The server keeps the variant in the player's pev->skin.  That is not a
// field of ours: the engine saves it with the entity and networks it in
// entity state (entity_state_player_t carries skin, network/delta.lst), so
// the suit costs no new save field and no new user message.  Here it comes
// back off the local player once a frame.
//
// It is read rather than remembered so that a changelevel, a load, or a
// second suit taken anywhere needs no notification of its own -- the next
// frame simply reads the new value.
//=========================================================
void CHud::UpdateSuitVariant()
{
	cl_entity_t* player = gEngfuncs.GetLocalPlayer();

	// Null between levels and in the menu. Keeping the last value beats
	// flashing back to cyan for a frame on the way through a transition.
	if (player == nullptr)
		return;

	m_iSuitVariant = SuitVariantClamp(player->curstate.skin);
}

unsigned long CHud::SuitColour() const
{
	const SuitVariantDef& v = GetSuitVariant(m_iSuitVariant);
	return ((unsigned long)v.r << 16) | ((unsigned long)v.g << 8) | (unsigned long)v.b;
}

unsigned long CHud::SuitColourDim() const
{
	const SuitVariantDef& v = GetSuitVariant(m_iSuitVariant);
	auto dim = [](unsigned char c) -> unsigned long { return (unsigned long)(c * 78 / 100); };
	return (dim(v.r) << 16) | (dim(v.g) << 8) | dim(v.b);
}

unsigned long CHud::SuitColourLit() const
{
	const SuitVariantDef& v = GetSuitVariant(m_iSuitVariant);
	// Toward white rather than simply brighter: the accents are already at or
	// near full in one channel, so a multiply would change nothing.
	auto lit = [](unsigned char c) -> unsigned long { return (unsigned long)(c + (255 - c) * 40 / 100); };
	return (lit(v.r) << 16) | (lit(v.g) << 8) | lit(v.b);
}

unsigned long CHud::SuitColourOff() const
{
	const SuitVariantDef& v = GetSuitVariant(m_iSuitVariant);

	// Halfway to its own grey, then darkened -- so a switched-off control reads
	// as the same colour with the life taken out of it, rather than as a
	// different colour.  This is what 120,100,60 was to the old amber.
	const int lum = (v.r * 30 + v.g * 59 + v.b * 11) / 100;
	auto off = [lum](unsigned char c) -> unsigned long {
		return (unsigned long)(((c + lum) / 2) * 45 / 100);
	};
	return (off(v.r) << 16) | (off(v.g) << 8) | off(v.b);
}

int CHud::GetSpriteIndex(const char* SpriteName)
{
	// look through the loaded sprite name list for SpriteName
	for (int i = 0; i < m_iSpriteCount; i++)
	{
		if (strncmp(SpriteName, m_rgszSpriteNames + (i * MAX_SPRITE_NAME_LENGTH), MAX_SPRITE_NAME_LENGTH) == 0)
			return i;
	}

	return -1; // invalid sprite
}

void CHud::VidInit()
{
	m_scrinfo.iSize = sizeof(m_scrinfo);
	GetScreenInfo(&m_scrinfo);

	// ----------
	// Load Sprites
	// ---------
	//	m_hsprFont = LoadSprite("sprites/%d_font.spr");

	m_hsprLogo = 0;
	m_hsprCursor = 0;

	if (ScreenWidth > 2560 && ScreenHeight > 1600)
		m_iRes = 2560;
	else if (ScreenWidth >= 1280 && ScreenHeight > 720)
		m_iRes = 1280;
	else if (ScreenWidth >= 640)
		m_iRes = 640;
	else
		m_iRes = 320;

	// Only load this once
	if (!m_pSpriteList)
	{
		// we need to load the hud.txt, and all sprites within
		m_pSpriteList = SPR_GetList("sprites/hud.txt", &m_iSpriteCountAllRes);

		if (m_pSpriteList)
		{
			// count the number of sprites of the appropriate res
			m_iSpriteCount = 0;
			client_sprite_t* p = m_pSpriteList;
			int j;
			for (j = 0; j < m_iSpriteCountAllRes; j++)
			{
				if (p->iRes == m_iRes)
					m_iSpriteCount++;
				p++;
			}

			// allocated memory for sprite handle arrays
			m_rghSprites = new HSPRITE[m_iSpriteCount];
			m_rgrcRects = new Rect[m_iSpriteCount];
			m_rgszSpriteNames = new char[m_iSpriteCount * MAX_SPRITE_NAME_LENGTH];

			p = m_pSpriteList;
			int index = 0;
			for (j = 0; j < m_iSpriteCountAllRes; j++)
			{
				if (p->iRes == m_iRes)
				{
					char sz[256];
					sprintf(sz, "sprites/%s.spr", p->szSprite);
					m_rghSprites[index] = SPR_Load(sz);
					m_rgrcRects[index] = p->rc;
					strncpy(&m_rgszSpriteNames[index * MAX_SPRITE_NAME_LENGTH], p->szName, MAX_SPRITE_NAME_LENGTH);

					index++;
				}

				p++;
			}
		}
	}
	else
	{
		// we have already have loaded the sprite reference from hud.txt, but
		// we need to make sure all the sprites have been loaded (we've gone through a transition, or loaded a save game)
		client_sprite_t* p = m_pSpriteList;
		int index = 0;
		for (int j = 0; j < m_iSpriteCountAllRes; j++)
		{
			if (p->iRes == m_iRes)
			{
				char sz[256];
				sprintf(sz, "sprites/%s.spr", p->szSprite);
				m_rghSprites[index] = SPR_Load(sz);
				index++;
			}

			p++;
		}
	}

	// assumption: number_1, number_2, etc, are all listed and loaded sequentially
	m_HUD_number_0 = GetSpriteIndex("number_0");

	m_iFontHeight = m_rgrcRects[m_HUD_number_0].bottom - m_rgrcRects[m_HUD_number_0].top;

	m_Ammo.VidInit();
	m_Health.VidInit();
	m_Spectator.VidInit();
	m_Geiger.VidInit();
	m_Train.VidInit();
	m_Battery.VidInit();
	m_Flash.VidInit();
	m_Message.VidInit();
	m_StatusBar.VidInit();
	m_DeathNotice.VidInit();
	m_SayText.VidInit();
	m_Menu.VidInit();
	m_AmmoSecondary.VidInit();
	m_TextMessage.VidInit();
	m_StatusIcons.VidInit();
	m_PickupPrompt.VidInit();
	m_Pulse.VidInit();
	m_Dash.VidInit();

	// VidInit is called BY NAME, not by walking m_pHudList the way Draw and
	// Reset are -- so a new HUD element must be added here as well as to
	// CHud::Init, or it silently never gets one. The Concealment icon was
	// invisible for exactly that reason: its sprite rect is fetched here, and
	// Draw returns early without it.
	m_Conceal.VidInit();
	GetClientVoiceMgr()->VidInit();
}

bool CHud::MsgFunc_Logo(const char* pszName, int iSize, void* pbuf)
{
	BEGIN_READ(pbuf, iSize);

	// update Train data
	m_iLogo = READ_BYTE();

	return true;
}

float g_lastFOV = 0.0;

/*
============
COM_FileBase
============
*/
// Extracts the base name of a file (no path, no extension, assumes '/' as path separator)
void COM_FileBase(const char* in, char* out)
{
	int len, start, end;

	len = strlen(in);

	// scan backward for '.'
	end = len - 1;
	while (0 != end && in[end] != '.' && in[end] != '/' && in[end] != '\\')
		end--;

	if (in[end] != '.') // no '.', copy to end
		end = len - 1;
	else
		end--; // Found ',', copy to left of '.'


	// Scan backward for '/'
	start = len - 1;
	while (start >= 0 && in[start] != '/' && in[start] != '\\')
		start--;

	if (in[start] != '/' && in[start] != '\\')
		start = 0;
	else
		start++;

	// Length of new sting
	len = end - start + 1;

	// Copy partial string
	strncpy(out, &in[start], len);
	// Terminate it
	out[len] = 0;
}

/*
=================
HUD_IsGame

=================
*/
bool HUD_IsGame(const char* game)
{
	const char* gamedir;
	char gd[1024];

	gamedir = gEngfuncs.pfnGetGameDirectory();
	if (gamedir && '\0' != gamedir[0])
	{
		COM_FileBase(gamedir, gd);
		if (!stricmp(gd, game))
			return true;
	}
	return false;
}

/*
=====================
HUD_GetFOV

Returns last FOV
=====================
*/
float HUD_GetFOV()
{
	if (0 != gEngfuncs.pDemoAPI->IsRecording())
	{
		// Write it
		int i = 0;
		unsigned char buf[100];

		// Active
		*(float*)&buf[i] = g_lastFOV;
		i += sizeof(float);

		Demo_WriteBuffer(TYPE_ZOOM, i, buf);
	}

	if (0 != gEngfuncs.pDemoAPI->IsPlayingback())
	{
		g_lastFOV = g_demozoom;
	}
	return g_lastFOV;
}

bool CHud::MsgFunc_SetFOV(const char* pszName, int iSize, void* pbuf)
{
	BEGIN_READ(pbuf, iSize);

	int newfov = READ_BYTE();
	int def_fov = CVAR_GET_FLOAT("default_fov");

	//Weapon prediction already takes care of changing the fog. ( g_lastFOV ).
	//But it doesn't restore correctly so this still needs to be used
	/*
	if ( cl_lw && cl_lw->value )
		return 1;
		*/

	g_lastFOV = newfov;

	if (newfov == 0)
	{
		m_iFOV = def_fov;
	}
	else
	{
		m_iFOV = newfov;
	}

	// the clients fov is actually set in the client data update section of the hud

	// Set a new sensitivity
	if (m_iFOV == def_fov)
	{
		// reset to saved sensitivity
		m_flMouseSensitivity = 0;
	}
	else
	{
		// set a new sensitivity that is proportional to the change from the FOV default
		m_flMouseSensitivity = IN_GetMouseSensitivity() * ((float)newfov / (float)def_fov) * CVAR_GET_FLOAT("zoom_sensitivity_ratio");
	}

	return true;
}


void CHud::AddHudElem(CHudBase* phudelem)
{
	HUDLIST *pdl, *ptemp;

	//phudelem->Think();

	if (!phudelem)
		return;

	pdl = (HUDLIST*)malloc(sizeof(HUDLIST));
	if (!pdl)
		return;

	memset(pdl, 0, sizeof(HUDLIST));
	pdl->p = phudelem;

	if (!m_pHudList)
	{
		m_pHudList = pdl;
		return;
	}

	ptemp = m_pHudList;

	while (ptemp->pNext)
		ptemp = ptemp->pNext;

	ptemp->pNext = pdl;
}

float CHud::GetSensitivity()
{
	return m_flMouseSensitivity;
}
