/***
 *
 *	Copyright (c) 1999, Valve LLC. All rights reserved.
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
//  hud.h
//
// class CHud declaration
//
// CHud handles the message, calculation, and drawing the HUD
//

#pragma once

#define RGB_YELLOWISH 0x00FFA000 // 255,160,0
#define RGB_REDISH 0x00FF1010	 // 255,160,0
#define RGB_GREENISH 0x0000A000	 // 0,160,0

// The colour the suit draws its own readouts in -- what RGB_YELLOWISH was
// before the suit had a colour to follow.  A function rather than a constant
// because it changes with the Suit Variant; it is read at every draw, which
// is what the HUD already did with RGB_YELLOWISH.
//
// The STATE colours above stay constants on purpose: red for low health and
// for a Spotted player carries meaning the suit colour must not override.
#define RGB_SUIT (gHUD.SuitColour())
#define RGB_SUIT_DIM (gHUD.SuitColourDim())
#define RGB_SUIT_LIT (gHUD.SuitColourLit())
#define RGB_SUIT_OFF (gHUD.SuitColourOff())

#include "common_types.h"
#include "cl_dll.h"
#include "ammo.h"

#define DHN_DRAWZERO 1
#define DHN_2DIGITS 2
#define DHN_3DIGITS 4
#define MIN_ALPHA 100

#define HUDELEM_ACTIVE 1

typedef struct
{
	int x, y;
} POSITION;

#include "global_consts.h"

typedef struct
{
	unsigned char r, g, b, a;
} RGBA;

typedef struct cvar_s cvar_t;


#define HUD_ACTIVE 1
#define HUD_INTERMISSION 2

#define MAX_PLAYER_NAME_LENGTH 32

#define MAX_MOTD_LENGTH 1536

//
//-----------------------------------------------------
//
class CHudBase
{
public:
	POSITION m_pos;
	int m_type;
	int m_iFlags; // active, moving,
	virtual ~CHudBase() {}
	virtual bool Init() { return false; }
	virtual bool VidInit() { return false; }
	virtual bool Draw(float flTime) { return false; }
	virtual void Think() {}
	virtual void Reset() {}
	virtual void InitHUDData() {} // called every time a server is connected to
};

struct HUDLIST
{
	CHudBase* p;
	HUDLIST* pNext;
};



//
//-----------------------------------------------------
//
#include "voice_status.h" // base voice handling class
#include "hud_spectator.h"


//
//-----------------------------------------------------
//
class CHudAmmo : public CHudBase
{
public:
	bool Init() override;
	bool VidInit() override;
	bool Draw(float flTime) override;
	void Think() override;
	void Reset() override;
	bool DrawWList(float flTime);
	bool MsgFunc_CurWeapon(const char* pszName, int iSize, void* pbuf);
	bool MsgFunc_WeaponList(const char* pszName, int iSize, void* pbuf);
	bool MsgFunc_AmmoX(const char* pszName, int iSize, void* pbuf);
	bool MsgFunc_AmmoPickup(const char* pszName, int iSize, void* pbuf);
	bool MsgFunc_WeapPickup(const char* pszName, int iSize, void* pbuf);
	bool MsgFunc_ItemPickup(const char* pszName, int iSize, void* pbuf);
	bool MsgFunc_HideWeapon(const char* pszName, int iSize, void* pbuf);
	bool MsgFunc_Inventory(const char* pszName, int iSize, void* pbuf);
	bool MsgFunc_SkillTree(const char* pszName, int iSize, void* pbuf);
	bool MsgFunc_SkillStats(const char* pszName, int iSize, void* pbuf);
	bool MsgFunc_Records(const char* pszName, int iSize, void* pbuf);
	bool MsgFunc_RecordRead(const char* pszName, int iSize, void* pbuf);

	void SlotInput(int iSlot);
	void UserCmd_Slot1();
	void UserCmd_Slot2();
	void UserCmd_Slot3();
	void UserCmd_Slot4();
	void UserCmd_Slot5();
	void UserCmd_Slot6();
	void UserCmd_Slot7();
	void UserCmd_Slot8();
	void UserCmd_Slot9();
	void UserCmd_Slot10();
	void UserCmd_Close();
	void UserCmd_NextWeapon();
	void UserCmd_PrevWeapon();

private:
	float m_fFade;
	RGBA m_rgba;
	WEAPON* m_pWeapon;
	int m_HUD_bucket0;
	int m_HUD_selection;
};

//
//-----------------------------------------------------
//

class CHudAmmoSecondary : public CHudBase
{
public:
	bool Init() override;
	bool VidInit() override;
	void Reset() override;
	bool Draw(float flTime) override;

	bool MsgFunc_SecAmmoVal(const char* pszName, int iSize, void* pbuf);
	bool MsgFunc_SecAmmoIcon(const char* pszName, int iSize, void* pbuf);

private:
	enum
	{
		MAX_SEC_AMMO_VALUES = 4
	};

	int m_HUD_ammoicon; // sprite indices
	int m_iAmmoAmounts[MAX_SEC_AMMO_VALUES];
	float m_fFade;
};


#include "health.h"


#define FADE_TIME 100


//
//-----------------------------------------------------
//
class CHudGeiger : public CHudBase
{
public:
	bool Init() override;
	bool VidInit() override;
	bool Draw(float flTime) override;
	bool MsgFunc_Geiger(const char* pszName, int iSize, void* pbuf);

private:
	int m_iGeigerRange;
};

//
//-----------------------------------------------------
//
class CHudTrain : public CHudBase
{
public:
	bool Init() override;
	bool VidInit() override;
	bool Draw(float flTime) override;
	bool MsgFunc_Train(const char* pszName, int iSize, void* pbuf);

private:
	HSPRITE m_hSprite;
	int m_iPos;
};

//
//-----------------------------------------------------
//
class CHudStatusBar : public CHudBase
{
public:
	bool Init() override;
	bool VidInit() override;
	bool Draw(float flTime) override;
	void Reset() override;
	void ParseStatusString(int line_num);

	bool MsgFunc_StatusText(const char* pszName, int iSize, void* pbuf);
	bool MsgFunc_StatusValue(const char* pszName, int iSize, void* pbuf);

protected:
	enum
	{
		MAX_STATUSTEXT_LENGTH = 128,
		MAX_STATUSBAR_VALUES = 8,
		MAX_STATUSBAR_LINES = 3,
	};

	char m_szStatusText[MAX_STATUSBAR_LINES][MAX_STATUSTEXT_LENGTH]; // a text string describing how the status bar is to be drawn
	char m_szStatusBar[MAX_STATUSBAR_LINES][MAX_STATUSTEXT_LENGTH];	 // the constructed bar that is drawn
	int m_iStatusValues[MAX_STATUSBAR_VALUES];						 // an array of values for use in the status bar

	bool m_bReparseString; // set to true whenever the m_szStatusBar needs to be recalculated

	// an array of colors...one color for each line
	float* m_pflNameColors[MAX_STATUSBAR_LINES];
};

struct extra_player_info_t
{
	short frags;
	short deaths;
	short playerclass;
	short health; // UNUSED currently, spectator UI would like this
	bool dead;	  // UNUSED currently, spectator UI would like this
	short teamnumber;
	char teamname[MAX_TEAM_NAME];
};

struct team_info_t
{
	char name[MAX_TEAM_NAME];
	short frags;
	short deaths;
	short ping;
	short packetloss;
	bool ownteam;
	short players;
	bool already_drawn;
	bool scores_overriden;
	int teamnumber;
};

#include "player_info.h"

//
//-----------------------------------------------------
//
class CHudDeathNotice : public CHudBase
{
public:
	bool Init() override;
	void InitHUDData() override;
	bool VidInit() override;
	bool Draw(float flTime) override;
	bool MsgFunc_DeathMsg(const char* pszName, int iSize, void* pbuf);

private:
	int m_HUD_d_skull; // sprite index of skull icon
};

//
//-----------------------------------------------------
//
class CHudMenu : public CHudBase
{
public:
	bool Init() override;
	void InitHUDData() override;
	bool VidInit() override;
	void Reset() override;
	bool Draw(float flTime) override;
	bool MsgFunc_ShowMenu(const char* pszName, int iSize, void* pbuf);

	void SelectMenuItem(int menu_item);

	bool m_fMenuDisplayed;
	int m_bitsValidSlots;
	float m_flShutoffTime;
	bool m_fWaitingForMore;
};

//
//-----------------------------------------------------
//
class CHudSayText : public CHudBase
{
public:
	bool Init() override;
	void InitHUDData() override;
	bool VidInit() override;
	bool Draw(float flTime) override;
	bool MsgFunc_SayText(const char* pszName, int iSize, void* pbuf);
	void SayTextPrint(const char* pszBuf, int iBufSize, int clientIndex = -1);
	void EnsureTextFitsInOneLineAndWrapIfHaveTo(int line);
	friend class CHudSpectator;

private:
	struct cvar_s* m_HUD_saytext;
	struct cvar_s* m_HUD_saytext_time;
	struct cvar_s* m_con_color;
};

//
//-----------------------------------------------------
//
class CHudBattery : public CHudBase
{
public:
	bool Init() override;
	bool VidInit() override;
	bool Draw(float flTime) override;
	bool MsgFunc_Battery(const char* pszName, int iSize, void* pbuf);

	// Current armour, for the Inventory Panel's Status page.
	int Armor() const { return m_iBat; }

private:
	HSPRITE m_hSprite1;
	HSPRITE m_hSprite2;
	Rect* m_prc1;
	Rect* m_prc2;
	int m_iBat;
	int m_iBatMax;
	float m_fFade;
	int m_iHeight; // width of the battery innards
};


//
//-----------------------------------------------------
//
class CHudFlashlight : public CHudBase
{
public:
	bool Init() override;
	bool VidInit() override;
	bool Draw(float flTime) override;
	void Reset() override;
	bool MsgFunc_Flashlight(const char* pszName, int iSize, void* pbuf);
	bool MsgFunc_FlashBat(const char* pszName, int iSize, void* pbuf);

private:
	// Night Vision (docs/systems/SKILL_TREE_ag.md, "The Night Vision Module"): the
	// full-screen noise overlay and the eye-level dlight that make the dark
	// readable, since the device itself puts no light in the world.
	void DrawNightVision();

	HSPRITE m_hSprite1;
	HSPRITE m_hSprite2;
	HSPRITE m_hBeam;
	Rect* m_prc1;
	Rect* m_prc2;
	Rect* m_prcBeam;
	float m_flBat;
	int m_iBat;
	bool m_fOn;
	int m_iMode = 0; // gmsgFlashlight's third byte: 0 flashlight, 1 night vision
	float m_fFade;
	int m_iWidth; // width of the battery innards

	HSPRITE m_hNightVisionOverlay = 0; // sprites/of_nv_b.spr, tiled across the screen
	struct cvar_s* m_pCvarNvOverlay = nullptr;	   // alpha of the overlay, 0 turns it off
	struct cvar_s* m_pCvarNvLightRadius = nullptr; // radius of the eye-level dlight
};

//
//-----------------------------------------------------
//
const int maxHUDMessages = 16;
struct message_parms_t
{
	client_textmessage_t* pMessage;
	float time;
	int x, y;
	int totalWidth, totalHeight;
	int width;
	int lines;
	int lineLength;
	int length;
	int r, g, b;
	int text;
	int fadeBlend;
	float charTime;
	float fadeTime;
};

//
//-----------------------------------------------------
//

class CHudTextMessage : public CHudBase
{
public:
	bool Init() override;
	static char* LocaliseTextString(const char* msg, char* dst_buffer, int buffer_size);
	static char* BufferedLocaliseTextString(const char* msg);
	const char* LookupString(const char* msg_name, int* msg_dest = NULL);
	bool MsgFunc_TextMsg(const char* pszName, int iSize, void* pbuf);
};

//
//-----------------------------------------------------
//

class CHudMessage : public CHudBase
{
public:
	bool Init() override;
	bool VidInit() override;
	bool Draw(float flTime) override;
	bool MsgFunc_HudText(const char* pszName, int iSize, void* pbuf);
	bool MsgFunc_HudTextPro(const char* pszName, int iSize, void* pbuf);
	bool MsgFunc_GameTitle(const char* pszName, int iSize, void* pbuf);

	float FadeBlend(float fadein, float fadeout, float hold, float localTime);
	int XPosition(float x, int width, int lineWidth);
	int YPosition(float y, int height);

	void MessageAdd(const char* pName, float time);
	void MessageAdd(client_textmessage_t* newMessage);
	void MessageDrawScan(client_textmessage_t* pMessage, float time);
	void MessageScanStart();
	void MessageScanNextChar();
	void Reset() override;

private:
	client_textmessage_t* m_pMessages[maxHUDMessages];
	float m_startTime[maxHUDMessages];
	message_parms_t m_parms;
	float m_gameTitleTime;
	client_textmessage_t* m_pGameTitle;

	int m_HUD_title_life;
	int m_HUD_title_half;
	bool m_bEndAfterMessage;
};

//
//-----------------------------------------------------
//
#define MAX_SPRITE_NAME_LENGTH 24

//
//-----------------------------------------------------
// The Prompt: names what the crosshair is over and what a use press does to
// it -- a pickup (the Pickup Prompt), or any ordinary usable entity.
// Driven entirely by the server (see UpdatePickupPrompt); the client only
// resolves the ids into display text.
//
class CHudPickupPrompt : public CHudBase
{
public:
	bool Init() override;
	bool VidInit() override;
	void Reset() override;
	bool Draw(float flTime) override;
	bool MsgFunc_PickupHint(const char* pszName, int iSize, void* pbuf);

private:
	int m_iKind = 0; // EEntryKind; 0 means nothing is being looked at
	int m_iId = 0;   // WeaponId or EItemTypeId
	int m_iClass = 0; // EPromptClass; set when the thing is used rather than taken

	// The mapper's prompt_title / prompt_action for this entity, empty when
	// it has none. The only strings the Prompt receives rather than resolves.
	char m_szTitle[64] = {};
	char m_szAction[64] = {};
};

//
//-----------------------------------------------------
//
// The Pulse readiness bar. The server sends state changes only; the fill
// between them is driven by the client clock. See cl_dll/hud_pulse.cpp.
//
class CHudPulse : public CHudBase
{
public:
	bool Init() override;
	bool VidInit() override;
	void Reset() override;
	bool Draw(float flTime) override;
	bool MsgFunc_Pulse(const char* pszName, int iSize, void* pbuf);
	bool MsgFunc_Matrix(const char* pszName, int iSize, void* pbuf);
	// A blow the Shield turned away, and where from.  Painted on the drawn
	// Shield by pulse_shield.cpp; this element only owns the wire.
	bool MsgFunc_PulseHit(const char* pszName, int iSize, void* pbuf);

	// Right edge of the Pulse icon and its charge bar, in screen pixels.
	// Anything laid out after the Pulse -- the Concealment icon -- starts from
	// here rather than repeating the arithmetic, so it cannot drift when the
	// Pulse moves.
	int RightEdge() const;

	// The Defense Matrix stands, as the server last said.  The armour readout
	// tints on it (CHudBattery); this element draws its bar and the edge tint.
	bool MatrixUp() const;

private:
	int m_iState = 0;         // EPulseState, mirrored from the server
	float m_flStateStart = 0; // client time the current state began
	float m_flStateEnd = 0;   // client time it is due to end

	int m_iMatrixState = 0;         // EMatrixState, from gmsgMatrix, sent on change
	float m_flMatrixStateStart = 0; // client time it began
	float m_flMatrixStateEnd = 0;   // client time it is due to end

	struct cvar_s* m_pCvarMatrixTint = nullptr;
	struct cvar_s* m_pCvarMatrixTintWidth = nullptr;

	// The Matrix bar sits right of the Pulse's; drawn only for a player who
	// holds the Skill, and RightEdge grows by it then.
	bool MatrixBarShown() const;
	void DrawMatrixTint() const;

	// Icon, borrowed from the armour readout. Handle is fetched lazily in
	// Draw because the sprites are not loaded yet at VidInit time -- see
	// CHudBattery for the same dance.
	HSPRITE m_hSprite = 0;
	Rect* m_prc = nullptr;
	int m_iHeight = 0;

	struct cvar_s* m_pCvarTint = nullptr;

	// Layout, shared by Draw and RightEdge.
	int IconX() const;
	static int BarWidth(int spriteW);
};

//
//-----------------------------------------------------
//
// The Concealment readout: an icon in the suit cluster after the Pulse, tinted
// by how noticed the player is. The server sends threshold crossings only.
// See cl_dll/hud_conceal.cpp and dlls/perception.cpp.
//
class CHudConceal : public CHudBase
{
public:
	bool Init() override;
	bool VidInit() override;
	void Reset() override;
	bool Draw(float flTime) override;
	bool MsgFunc_Conceal(const char* pszName, int iSize, void* pbuf);

	// Right edge of the Concealment icon, for the Dash readout after it.
	// The slot is kept whether or not the icon is drawing this frame, so the
	// Dash does not jump sideways when hud_conceal is off or the suit is new.
	int RightEdge() const;

private:
	int m_iState = 0;		  // EConcealState, mirrored from the server
	float m_flStateStart = 0; // client time the current state began

	struct cvar_s* m_pCvarEnable = nullptr;

	// Placeholder icon. Handle fetched lazily in Draw, as CHudBattery and
	// CHudPulse do, because the sprites are not loaded yet at VidInit time.
	HSPRITE m_hSprite = 0;
	Rect* m_prc = nullptr;

	// The suit icon's size, which this lines up against -- the placeholder is
	// a different size from the readouts it sits beside.
	int m_iSuitWidth = 0;
	int m_iSuitHeight = 0;
};

//
//-----------------------------------------------------
//
// The Dash charges: one bar per charge after the Concealment icon, full when
// ready, filling while it comes back.  Everything is read from physinfo,
// which the server already keeps current for the movement code, so there is
// no message.  See cl_dll/hud_dash.cpp and CBasePlayer::DashSync.
//
class CHudDash : public CHudBase
{
public:
	bool Init() override;
	bool VidInit() override;
	void Reset() override;
	bool Draw(float flTime) override;

private:
	int m_iLastReady = -1;	   // charges ready last frame; -1 before the first
	float m_flRefillStart = 0; // client time the charge coming back started

	int m_iSuitWidth = 0;
	int m_iSuitHeight = 0;
};

class CHudStatusIcons : public CHudBase
{
public:
	bool Init() override;
	bool VidInit() override;
	void Reset() override;
	bool Draw(float flTime) override;
	bool MsgFunc_StatusIcon(const char* pszName, int iSize, void* pbuf);

	enum
	{
		MAX_ICONSPRITENAME_LENGTH = MAX_SPRITE_NAME_LENGTH,
		MAX_ICONSPRITES = 4,
	};


	// had to make these public so CHud could access them (to enable concussion icon)
	// could use a friend declaration instead...
	void EnableIcon(const char* pszIconName, unsigned char red, unsigned char green, unsigned char blue);
	void DisableIcon(const char* pszIconName);

private:
	typedef struct
	{
		char szSpriteName[MAX_ICONSPRITENAME_LENGTH];
		HSPRITE spr;
		Rect rc;
		unsigned char r, g, b;
	} icon_sprite_t;

	icon_sprite_t m_IconList[MAX_ICONSPRITES];
};

//
//-----------------------------------------------------
//


class CHud
{
private:
	HUDLIST* m_pHudList;
	HSPRITE m_hsprLogo;
	int m_iLogo;
	client_sprite_t* m_pSpriteList;
	int m_iSpriteCount;
	int m_iSpriteCountAllRes;
	float m_flMouseSensitivity;
	int m_iConcussionEffect;

public:
	int KeyInput(int down, int keynum, const char* pszCurrentBinding);
	void DrawTabPanel();

	bool m_bTabPanelOpen;
	HSPRITE m_hsprCursor;
	float m_flTime;		  // the current client time
	float m_fOldTime;	  // the time at which the HUD was last redrawn
	double m_flTimeDelta; // the difference between flTime and fOldTime
	Vector m_vecOrigin;
	Vector m_vecAngles;
	int m_iKeyBits;
	int m_iHideHUDDisplay;
	int m_iFOV;
	bool m_Teamplay;
	int m_iRes;
	cvar_t* m_pCvarStealMouse;
	cvar_t* m_pCvarDraw;

	int m_iFontHeight;
	int DrawHudNumber(int x, int y, int iFlags, int iNumber, int r, int g, int b);
	int DrawHudString(int x, int y, int iMaxX, const char* szString, int r, int g, int b);
	int DrawHudStringReverse(int xpos, int ypos, int iMinX, const char* szString, int r, int g, int b);
	int DrawHudNumberString(int xpos, int ypos, int iMinX, int iNumber, int r, int g, int b);
	int GetNumWidth(int iNumber, int iFlags);

	int GetHudNumberWidth(int number, int width, int flags);
	int DrawHudNumberReverse(int x, int y, int number, int flags, int r, int g, int b);

	bool HasWeapon(int id) const
	{
		return (m_iWeaponBits & (1ULL << id)) != 0;
	}

	bool HasSuit() const
	{
		return HasWeapon(WEAPON_SUIT);
	}

	bool HasAnyWeapons() const
	{
		return (m_iWeaponBits & ~(1ULL << WEAPON_SUIT)) != 0;
	}

	// ---- The Suit ------------------------------------------------------
	//
	// Which of the three HEV suits the player wears.  The server keeps it in
	// the player's pev->skin and the engine networks it in entity state, so
	// there is no message of our own: UpdateSuitVariant reads it back off the
	// local player once a frame, at the top of Redraw, and everything drawn
	// after that -- the readouts, the Inventory, the viewmodel's gloves --
	// asks here rather than reading the entity itself.
	//
	// Never out of range: an unknown value is Agility (suit_defs.h).
	void UpdateSuitVariant();
	int SuitVariant() const { return m_iSuitVariant; }

	// The suit's accent colour, and the three shades the amber palette it
	// replaces used beside it: a dimmer fill, a lighter text, and a muted one
	// for anything switched off.  Derived from the accent rather than
	// tabulated, so the relationships survive the hue changing.
	// Packed 0x00RRGGBB, for UnpackRGB.
	unsigned long SuitColour() const;
	unsigned long SuitColourDim() const;
	unsigned long SuitColourLit() const;
	unsigned long SuitColourOff() const;

private:
	// the memory for these arrays are allocated in the first call to CHud::VidInit(), when the hud.txt and associated sprites are loaded.
	// freed in ~CHud()
	HSPRITE* m_rghSprites; /*[HUD_SPRITE_COUNT]*/ // the sprites loaded from hud.txt
	Rect* m_rgrcRects;							  /*[HUD_SPRITE_COUNT]*/
	char* m_rgszSpriteNames;					  /*[HUD_SPRITE_COUNT][MAX_SPRITE_NAME_LENGTH]*/

	struct cvar_s* default_fov;

public:
	HSPRITE GetSprite(int index)
	{
		return (index < 0) ? 0 : m_rghSprites[index];
	}

	Rect& GetSpriteRect(int index)
	{
		return m_rgrcRects[index];
	}


	int GetSpriteIndex(const char* SpriteName); // gets a sprite index, for use in the m_rghSprites[] array

	CHudAmmo m_Ammo;
	CHudHealth m_Health;
	CHudSpectator m_Spectator;
	CHudGeiger m_Geiger;
	CHudBattery m_Battery;
	CHudTrain m_Train;
	CHudFlashlight m_Flash;
	CHudMessage m_Message;
	CHudStatusBar m_StatusBar;
	CHudDeathNotice m_DeathNotice;
	CHudSayText m_SayText;
	CHudMenu m_Menu;
	CHudAmmoSecondary m_AmmoSecondary;
	CHudTextMessage m_TextMessage;
	CHudStatusIcons m_StatusIcons;
	CHudPickupPrompt m_PickupPrompt;
	CHudPulse m_Pulse;
	CHudConceal m_Conceal;
	CHudDash m_Dash;

	void Init();
	void VidInit();
	void Think();
	bool Redraw(float flTime, bool intermission);
	bool UpdateClientData(client_data_t* cdata, float time);

	CHud() : m_iSpriteCount(0), m_pHudList(NULL) {}
	~CHud(); // destructor, frees allocated memory

	// user messages
	bool MsgFunc_Damage(const char* pszName, int iSize, void* pbuf);
	bool MsgFunc_GameMode(const char* pszName, int iSize, void* pbuf);
	bool MsgFunc_Logo(const char* pszName, int iSize, void* pbuf);
	bool MsgFunc_ResetHUD(const char* pszName, int iSize, void* pbuf);
	void MsgFunc_InitHUD(const char* pszName, int iSize, void* pbuf);
	void MsgFunc_ViewMode(const char* pszName, int iSize, void* pbuf);
	bool MsgFunc_SetFOV(const char* pszName, int iSize, void* pbuf);
	bool MsgFunc_Concuss(const char* pszName, int iSize, void* pbuf);
	bool MsgFunc_Weapons(const char* pszName, int iSize, void* pbuf);

	// Screen information
	SCREENINFO m_scrinfo;

	std::uint64_t m_iWeaponBits;
	bool m_fPlayerDead;
	bool m_iIntermission;

	// The local player's Suit Variant, refreshed once a frame. Read it
	// through SuitVariant(); this is public only because the debug readout
	// and the viewmodel skin both live outside this class.
	int m_iSuitVariant = 0;
	cvar_t* m_pCvarSuitDebug = nullptr;

	// sprite indexes
	int m_HUD_number_0;


	void AddHudElem(CHudBase* p);

	float GetSensitivity();
};

extern CHud gHUD;

extern int g_iPlayerClass;
extern int g_iTeamNumber;
extern int g_iUser1;
extern int g_iUser2;
extern int g_iUser3;
