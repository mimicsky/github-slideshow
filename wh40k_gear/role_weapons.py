"""Role weapons (set by the player, Ash on Ostrava day 47).

When a specialist rolls a RANDOM KIT (the 50/50 in roll_enemy.py), his guaranteed weapon or tool is drawn from his
role's list here, by the faction's wealth (the same C/U/R weights as all gear; poor factions never get rares), and his
off weapon is random. Roles that are their kit (ogryn, herder, heavy team, mortar team, bomb zealot, psyker, beast
handler, mutant charger) always take their preset and aren't listed.
Print the lists for the bestiary: python3 role_weapons.py md
"""

QUIET = [("Silent stub pistol, 'Ironside Vesper' bolt pattern", "U"),
             ("Silenced stub pistol", "C"), ("Suppressed autopistol", "C"),
         ("Recurve bow, 'Hunter Reedhawk' pattern, and a quiver of metal arrows", "C"),
         ("Service stub pistol, 'Ironside Steadfast' pattern, suppressed", "C"), ("Suppressed Agripinaa autogun", "U"),
         ("Hunting rifle, 'Solid Stag' pattern, suppressed, with an old scope", "U"),
         ("Suppressed stamped SMG, 'Ironside Munitorum Mk I' pattern", "U"), ("Infantry autogun, 'Columnus' pattern, suppressed", "U"),
         ("Needle pistol", "U"), ("Compound bow, 'Hunter Kestrel' pattern, and a quiver of steel arrows", "U"),
         ("Burst pistol, 'Solid Trice' pattern, suppressed", "U"), ("Needle rifle", "R"),
         ("Suppressed Solid Warden autogun with a scope", "R"), ("Vraks-pattern sniper autorifle, suppressed", "R"),
         ("Crossbow-quiet needle pistol", "R"), ("Assassin's mono-wire garrotte", "R"), ("Injector stiletto, 'Forge Sting' pattern", "U"), ("Collapsing spear, 'Ordo Sicarius' pattern", "R"), ("Silenced submachine gun, 'Ironside Whisper' pattern", "U"), ("Seeker shurikens, Mechanicus pattern", "R"), ("Wrist stub gun, 'Ironside Sleeve' pattern", "U"), ("Crossbow, 'Hunter Windlass' pattern", "U"), ("Needle pistol, 'Asp Doc' pattern", "U"), ("Heavy SMG, 'Magnum Piston' pattern", "U"), ("Heavy SMG, 'Magnum Dart' pattern", "U"), ("Combat shotgun, 'Breach Hush' suppressed pattern", "U"), ("Heavy SMG, 'Magnum Sidewinder' PDW pattern", "U"), ("Heavy carbine, 'Magnum Shade' suppressed pattern", "R"), ("Ninjato, 'Forge Shroud' pattern", "U"), ("Karambit, 'Forge Talon' pattern", "U"), ("Tiger claws, 'Forge Tigris' pattern", "U"), ("Tanto, 'Forge Needle' pattern", "U")]

ROLE_WEAPONS = {
 "assassin": QUIET,
 "flamer": [("Torch-thrower (scrap flamer)", "C"), ("Promethium sprayer (homemade)", "C"), ("Hand flamer", "U"),
            ("Flamer, Ryza pattern + 2 canisters", "U"), ("Heavy flamer", "R"), ("Ecclesiarchy 'cleansing' flamer", "U"), ("Torch-pistol (scrap hand flamer)", "C"), ("Wrist flamer", "U"), ("Hose-fed hand flamer, Militarum pattern", "U"), ("Hose-fed hand flamer, 'Cinder Pyre' pattern", "R")],
 "heavy gunner": [("Las-LMG, 'Kasr Wellspring' pattern", "R"),
             ("Missile launcher, 'Bastion Dirge' pattern", "R"), ("Heavy belt stubber, 'Siege Firefly' pattern", "R"), ("Heavy belt stubber, 'Siege Thunderhead' pattern", "R"),
             ("Light machine gun, 'Solid Harvester' pattern", "U"), ("Light machine gun, 'Rampart Platter' pattern", "U"), ("Light machine gun, 'Rampart Tractor' pattern", "R"), ("Light machine gun, 'Rampart Zipper' pattern", "R"),
             ("Heavy belt stubber", "C"), ("Braced autogun with drum", "C"), ("Heavy belt stubber with drum mag", "U"),
                  ("Multi-laser, man-portable", "U"), ("Las-LMG, 'Kasr Rain' suppression pattern", "U"),
                  ("Las-box, 'Kasr Barr' light las-LMG", "R"), ("Heavy bolter, Guard pattern", "R"), ("Missile launcher", "R"), ("Rocket-propelled grenade tube", "R"), ("Multi-melta", "R"), ("Heavy belt stubber, 'Siege Junker' pattern (scrap)", "C"), ("Heavy belt stubber, 'Siege Rattler' light pattern", "U"), ("Heavy belt stubber, 'Siege Whirlwind' rotary pattern", "R")],
 "plasma gunner": [("Hellgun with hot-shot packs", "C"), ("Plasma pistol, Ryza pattern", "U"),
                   ("Plasma gun, Mars pattern (slow-filled cell)", "U"), ("Plasma gun, Mars pattern", "R"), ("Meltagun", "R"),
                   ("Inferno pistol", "R"), ("Plasma gun, Ryza pattern", "R"), ("Plasma blaster, twin-cell 'Sol Lumen' pattern", "R"), ("Plasma SMG, 'Sol Spark' pattern", "R"), ("Plasma repeater, 'Sol Furnace' break-action lever pattern", "R"), ("Plasma carbine, 'Sol Mutant' pattern", "R")],
 "gunslinger": [("Heavy stub revolver, 'Magnum Constrictor' pattern", "U"), ("Heavy stub revolver, 'Magnum Colonel' top-break pattern", "U"), ("Stub pistol, 'Ironside Broomhandle' clip-fed pattern", "U"), ("Heavy stub pistol, 'Magnum Sandhawk' pattern", "R"),
             ("Two autopistols", "C"), ("Two stub revolvers", "C"), ("Two laspistols", "C"),
                ("Two Solid Hammerfall auto-revolvers", "U"), ("Two hellpistols", "U"), ("Two heavy laspistols", "U"),
                ("Two burst pistols, 'Solid Trice' pattern", "U"), ("Bolt pistol and a duelling laspistol", "R"),
                ("Two plasma pistols", "R"), ("Two shot-revolvers, 'Breach Magistrate' officer's pattern", "R"), ("Las-scattergun 'shotlas' and a stub revolver", "U"), ("Twin-barrel autopistol, 'Ironside Hydra' pattern", "U"), ("Combi-pistol, 'Solid Trident' pattern", "R"), ("Shredder autopistol, Ius pattern", "U"), ("Machine pistol, 'Solid Hornet' pattern", "U"), ("Submachine gun, 'Ironside Scorpion' pattern", "R"), ("Heavy belt stubber pistol, 'Siege Ping' pattern", "R"), ("Heavy stub pistol, 'Magnum Universal' pattern", "U")],
 "grenadier": [("Grenade launcher, 'Bastion Highcrag' flat-shot pattern", "R"), ("Grenade launcher, 'Bastion Blightmother' pattern", "R"), ("Pistol grenade launcher, 'Bastion Handful' pattern", "U"),
             ("Grenade launcher, 'Bastion Ninefold' false-light pattern", "R"), ("Grenade launcher, 'Bastion Voltaic Snare' pattern", "R"),
             ("Bag of 4 frags", "C"), ("Bandolier of 4 frags and 2 smoke", "C"), ("Tin-can bombs x4", "C"),
               ("Cracker bundles x3 and 2 frags", "C"), ("Grenade launcher + 6 rounds", "U"),
               ("Grenade launcher with krak and frag", "R"), ("Grenade launcher, stand-alone", "U"), ("Grenade launcher, revolver-drum", "U"), ("Thumper (Catachan grenade launcher)", "U"), ("Grenade launcher, 'Bastion Thumper' pattern", "U")],
 "demolitions": [("2 breaching charges", "C"), ("Mining charges x2", "C"), ("Tin-can bombs x3", "C"),
                 ("Demo satchel and a detonator", "U"), ("3 krak grenades", "U"), ("Melta bomb", "R"), ("Shrapnel mines (2)", "R"), ("Plasma tripwire mine", "R"), ("Thrown demo satchel with paired detonator", "U"), ("Mining melta-cutter", "U"), ("Auto-sentry, 'Siege Sentry' pattern", "R")],
 "breacher": [("Combat shotgun, 'Breach Sickle' box-fed pattern", "U"), ("Pump shotgun, 'Breach Duckboard' trench pattern", "U"), ("Auto-shotgun, 'Breach Cassette' bullpup pattern", "R"),
             ("Combat shotgun, pump, and a breaching charge", "C"), ("Folding breaching shotgun, 'Breach Jackknife' pattern", "U"), ("Pump shotgun, 'Breach Harrow' pattern, and 2 breaching charges", "C"),
              ("Sawn-off shotgun and a breaching charge", "C"), ("Combat shotgun, 'Breach Sweeper' duckbill pattern", "U"),
              ("Tactical breaching axe, 'Forge Sapper' pattern", "U"), ("Lucius-pattern 'Breach Ironclad' shotgun", "R"),
              ("Bolt-shotgun, 'Throne Breacher' pattern", "R"), ("Arbites combat shotgun (shock shells)", "U"), ("Hydraulic push axe, 'Forge Ram' pattern", "R"), ("Las-SMG, 'Kasr Sterl' pattern", "U"), ("Compact autogun, 'Solid Hive' pattern", "U"), ("Bullpup SMG, 'Ironside Adder' pattern", "U"), ("Mining melta-cutter", "U"), ("Officer's bolt carbine, 'Throne Patrician' pattern", "R"), ("Battle rifle, 'Rampart Bronze' close pattern", "U"), ("Breaching shotgun, 'Breach Latchkey' pattern", "U"), ("Combat shotgun, 'Breach Bulwark' pattern", "U"), ("Auto-shotgun, 'Breach Cyclone' pattern", "R")],
 "bodyguard": [("Combat shotgun, pump, and a boarding shield", "C"), ("Boarding shield and a shock maul", "C"),
               ("Combat shotgun, semi-auto, and a boarding shield", "U"), ("Boarding shield and a hellpistol", "U"),
               ("Storm shield and a power maul", "R"), ("Lucius-pattern 'Breach Ironclad' shotgun", "R"), ("Heavy SMG, 'Magnum Orlock' pattern", "U"), ("Rotary SMG, 'Ironside Hive Spinner' pattern", "U"), ("Scutum shield (Roman)", "U"), ("Heater shield", "U")],
 "shield trooper": [("Boarding shield", "C"), ("Riot shield", "C"), ("Scrap shield", "C"), ("Cogitator shield (scrap)", "U"),
                    ("Forged shield", "U"), ("Storm shield", "R"), ("Arbites suppression shield and an Arbites combat shotgun (shock shells)", "R"), ("Round shield", "C"), ("Oval shield", "C"), ("Heater shield", "U"), ("Kite shield", "U"), ("African hide shield (Zulu-style)", "C"), ("Celtic shield", "C"), ("Target shield (targe)", "C"), ("War door shield (scrap)", "C"), ("Norman shield (scrap)", "C"), ("Polish shield (scrap)", "C"), ("Swiss wooden shield", "C"), ("Scutum shield (Roman)", "U"), ("Aspis shield (Greek round)", "U"), ("Coffin shield (tall six-sided)", "U"), ("Pavise (standing shield)", "U"), ("Wankel shield (rounded triangle)", "U")],
 "arbitrator": [("Combat shotgun, pump, and a shock baton", "C"), ("Shock maul and a suppression shield", "C"),
                ("Arbites combat shotgun (shock shells)", "U"), ("Web pistol and a shock maul", "U"),
                ("Power maul and a suppression shield", "R"), ("Riot SMG, Arbites pattern", "R"), ("PDF-issue baton", "C")],
 "enforcer": [("Shock maul", "C"), ("Shock baton and a stub revolver", "C"), ("Combat shotgun, pump", "C"), ("Bolt pistol", "U"),
              ("Laspistol and a power maul", "R"), ("Plasma pistol and a chainsword", "R"),
              # one-handed swords and pistols (the player, day 48)
              ("Laspistol and an officer's sabre", "C"), ("Stub revolver and a naval sabre", "C"),
              ("Service stub pistol, 'Ironside Steadfast' pattern, and a cutlass", "C"), ("Laspistol and a chainsword", "C"),
              ("Hellpistol and an officer's sabre", "U"), ("Hellpistol and a chainsword", "U"),
              ("Bolt pistol and an officer's sabre", "U"), ("Bolt pistol and a chainsword", "U"),
              ("Bolt pistol and a power sword", "R"), ("Hellpistol and a power sword", "R"),
              ("Plasma pistol and a power sword", "R"),
              ("Bolt pistol and a thunder hammer, one-handed officer's pattern", "R"), ("Shot-revolver, 'Breach Magistrate' officer's pattern", "R"), ("Arbites combat shotgun (shock shells)", "U"), ("Riot SMG, Arbites pattern", "R"), ("Bolt pistol, Ryza pattern", "R"), ("Storm bolter, 'Throne Armageddon' pattern", "R"), ("Combi-flamer, 'Throne Twinfire' pattern", "R"), ("Combi-melta, 'Throne Twinfire' pattern", "R"), ("Sororitas bolt pistol (Godwyn-De'az) and a chainsword", "R"), ("Heavy stub pistol, 'Magnum Vanguard' pattern", "U"), ("Commissar's carbine, 'Magnum Tempest' pattern", "R"), ("Commissar's machine pistol, 'Magnum Firebrand' pattern", "R"), ("Commissar's shield, Gothic engrailed pattern", "R")],  # made for commissars (the player's session-9 design; added day 48)
 "sister novitiate": [("Autopistol and a chainsword", "C"), ("Autogun", "C"), ("Autopistol and a novitiate's mace", "C"),
                      ("Laspistol and a chainsword", "C"), ("Sacred banner and an autopistol", "U"), ("Hand flamer and an autopistol", "U"),
                      ("Bolt pistol and a chainsword", "U"), ("Sororitas bolt pistol (Godwyn-De'az) and a blessed power maul", "R"),
                      ("Inferno pistol (Sororitas) and a chainsword", "R"), ("Sororitas power sword and a bolt pistol", "R"), ("Stake crossbow, 'Hunter Condemnor' pattern", "U"), ("Sororitas boltgun", "R"), ("Sororitas bolt pistol (Godwyn-De'az)", "R")],
                      # allies only (the player, Ash on Ostrava day 48)
 "veteran": [("Lasgun", "C"), ("Autogun", "C"), ("Combat shotgun, pump", "C"), ("Hunting rifle with an old scope", "C"),
             ("Lascarbine", "U"), ("Hellgun", "U"), ("Scoped autogun", "U"), ("Hellgun with a holo sight", "R"),
             ("Long-las with a scope", "R"), ("Lucius-pattern 'Breach Ironclad' shotgun", "R"), ("Catachan shotgun", "R"), ("Lasgun, Agripinaa", "U"), ("Lascarbine, Accatran Mk VI", "U"), ("Lasgun, Krieg pattern", "U"), ("Chainsword, Lucius heavy", "R"), ("Las bullpup SMG, 'Kasr Volt' pattern", "R"), ("Combi-plasma, 'Throne Twinfire' pattern", "R"), ("Combi-flamer, 'Throne Twinfire' pattern", "R"), ("Boltgun, Locke Mk IIb 'Spearhead'", "R"), ("Battle rifle, 'Siege Bulldog' pattern", "R"), ("Hellgun, 'Hell Modular' pattern", "R"), ("Battle rifle, 'Rampart Spear' pattern", "R"), ("Battle rifle, 'Rampart Halberd' pattern", "R")],  # the player, day 48
 "berserker": [("Chainsword", "C"), ("Chain axe", "C"), ("Heavy scrap axe", "C"), ("Saw-cleaver", "C"), ("Two chain axes", "U"),
               ("Eviscerator", "R"), ("Great chain axe, 'Butcher' pattern", "R"), ("Power axe", "R"), ("Chainsword, Lucius heavy", "R"), ("Combat chain-knife, 'Forge Gnaw' pattern", "U"), ("Claymore greatsword, 'Forge Cairn' pattern", "U"), ("Dadao two-handed sabre, 'Forge Broadback' pattern", "C"), ("Glaive, 'Forge Reach' pattern", "U")],
 "mauler": [("Heavy scrap axe", "C"), ("Two-handed boarding axe", "C"), ("Headsman's axe (two-handed)", "U"), ("Chain glaive (two-handed)", "U"),
            ("Great chain axe, 'Butcher' pattern", "R"), ("Power axe (two-handed)", "R"), ("Heavy war axe, 'Forge Gate' pattern", "U"), ("Hydraulic push axe, 'Forge Ram' pattern", "R"), ("Thunder hammer, Crucis pattern", "R"), ("Danish axe, 'Forge Jarl' pattern", "U"), ("Bardiche, 'Forge Moon' pattern", "U"), ("Double-bladed chainsword, 'Forge Twinbite' pattern", "R")],
 "brute": [("Sledgehammer", "C"), ("Heavy scrap axe", "C"), ("Two-handed scrap great-axe", "C"), ("Trench club and a door for a shield", "C"),
           ("Chain axe", "U"), ("Stolen Ogryn ripper gun and a club", "R"), ("Brute stubber, 'Bone'ead Deddog' pattern", "R"), ("Ogryn zweihander, 'Bone'ead Longchop' pattern", "R")],
 "duelist": [("Naval sabre", "C"), ("Chainsword", "C"), ("Cutlass and a stub revolver", "C"),
             ("Officer's sabre and a duelling laspistol", "U"), ("Paired mono-knife blades", "U"), ("Power sword", "R"), ("Shot-revolver, 'Breach Magistrate' officer's pattern, and an officer's sabre", "R"), ("Las-scattergun 'shotlas' and a naval sabre", "U"), ("Power falchion", "R"), ("Power odachi, 'Eversor' pattern", "R"), ("Jian straight sword, 'Forge Crane' pattern", "U"), ("Longsword, 'Forge Oath' pattern", "U"), ("Falchion, 'Forge Reaver' pattern", "U"), ("Katana, 'Forge Dusk' pattern", "U"), ("Sai, 'Forge Prong' pattern", "U"), ("Buckler (fist shield)", "C")],
 "zealot": [("Chainsword", "C"), ("Chain axe", "C"), ("Flamer-torch", "U"), ("Crusher, two-handed mace", "U"), ("Power maul", "R"), ("Eviscerator", "R"), ("Ecclesiarchy 'cleansing' flamer", "U"), ("Incinerator", "R"), ("Stake crossbow, 'Hunter Condemnor' pattern", "R"), ("Condemnor boltgun, 'Throne Inquest' pattern", "R"), ("Sororitas boltgun", "R")],
 "commander": [("Chainsword and a command vox", "C"), ("Shot-revolver, 'Breach Magistrate' officer's pattern, and a command vox", "R"), ("Laspistol and a command vox", "C"), ("Bolt pistol and a command vox", "U"),
               ("Hellpistol and a command vox", "U"), ("Power sword and a command vox", "R"), ("Plasma pistol and a command vox", "R"), ("Boltgun, Phobos pattern", "R"), ("Las-fist, 'Kasr Knuckle' pattern", "R"), ("Storm bolter, 'Throne Armageddon' pattern", "R"), ("Combi-plasma, 'Throne Twinfire' pattern", "R"), ("Officer's bolt carbine, 'Throne Patrician' pattern", "R"), ("Captain's heraldic shield (coat of arms)", "R")],
 "leader": [("Chainsword and a command vox", "C"), ("Shot-revolver, 'Breach Magistrate' officer's pattern, and a command vox", "R"), ("Laspistol and a command vox", "C"), ("Bolt pistol and a command vox", "U"),
            ("Hellpistol and a command vox", "U"), ("Power sword and a command vox", "R"), ("Plasma pistol and a command vox", "R"), ("Bolt pistol, Ryza pattern", "R"), ("Boltgun, Locke Mk IIb 'Spearhead'", "R"), ("Hellpistol, Kantrael, and a command vox", "U"), ("Storm bolter, 'Throne Armageddon' pattern", "R"), ("Combi-melta, 'Throne Twinfire' pattern", "R"), ("Condemnor boltgun, 'Throne Inquest' pattern", "R"), ("Officer's bolt carbine, 'Throne Patrician' pattern", "R"), ("Heavy belt stubber pistol, 'Siege Ping' pattern, and a command vox", "R"), ("Heavy stub pistol, 'Magnum Alpine' pattern", "U"), ("Lieutenant's carbine, 'Magnum Warrant' pattern", "R"), ("Battle rifle, 'Rampart Sergeant' pattern", "U"), ("Lieutenant's shield, Victorian pattern", "R"), ("Leader's shield, lozenge pattern", "R")],
 "medic": [("Med-kit and 3 stimms", "C"), ("Field dressings and two stimms", "C"), ("Med-kit, antitoxin and 2 stimms", "U"),
           ("Medicae kit and concentrated stimms", "R"), ("Needle pistol, 'Asp Doc' pattern, and stim darts", "U")],
 "chem-doctor": [("Drug satchel: stimms, slaught and Frenzon", "C"), ("Syringe spike and a drug satchel", "U"),
                 ("Injector stiletto (toxin) and concentrated stimms", "R"), ("Injector stiletto, 'Forge Sting' pattern, and a drug satchel", "U"), ("Needle pistol, 'Asp Doc' pattern, and a drug satchel", "U")],
 "vox": [("Vox-caster", "C"), ("Vox-caster and an auspex", "U"), ("Vox-caster and a spoof-tag", "U"), ("Vox jammer", "R"), ("Vox-caster and a recon lascarbine, folding stock", "U")],
 "spotter": [("Magnoculars", "C"), ("Range-finder magnoculars", "U"), ("Auspex", "U"), ("Vox-caster and range-finder magnoculars", "R"), ("Magnoculars and a recon lascarbine, folding stock", "U")],
 "bow master": [("Recurve bow, 'Hunter Reedhawk' pattern, and a quiver of 20 metal arrows", "C"), ("Recurve bow, 'Hunter Reedhawk' pattern, and a quiver of 15 metal and 5 steel arrows", "U"), ("Recurve bow, 'Hunter Reedhawk' pattern, and a quiver of 20 steel arrows and 2 scrap explosive arrows", "R")],
 "tracker": [("Hunting rifle, 'Rampart Scout' bolt-action pattern", "U"),
             ("Two war dogs on leashes", "C"), ("Magnoculars and a hunting rifle", "C"), ("Auspex", "U"), ("Bio-scanner", "R"), ("Catachan shotgun and magnoculars", "U"), ("Catachan butcher knife", "U"), ("Tactical hand axe, 'Fenris' pattern", "U"), ("Crossbow, 'Hunter Windlass' pattern", "U")],
 "tech-adept": [("Servo-arm and a repair kit", "C"), ("Scrap-built auto-turret and a cutting torch", "U"),
                ("Vox jammer and a servo-skull", "U"), ("Heavy auto-turret and a servo-arm", "R"), ("Servo-arm and an Omnissian axe", "R"), ("Omnissian power sword and a repair kit", "R"), ("Phosphor blast pistol and a servo-arm", "R"), ("Lasgun, Ryza Mechanicus cable pattern, and a backpack cell", "R"), ("Lasgun, Mars pattern, and a repair kit", "R")],
 "jumper": [("Scrap jump pack (homemade; sputters on a 1)", "C"), ("Stolen grav-chute rigged to hop", "C"), ("Boarders' lift pack", "U"),
            ("Guard jump pack", "U"), ("Kasrkin-pattern jump pack", "R")],
 "icon bearer": [("The faction's icon on a pole", "C"), ("Defaced regimental colours", "U"), ("Daemon-touched icon that whispers", "R")],
 "fighter pilot": [("Flight suit and an autopistol", "C"), ("Flight suit and a laspistol", "C"), ("Flight suit and a hot-shot laspistol", "U"), ("Flight suit and a las machine pistol, 'Kasr Wasp' pattern", "U"), ("Flight suit and a boarding SMG, Navy 'Ironside Gyre' pattern", "U")],
 "witch hunter": [("Stub revolver and a longsword", "C"), ("Torch-pistol (scrap hand flamer)", "C"), ("Hunting stub rifle with an old scope", "C"), ("Lever-action stub rifle, 'Ironside Frontier' pattern", "U"), ("Hand flamer", "U"), ("Crossbow, 'Hunter Windlass' pattern", "U"), ("Stake crossbow, 'Hunter Condemnor' pattern", "R"), ("Condemnor boltgun, 'Throne Inquest' pattern", "R")],
 "battle priest": [("Laspistol and a chainsword", "C"), ("Combat shotgun, pump", "C"), ("Steel mace, Munitorum pattern", "C"), ("Morning star, Militarum pattern", "U"), ("Ecclesiarchy 'cleansing' flamer", "U"), ("Eviscerator", "R"), ("Blessed power maul", "R")],
 "catcher": [("Two throwing nets and a shock baton", "C"), ("Two throwing nets and an enforcer's truncheon", "C"), ("Throwing net and a grox-prod", "U"), ("Throwing net and a needle pistol with sleep darts", "U"), ("Throwing net and a web pistol, Arbites pattern", "R"), ("Throwing net and a shock maul", "R")],
 "combat engineer": [("Combat shotgun, pump, and 2 cheap barricades", "C"), ("Lascarbine and a cutting torch", "C"), ("Tactical breaching axe, 'Forge Sapper' pattern, and a hard barricade", "U"), ("Hand flamer and a cutting torch", "U"), ("Auto-sentry, 'Siege Sentry' pattern", "R")],
 "skull-master": [("Lascarbine", "C"), ("Autogun", "C"), ("Laspistol and a repair kit", "C"), ("Autopistol and a vox-caster", "U"), ("Recon lascarbine, folding stock", "U"), ("Hellpistol and a repair kit", "R")],
 "commando": [("Lascarbine", "C"), ("Stamped submachine gun, 'Ironside Munitorum Mk I' pattern", "C"), ("Combat shotgun, semi-auto", "U"), ("Boarding SMG, Navy 'Ironside Gyre' pattern", "U"), ("Hellgun, Accatran", "R")],
 "zoner": [("Scrap throwing knives (set of 8)", "C"), ("Hunting spears (set of 4)", "C"), ("Plasteel throwing knives, 'Callidus' pattern (set of 8)", "U"), ("Tactical hand axes, 'Fenris' pattern (set of 6)", "U"), ("Seeker shurikens, Mechanicus pattern (set of 6)", "R"), ("Collapsing spears, 'Ordo Sicarius' pattern (set of 3)", "R")],
 "decoy": [("Stub pistol", "C"), ("Pipe pistol (scrap)", "C"), ("Trench club", "C"), ("Hive shank (scrap knife)", "C"), ("Scrap axe", "C"), ("Hunting spear", "U"), ("Laspistol (old, half a pack)", "U")],
 "rider": [("Sawn-off shotgun", "C"), ("Autopistol and a cutlass", "C"), ("Stub revolver and an officer's sabre", "C"), ("Hunting lance and a laspistol", "U"), ("Machine pistol, 'Solid Hornet' pattern", "U"), ("Hellpistol and a power sword", "R")],
 "executioner": [("Dadao two-handed sabre, 'Forge Broadback' pattern", "C"), ("Claymore greatsword, 'Forge Cairn' pattern", "U"), ("Bastard sword, 'Forge Warden' pattern", "U"), ("Two-handed chainsword, 'Requiem' pattern", "R"), ("Power odachi, 'Eversor' pattern", "R")],
}


def md():
    rar = {"C": "common", "U": "uncommon", "R": "rare"}
    for role in sorted(ROLE_WEAPONS):
        rows = ROLE_WEAPONS[role]
        if role == "infiltrator":
            print(f"- **{role}:** the same quiet list as the assassin")
            continue
        print(f"- **{role}:** " + "; ".join(f"{n} ({rar[r]})" for n, r in rows))


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "md":
        md()
