/***
*
*	Copyright (c) 1996-2001, Valve LLC. All rights reserved.
*	
*	This product contains software technology licensed from Id 
*	Software, Inc. ("Id Technology").  Id Technology (c) 1996 Id Software, Inc. 
*	All Rights Reserved.
*
*   This source code contains proprietary and confidential information of
*   Valve LLC and its suppliers.  Access to this code is restricted to
*   persons who have executed a written SDK license with Valve.  Any access,
*   use or distribution of this code by or to any unlicensed person is illegal.
*
****/

#pragma once

#include "perception.h"

//
// generic Monster
//
class CBaseMonster : public CBaseToggle
{
private:
	int m_afConditions;

public:
	typedef enum
	{
		SCRIPT_PLAYING = 0, // Playing the sequence
		SCRIPT_WAIT,		// Waiting on everyone in the script to be ready
		SCRIPT_CLEANUP,		// Cancelling the script / cleaning up
		SCRIPT_WALK_TO_MARK,
		SCRIPT_RUN_TO_MARK,
	} SCRIPTSTATE;



	// these fields have been added in the process of reworking the state machine. (sjb)
	EHANDLE m_hEnemy;	  // the entity that the monster is fighting.
	EHANDLE m_hTargetEnt; // the entity that the monster is trying to reach
	EHANDLE m_hOldEnemy[MAX_OLD_ENEMIES];
	Vector m_vecOldEnemy[MAX_OLD_ENEMIES];

	float m_flFieldOfView;	// width of monster's field of view ( dot product )
	float m_flWaitFinished; // if we're told to wait, this is the time that the wait will be over.
	float m_flMoveWaitFinished;

	Activity m_Activity;	  // what the monster is doing (animation)
	Activity m_IdealActivity; // monster should switch to this activity

	int m_LastHitGroup; // the last body region that took damage

	MONSTERSTATE m_MonsterState;	  // monster's current state
	MONSTERSTATE m_IdealMonsterState; // monster should change to this state

	int m_iTaskStatus;
	Schedule_t* m_pSchedule;
	int m_iScheduleIndex;

	WayPoint_t m_Route[ROUTE_SIZE]; // Positions of movement
	int m_movementGoal;				// Goal that defines route
	int m_iRouteIndex;				// index into m_Route[]
	float m_moveWaitTime;			// How long I should wait for something to move

	Vector m_vecMoveGoal;		 // kept around for node graph moves, so we know our ultimate goal
	Activity m_movementActivity; // When moving, set this activity

	int m_iAudibleList; // first index of a linked list of sounds that the monster can hear.
	int m_afSoundTypes;

	Vector m_vecLastPosition; // monster sometimes wants to return to where it started after an operation.

	int m_iHintNode; // this is the hint node that the monster is moving towards or performing active idle on.

	int m_afMemory;

	int m_iMaxHealth; // keeps track of monster's maximum health value (for re-healing, etc)

	Vector m_vecEnemyLKP; // last known position of enemy. (enemy's origin)

	int m_cAmmoLoaded; // how much ammo is in the weapon (used to trigger reload anim sequences)

	int m_afCapability; // tells us what a monster can/can't do.

	float m_flNextAttack; // cannot attack again until this time

	int m_bitsDamageType; // what types of damage has monster (player) taken
	byte m_rgbTimeBasedDamage[CDMG_TIMEBASED];

	int m_lastDamageAmount; // how much damage did monster (player) last take
							// time based damage counters, decr. 1 per 2 seconds
	int m_bloodColor;		// color of blood particless

	int m_failSchedule; // Schedule type to choose if current schedule fails

	float m_flHungryTime; // set this is a future time to stop the monster from eating for a while.

	float m_flDistTooFar; // if enemy farther away than this, bits_COND_ENEMY_TOOFAR set in CheckEnemy
	float m_flDistLook;	  // distance monster sees (Default 2048)

	int m_iTriggerCondition;	 // for scripted AI, this is the condition that will cause the activation of the monster's TriggerTarget
	string_t m_iszTriggerTarget; // name of target that should be fired.

	Vector m_HackedGunPos; // HACK until we can query end of gun

	// Scripted sequence Info
	SCRIPTSTATE m_scriptState; // internal cinematic state
	CCineMonster* m_pCine;

	float m_flLastYawTime;

	bool m_AllowItemDropping = true;

	// Suspicion -- this monster's own belief that the player is there, 0 to 1.
	// The only state the perception model adds, and it is saved: a quickload
	// must not be a "calm everyone down" button.  See docs/monsters/PERCEPTION.md.
	float m_flSuspicion = 0.0f;
	float m_flSuspicionTime = 0.0f; // when the meter was last advanced

	// Whether the PREVIOUS UpdateSuspicion call had a target -- i.e. this
	// monster could see the player last Look.  Slip Away needs the seen ->
	// not-seen transition, which a single-sample meter cannot tell apart from
	// "was never seen" on its own.  Saved alongside the meter for the same
	// reason: restoring into the middle of a break-of-contact should not
	// silently lose it.
	bool m_bSuspicionHadTarget = false;

	// The lowest the meter drains to for the rest of the level, once this
	// monster has witnessed a kill (or, from 5b, given up a chase).  Saved
	// like the meter; cleared only by a level change.  Just under the
	// readout's Noticed line, so the room is primed while the icon stays dim.
	float m_flSuspicionFloor = 0.0f;

	// Where a dispatched Search is going, and when it was dispatched.  Read
	// by TASK_GET_PATH_TO_BESTSOUND for a couple of seconds after dispatch
	// so the searcher walks to the body rather than to whatever sound happens
	// to be nearest when the task starts.  Not saved: schedules are not.
	Vector m_vecSearchTarget;
	float m_flSearchTargetTime = 0.0f;

	// The last Disturbance this monster answered as a DISPATCHER -- a loner
	// for itself, a leader for its squad -- so one body is answered once
	// while its sound is still in the list.  Not saved, like the sound list.
	Vector m_vecLastSearch;
	float m_flLastSearchTime = 0.0f;

	bool Save(CSave& save) override;
	bool Restore(CRestore& restore) override;

	static TYPEDESCRIPTION m_SaveData[];

	bool KeyValue(KeyValueData* pkvd) override;

	// monster use function
	void EXPORT MonsterUse(CBaseEntity* pActivator, CBaseEntity* pCaller, USE_TYPE useType, float value);
	void EXPORT CorpseUse(CBaseEntity* pActivator, CBaseEntity* pCaller, USE_TYPE useType, float value);

	// overrideable Monster member functions

	int BloodColor() override { return m_bloodColor; }

	CBaseMonster* MyMonsterPointer() override { return this; }
	virtual void Look(int iDistance); // basic sight function for monsters
	virtual void RunAI();			  // core ai function!
	void Listen();

	bool IsAlive() override { return (pev->deadflag != DEAD_DEAD); }
	virtual bool ShouldFadeOnDeath();

	// Basic Monster AI functions
	virtual float ChangeYaw(int speed);
	float VecToYaw(Vector vecDir);
	float FlYawDiff();

	float DamageForce(float damage);

	// stuff written for new state machine
	virtual void MonsterThink();
	void EXPORT CallMonsterThink() { this->MonsterThink(); }
	virtual int IRelationship(CBaseEntity* pTarget);
	virtual void MonsterInit();
	virtual void MonsterInitDead(); // Call after animation/pose is set up
	virtual void BecomeDead();
	void EXPORT CorpseFallThink();

	void EXPORT MonsterInitThink();
	virtual void StartMonster();
	virtual CBaseEntity* BestVisibleEnemy();		// finds best visible enemy for attack
	virtual bool FInViewCone(CBaseEntity* pEntity); // see if pEntity is in monster's view cone
	virtual bool FInViewCone(Vector* pOrigin);		// see if given location is in monster's view cone

	// The Backstab -- see docs/adr/0010-the-backstab-is-positional.md.
	//
	// FInRearArc is the complement of FInViewCone: is vecOrigin behind me,
	// by more than flArcDot?  Unlike FInViewCone it does NOT write
	// gpGlobals->v_forward, because its callers are mid-attack and still
	// need their own aim vector afterwards.
	bool FInRearArc(const Vector& vecOrigin, float flArcDot);

	// Can this monster be backstabbed at all?  A virtual rather than a
	// spawn-time flag for two reasons: the exclusion list is per CLASS, not
	// per instance, so a subclass inherits the answer for free; and Spawn()
	// does not re-run on restore (dlls/cbase.cpp:380 -- only FCAP_MUST_SPAWN
	// entities get one), so a flag set there would come back wrong after
	// every save load and would have to be added to the save table to fix.
	virtual bool CanBackstab() { return true; }

	// Perception -- see docs/monsters/PERCEPTION.md part 2 and
	// docs/adr/0009-suspicion-gates-the-relationship-bits.md.
	//
	// GetPerceptionProfile is a virtual for the same two reasons CanBackstab
	// is one: a profile describes a monster's TYPE, and Spawn() does not
	// re-run on restore.
	virtual const PerceptionProfile& GetPerceptionProfile() { return g_ProfileDefault; }

	// How hidden pTarget is from this monster right now -- 0 fully exposed,
	// 1 invisible.  Takes a CBaseEntity* rather than reading the player
	// directly so that generalising the model later is deleting a branch in
	// Look rather than a rewrite; see PERCEPTION.md, "Deliberately not
	// generalised".
	float ConcealmentOf(CBaseEntity* pTarget);

	// Advances the meter one think and answers whether the player may be
	// acquired.  pTarget is the player when this monster can see one and is
	// hostile to them, NULL otherwise.  Called once per Look either way,
	// because a meter that only moved while the player was visible would
	// never drain.
	bool UpdateSuspicion(CBaseEntity* pTarget);

	// Fills the meter outright when the player deals damage.  TakeDamage does
	// not set m_hEnemy, so without this a monster the player shot would wait
	// out its own meter before fighting back.
	void SuspicionFromDamage(entvars_t* pevAttacker);

	// Sets the meter to at least flValue, without touching the floor.  A
	// witness's 0.75, and the give-up's.  Never lowers it.
	void SuspicionJump(float flValue);

	// The captain's channel (5e).  Called by UpdateSuspicion on the member
	// whose meter just crossed the notice line; its squad leader, if any,
	// lifts every other member to that line and speaks.  docs/monsters/PERCEPTION.md.
	void SuspicionNoticePropagate();

	// The cost of a kill.  Called from Killed for player-dealt deaths only:
	// every hostile with a meter that can see THIS (the victim) becomes a
	// witness, and the death spot enters the sound list as a Disturbance
	// unless the killer's Silent Kill applies.  docs/monsters/PERCEPTION.md.
	void PerceptionOnKilled(entvars_t* pevAttacker);

	// The Search.  Called from GetSchedule in IDLE and ALERT when a
	// Disturbance is audible: answers whether THIS monster is the one to go.
	// A squad's leader picks its nearest member; a loner goes itself.
	bool TryClaimSearch(const Vector& vecDisturbance);

	// true while running the Search (the SDK's investigate schedule).
	bool IsSearching();

	// Speech hooks, no-ops here; the grunt fills them in.  Called on every
	// witness; on the leader when it sends someone else; on the searcher when
	// it turns for home; on the leader when it lifts the squad to the notice
	// line (5e).
	virtual void OnWitnessedKill() {}
	virtual void OnSearchDispatched() {}
	virtual void OnSearchDone() {}
	virtual void OnSquadAlerted() {}

	// The audible sound of the given type, if any, regardless of which one
	// PBestSound would call nearest.
	CSound* PAudibleSoundOfType(int iType);

	void HandleAnimEvent(MonsterEvent_t* pEvent) override;

	virtual int CheckLocalMove(const Vector& vecStart, const Vector& vecEnd, CBaseEntity* pTarget, float* pflDist); // check validity of a straight move through space
	virtual void Move(float flInterval = 0.1);
	virtual void MoveExecute(CBaseEntity* pTargetEnt, const Vector& vecDir, float flInterval);
	virtual bool ShouldAdvanceRoute(float flWaypointDist);

	virtual Activity GetStoppedActivity() { return ACT_IDLE; }
	virtual void Stop() { m_IdealActivity = GetStoppedActivity(); }

	// This will stop animation until you call ResetSequenceInfo() at some point in the future
	inline void StopAnimation() { pev->framerate = 0; }

	// these functions will survey conditions and set appropriate conditions bits for attack types.
	virtual bool CheckRangeAttack1(float flDot, float flDist);
	virtual bool CheckRangeAttack2(float flDot, float flDist);
	virtual bool CheckMeleeAttack1(float flDot, float flDist);
	virtual bool CheckMeleeAttack2(float flDot, float flDist);

	bool FHaveSchedule();
	bool FScheduleValid();
	void ClearSchedule();
	bool FScheduleDone();
	void ChangeSchedule(Schedule_t* pNewSchedule);
	void NextScheduledTask();
	Schedule_t* ScheduleInList(const char* pName, Schedule_t** pList, int listCount);

	virtual Schedule_t* ScheduleFromName(const char* pName);
	static Schedule_t* m_scheduleList[];

	void MaintainSchedule();
	virtual void StartTask(Task_t* pTask);
	virtual void RunTask(Task_t* pTask);
	virtual Schedule_t* GetScheduleOfType(int Type);
	virtual Schedule_t* GetSchedule();
	virtual void ScheduleChange() {}
	// virtual bool CanPlaySequence() { return ((m_pCine == NULL) && (m_MonsterState == MONSTERSTATE_NONE || m_MonsterState == MONSTERSTATE_IDLE || m_IdealMonsterState == MONSTERSTATE_IDLE)); }
	virtual bool CanPlaySequence(bool fDisregardState, int interruptLevel);
	virtual bool CanPlaySentence(bool fDisregardState) { return IsAllowedToSpeak(); }
	virtual bool IsAllowedToSpeak() { return IsAlive() && (m_MonsterState == MONSTERSTATE_SCRIPT || pev->deadflag == DEAD_NO); }

	Task_t* GetTask();
	virtual MONSTERSTATE GetIdealState();
	virtual void SetActivity(Activity NewActivity);
	void SetSequenceByName(const char* szSequence);
	void SetState(MONSTERSTATE State);
	virtual void ReportAIState();

	void CheckAttacks(CBaseEntity* pTarget, float flDist);
	virtual bool CheckEnemy(CBaseEntity* pEnemy);
	void PushEnemy(CBaseEntity* pEnemy, Vector& vecLastKnownPos);
	bool PopEnemy();

	bool FGetNodeRoute(Vector vecDest);

	inline void TaskComplete()
	{
		if (!HasConditions(bits_COND_TASK_FAILED))
			m_iTaskStatus = TASKSTATUS_COMPLETE;
	}
	void MovementComplete();
	inline void TaskFail() { SetConditions(bits_COND_TASK_FAILED); }
	inline void TaskBegin() { m_iTaskStatus = TASKSTATUS_RUNNING; }
	bool TaskIsRunning();
	inline bool TaskIsComplete() { return (m_iTaskStatus == TASKSTATUS_COMPLETE); }
	inline bool MovementIsComplete() { return (m_movementGoal == MOVEGOAL_NONE); }

	int IScheduleFlags();
	bool FRefreshRoute();
	bool FRouteClear();
	void RouteSimplify(CBaseEntity* pTargetEnt);
	void AdvanceRoute(float distance);
	virtual bool FTriangulate(const Vector& vecStart, const Vector& vecEnd, float flDist, CBaseEntity* pTargetEnt, Vector* pApex);
	void MakeIdealYaw(Vector vecTarget);
	virtual void SetYawSpeed() {} // allows different yaw_speeds for each activity
	bool BuildRoute(const Vector& vecGoal, int iMoveFlag, CBaseEntity* pTarget);
	virtual bool BuildNearestRoute(Vector vecThreat, Vector vecViewOffset, float flMinDist, float flMaxDist);
	int RouteClassify(int iMoveFlag);
	void InsertWaypoint(Vector vecLocation, int afMoveFlags);

	bool FindLateralCover(const Vector& vecThreat, const Vector& vecViewOffset);
	virtual bool FindCover(Vector vecThreat, Vector vecViewOffset, float flMinDist, float flMaxDist);
	virtual bool FValidateCover(const Vector& vecCoverLocation) { return true; }
	virtual float CoverRadius() { return 784; } // Default cover radius

	virtual bool FCanCheckAttacks();
	virtual void CheckAmmo() {}
	virtual int IgnoreConditions();

	inline void SetConditions(int iConditions) { m_afConditions |= iConditions; }
	inline void ClearConditions(int iConditions) { m_afConditions &= ~iConditions; }
	inline bool HasConditions(int iConditions)
	{
		if (m_afConditions & iConditions)
			return true;
		return false;
	}
	inline bool HasAllConditions(int iConditions)
	{
		if ((m_afConditions & iConditions) == iConditions)
			return true;
		return false;
	}

	virtual bool FValidateHintType(short sHint);
	int FindHintNode();
	virtual bool FCanActiveIdle();
	void SetTurnActivity();
	float FLSoundVolume(CSound* pSound);

	bool MoveToNode(Activity movementAct, float waitTime, const Vector& goal);
	bool MoveToTarget(Activity movementAct, float waitTime);
	bool MoveToLocation(Activity movementAct, float waitTime, const Vector& goal);
	bool MoveToEnemy(Activity movementAct, float waitTime);

	// Returns the time when the door will be open
	float OpenDoorAndWait(entvars_t* pevDoor);

	virtual int ISoundMask();
	virtual CSound* PBestSound();
	virtual CSound* PBestScent();
	virtual float HearingSensitivity() { return 1.0; }

	bool FBecomeProne() override;
	virtual void BarnacleVictimBitten(entvars_t* pevBarnacle);
	virtual void BarnacleVictimReleased();

	void SetEyePosition();

	bool FShouldEat();				// see if a monster is 'hungry'
	void Eat(float flFullDuration); // make the monster 'full' for a while.

	// pbLanded, when given, says whether the victim actually took the damage:
	// false for a hit the player's Shield turned away, a Last Stand window, or
	// a thing that does not take damage at all. The entity is returned either
	// way, so the blow can still shove -- the Pulse blocks the damage, not the
	// blow -- while the hit-flesh sound is gated on it (docs/debt/TECH_DEBT.md, "A
	// deflected melee attack still reports as a hit to the attacker").
	CBaseEntity* CheckTraceHullAttack(float flDist, int iDamage, int iDmgType, bool* pbLanded = nullptr);
	bool FacingIdeal();

	bool FCheckAITrigger(); // checks and, if necessary, fires the monster's trigger target.
	bool NoFriendlyFire();

	bool BBoxFlat();

	// PrescheduleThink
	virtual void PrescheduleThink() {}

	bool GetEnemy();
	void MakeDamageBloodDecal(int cCount, float flNoise, TraceResult* ptr, const Vector& vecDir);
	void TraceAttack(entvars_t* pevAttacker, float flDamage, Vector vecDir, TraceResult* ptr, int bitsDamageType) override;

	// combat functions
	float UpdateTarget(entvars_t* pevTarget);
	virtual Activity GetDeathActivity();
	Activity GetSmallFlinchActivity();
	void Killed(entvars_t* pevAttacker, int iGib) override;
	virtual void GibMonster();
	bool ShouldGibMonster(int iGib);
	void CallGibMonster();
	virtual bool HasHumanGibs();
	virtual bool HasAlienGibs();
	virtual void FadeMonster(); // Called instead of GibMonster() when gibs are disabled

	Vector ShootAtEnemy(const Vector& shootOrigin);
	Vector BodyTarget(const Vector& posSrc) override { return Center() * 0.75 + EyePosition() * 0.25; } // position to shoot at

	virtual Vector GetGunPosition();

	bool TakeHealth(float flHealth, int bitsDamageType) override;
	bool TakeDamage(entvars_t* pevInflictor, entvars_t* pevAttacker, float flDamage, int bitsDamageType) override;
	bool DeadTakeDamage(entvars_t* pevInflictor, entvars_t* pevAttacker, float flDamage, int bitsDamageType);

	void RadiusDamage(entvars_t* pevInflictor, entvars_t* pevAttacker, float flDamage, int iClassIgnore, int bitsDamageType);
	void RadiusDamage(Vector vecSrc, entvars_t* pevInflictor, entvars_t* pevAttacker, float flDamage, int iClassIgnore, int bitsDamageType);
	bool IsMoving() override { return m_movementGoal != MOVEGOAL_NONE; }

	void RouteClear();
	void RouteNew();

	virtual void DeathSound() {}
	virtual void AlertSound() {}
	virtual void IdleSound() {}
	virtual void PainSound() {}

	virtual void StopFollowing(bool clearSchedule) {}

	inline void Remember(int iMemory) { m_afMemory |= iMemory; }
	inline void Forget(int iMemory) { m_afMemory &= ~iMemory; }
	inline bool HasMemory(int iMemory)
	{
		if (m_afMemory & iMemory)
			return true;
		return false;
	}
	inline bool HasAllMemories(int iMemory)
	{
		if ((m_afMemory & iMemory) == iMemory)
			return true;
		return false;
	}

	bool ExitScriptedSequence();
	bool CineCleanup();

	/**
	*	@brief Drop an item.
	*	Will return @c nullptr if item dropping is disabled for this NPC.
	*/
	CBaseEntity* DropItem(const char* pszItemName, const Vector& vecPos, const Vector& vecAng);
};
