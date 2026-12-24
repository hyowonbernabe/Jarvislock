// What the coach has on every hero, copied from the '## Quick' part of its page in knowledge/heroes/.
// app.js asks GitHub for the newest text when a hero is picked. This copy is for when that fails.
const HEROES = {
 "abrams": {
  "name": "Abrams",
  "color": "#2092AE",
  "tags": [
   "Tank",
   "Brawler",
   "Bull-Headed"
  ],
  "page": "knowledge/heroes/others/abrams.md",
  "does": "Bull tank who charges you into walls, drains health nearby and jumps on the backline.",
  "weak": "Kiting, heal reduction, and being parried. Almost everything he does is within 10 metres.",
  "dont": "Fight with your back to a wall, or use everything on him while his damage dealers stand free.",
  "buy": [
   "Rebuttal",
   "Reactive Barrier",
   "Slowing Hex",
   "Toxic Bullets",
   "Healbane"
  ]
 },
 "apollo": {
  "name": "Apollo",
  "color": "#FF3333",
  "tags": [
   "Finesse",
   "Mobility",
   "A Cut Above"
  ],
  "page": "knowledge/heroes/others/apollo.md",
  "does": "Fencer who dodges your ability, lunges through you and finishes with one long time-stopping slash.",
  "weak": "Patience. Riposte lasts 0.8s, then it is gone for 20 seconds (11 upgraded). Bullets never give him the dash, but they come back at you while the guard is up.",
  "dont": "Throw your key ability while he stands still facing you. That is Riposte.",
  "buy": [
   "Spirit Resilience",
   "Enchanter's Emblem",
   "Reactive Barrier",
   "Spellbreaker",
   "Dispel Magic"
  ]
 },
 "baba": {
  "name": "Baba",
  "color": "#895672",
  "tags": [
   "Cackling",
   "Beady",
   "Hexing"
  ],
  "page": "knowledge/heroes/others/baba.md",
  "does": "Walking-bench granny who steals your spirit power, kicks people around and turns a team into pigeons.",
  "weak": "Range. Snipers and long poke beat her. Her ult is a 6.5 second channel you can walk away from or interrupt.",
  "dont": "Stand in front of her while she throws bread. Break line of sight or get 20 metres away. Do not melee her while the bench is up.",
  "buy": [
   "Spirit Resilience",
   "Enchanter's Emblem",
   "Dispel Magic",
   "Indomitable",
   "Reactive Barrier"
  ]
 },
 "bebop": {
  "name": "Bebop",
  "color": "#9F4734",
  "tags": [
   "Hook",
   "Bomb",
   "Punch"
  ],
  "page": "knowledge/heroes/others/bebop.md",
  "does": "Robot with a hook, sticky bombs and a giant laser.",
  "weak": "Standing behind somebody else (the hook grabs the first character it touches), and stuns during the 11 second beam.",
  "dont": "Peek the same corner twice. Do not stay next to a teammate who has a bomb on them, it hits 8 metres around.",
  "buy": [
   "Dispel Magic",
   "Spirit Resilience",
   "Silence Wave",
   "Spellbreaker",
   "Reactive Barrier"
  ]
 },
 "billy": {
  "name": "Billy",
  "color": "#D4AD0E",
  "tags": [
   "Punk",
   "Chaotic",
   "G.O.A.T."
  ],
  "page": "knowledge/heroes/others/billy.md",
  "does": "Punk goat brawler with a bat, a ram and a chain that drags the whole team to him.",
  "weak": "Breaking line of sight, which snaps the chain. Range. Parrying.",
  "dont": "Pull against the chain in the open. Run behind a wall, it snaps after half a second out of sight.",
  "buy": [
   "Reactive Barrier",
   "Battle Vest",
   "Rebuttal",
   "Indomitable",
   "Unstoppable"
  ]
 },
 "calico": {
  "name": "Calico",
  "color": "#572798",
  "tags": [
   "Tricksy",
   "Slippery",
   "Burst Damage"
  ],
  "page": "knowledge/heroes/others/calico.md",
  "does": "Sneaky cat assassin who dives one soft target, vanishes and comes back.",
  "weak": "Being stunned before she ults, crowds, and being hit in cat form (it resets the speed and stops it for 6s).",
  "dont": "Chase the cat. Step 8 metres away from where she vanished, then hit her when she comes back after 3s.",
  "buy": [
   "Spirit Shielding",
   "Slowing Hex",
   "Enchanter's Emblem",
   "Spirit Resilience",
   "Healbane"
  ]
 },
 "celeste": {
  "name": "Celeste",
  "color": "#BBA9E1",
  "tags": [
   "Performer",
   "Disruptive",
   "Dazzling"
  ],
  "page": "knowledge/heroes/others/celeste.md",
  "does": "Unicorn performer with a bouncing orb, light beams and a barrier that silences when it breaks.",
  "weak": "Low health (655) and short range on her cone (10 metres). Burst her through the barrier or wait 4 seconds.",
  "dont": "Break her barrier when you are close and need your abilities. Stop shooting for 4 seconds instead.",
  "buy": [
   "Spirit Resilience",
   "Enchanter's Emblem",
   "Dispel Magic",
   "Reactive Barrier",
   "Silencer"
  ]
 },
 "deadman-danny": {
  "name": "Deadman Danny",
  "color": "#CE8D2A",
  "tags": [
   "Reckless",
   "High-flying",
   "Explosive"
  ],
  "page": "knowledge/heroes/others/deadman-danny.md",
  "does": "Jetpack salesman who drops rockets, dive-bombs and flies you into the sky to crash you.",
  "weak": "Range, slows (they work on him in the air), and missed dives: he stuns himself for 1.3s and loses 10% health.",
  "dont": "Stand on the line of missiles in the ground. Walk around it, they wait 6 seconds.",
  "buy": [
   "Slowing Hex",
   "Spirit Resilience",
   "Battle Vest",
   "Reactive Barrier",
   "Indomitable"
  ]
 },
 "drifter": {
  "name": "Drifter",
  "color": "#9D2C2B",
  "tags": [
   "Stalker",
   "Bloodthirsty",
   "Cruel"
  ],
  "page": "knowledge/heroes/others/drifter.md",
  "does": "Vampire stalker who hunts whoever is alone, blinds the team and teleports behind his mark.",
  "weak": "Grouping up, stuns after he teleports, and being kited past his shotgun range.",
  "dont": "Farm alone on the far side of the map when he is missing. In Eternal Night walk toward your team, not away.",
  "buy": [
   "Battle Vest",
   "Bullet Resilience",
   "Reactive Barrier",
   "Cheat Death",
   "Inhibitor"
  ]
 },
 "dynamo": {
  "name": "Dynamo",
  "color": "#D0B945",
  "tags": [
   "Teamplay",
   "Initiator",
   "Clutch"
  ],
  "page": "knowledge/heroes/others/dynamo.md",
  "does": "Healer and set-up tank whose black hole can win a fight by itself.",
  "weak": "Spread teams, Unstoppable, and being interrupted during Singularity.",
  "dont": "Group up in a doorway or on an objective while Singularity is ready.",
  "buy": [
   "Reactive Barrier",
   "Unstoppable",
   "Silence Wave",
   "Toxic Bullets",
   "Healbane"
  ]
 },
 "graves": {
  "name": "Graves",
  "color": "#D9F334",
  "tags": [
   "Morbid",
   "Area Denial",
   "Necromancer"
  ],
  "page": "knowledge/heroes/others/graves.md",
  "does": "Necromancer who fills an area with Deadheads (chasing skulls) and Ghouls (walking bombs) while her short-range gun drains whoever it touches.",
  "weak": "Range (her gun drops off after about 8 metres), being jumped first, area damage that clears skulls, and heavy melee on the gravestone (two hits break it).",
  "dont": "Trade slowly at close range, or stand and shoot the summons while she stands behind them. Kill her or leave the area.",
  "buy": [
   "Spirit Resilience",
   "Dispel Magic",
   "Enchanter's Emblem",
   "Spellbreaker",
   "Silencer"
  ]
 },
 "grey-talon": {
  "name": "Grey Talon",
  "color": "#5EB083",
  "tags": [
   "Precision",
   "Hunter",
   "Area Denial"
  ],
  "page": "knowledge/heroes/others/grey-talon.md",
  "does": "Archer who snipes from the sky, lays silence traps and steers an exploding owl across the map.",
  "weak": "Divers who reach him between glides, and being pulled down while floating.",
  "dont": "Stand still in a long open lane. Do not sit at low health on the map while the owl is up, go back and heal.",
  "buy": [
   "Enchanter's Emblem",
   "Spirit Shielding",
   "Spirit Resilience",
   "Spellbreaker",
   "Silence Wave"
  ]
 },
 "haze": {
  "name": "Haze",
  "color": "#AC6133",
  "tags": [
   "Assassin",
   "Stealthy",
   "Lethal"
  ],
  "page": "knowledge/heroes/haze/README.md",
  "does": "Turns invisible, puts one person to sleep, and shoots them with bullets that hurt more with every hit.",
  "weak": "Stuns (they end the ult), bullet immunity, bullets sent back, and people who walk out of sight for 6s so the stacks vanish.",
  "dont": "Farm alone on their side when Haze is missing, or keep trading after eating a full magazine. Hide for 6s first.",
  "buy": [
   "Rusted Barrel",
   "Reactive Barrier",
   "Metal Skin",
   "Return Fire",
   "Juggernaut"
  ]
 },
 "holliday": {
  "name": "Holliday",
  "color": "#A35A1B",
  "tags": [
   "Crackshot",
   "Explosive",
   "Apprehender"
  ],
  "page": "knowledge/heroes/others/holliday.md",
  "does": "Trick shooter with explosive barrels, bounce pads and a lasso that drags you to her team.",
  "weak": "Being rushed when the pad is down. Slow firing gun: 8 shots, 2.75s reload.",
  "dont": "Fight next to her barrels. Shoot them early yourself, or step 6 metres back.",
  "buy": [
   "Battle Vest",
   "Spirit Shielding",
   "Reactive Barrier",
   "Silence Wave",
   "Unstoppable"
  ]
 },
 "infernus": {
  "name": "Infernus",
  "color": "#C93C26",
  "tags": [
   "Arsonist",
   "Explosive",
   "Burn Rubber"
  ],
  "page": "knowledge/heroes/others/infernus.md",
  "does": "Fire demon who burns you with his gun and speeds around on a trail of flames.",
  "weak": "Heal reduction, breaking contact so the burn ends in 3 to 6 seconds, and moving away from the fuse.",
  "dont": "Trade slowly. Hit hard and break line of sight. When he glows, dash away, you have more than 3 seconds.",
  "buy": [
   "Dispel Magic",
   "Spirit Resilience",
   "Debuff Reducer",
   "Toxic Bullets",
   "Suppressor"
  ]
 },
 "ivy": {
  "name": "Ivy",
  "color": "#9D8CA9",
  "tags": [
   "Team-up",
   "Disruptor",
   "Rock Solid"
  ],
  "page": "knowledge/heroes/others/ivy.md",
  "does": "Flying gargoyle who tethers to a friend, slows an area with thorns and turns to stone to stun you.",
  "weak": "Splitting the pair (the tether needs line of sight), and hitting her before she picks up: that locks the grab for 3.5s. In the air only a stun, sleep or root ends it.",
  "dont": "Shoot the statue. Keep moving for 3 seconds and save a dash, she follows you and the slam reaches 6 metres.",
  "buy": [
   "Dispel Magic",
   "Toxic Bullets",
   "Inhibitor",
   "Healbane",
   "Indomitable"
  ]
 },
 "kelvin": {
  "name": "Kelvin",
  "color": "#74ABBC",
  "tags": [
   "Protector",
   "Explorer",
   "Ice Cold"
  ],
  "page": "knowledge/heroes/others/kelvin.md",
  "does": "Ice healer who controls space with grenades, a floating ice road and a dome that splits fights.",
  "weak": "Haze and other gun carries. Being shot off his ice road.",
  "dont": "Keep hitting someone inside the dome from outside. It blocks everything. Take the free 5 seconds to fight the ones who are out.",
  "buy": [
   "Enduring Speed",
   "Toxic Bullets",
   "Healbane",
   "Inhibitor",
   "Dispel Magic"
  ]
 },
 "lady-geist": {
  "name": "Lady Geist",
  "color": "#218440",
  "tags": [
   "Lifesteal",
   "Self Damage",
   "Fatale"
  ],
  "page": "knowledge/heroes/others/lady-geist.md",
  "does": "Lifesteal mage who pays with her own health, drains it back, and can swap health bars with you.",
  "weak": "Heal reduction, breaking her line of sight during the drain, and long games.",
  "dont": "Duel her at close range while she is low. That is when she swaps. Finish from more than 6 metres away.",
  "buy": [
   "Inhibitor",
   "Toxic Bullets",
   "Healbane",
   "Spirit Resilience",
   "Silencer"
  ]
 },
 "lash": {
  "name": "Lash",
  "color": "#4174BB",
  "tags": [
   "Initiator",
   "High-Flying",
   "Arrogant"
  ],
  "page": "knowledge/heroes/others/lash.md",
  "does": "Flying diver who grapples in, stomps for huge damage and slams several people at once.",
  "weak": "Being pulled out of the air, breaking line of sight while he locks on, and burst after he lands.",
  "dont": "Stand in the open with teammates when he hangs in the air with whips out. Get behind a wall, he loses the lock.",
  "buy": [
   "Slowing Hex",
   "Spirit Resilience",
   "Spirit Shielding",
   "Spellbreaker",
   "Unstoppable"
  ]
 },
 "mcginnis": {
  "name": "McGinnis",
  "color": "#23549D",
  "tags": [
   "Inventor",
   "Support",
   "Disruption"
  ],
  "page": "knowledge/heroes/others/mcginnis.md",
  "does": "Engineer who fills an area with turrets, walls off fights and rains rockets.",
  "weak": "Fighting where she is not set up, killing turrets first, and flanking her while she channels rockets.",
  "dont": "Chase her into her own nest. Do not ignore her turrets: they have only 100 health plus 10 per level.",
  "buy": [
   "Spirit Resilience",
   "Enchanter's Emblem",
   "Toxic Bullets",
   "Monster Rounds",
   "Knockdown"
  ]
 },
 "mina": {
  "name": "Mina",
  "color": "#A9171E",
  "tags": [
   "Harasser",
   "Nimble",
   "Vexing"
  ],
  "page": "knowledge/heroes/others/mina.md",
  "does": "Tiny vampire who pokes with bitey bullets, blinks around and releases a cloud of silencing bats.",
  "weak": "The lowest health of all heroes: 630 plus 29 per level. One catch kills her.",
  "dont": "Let her farm free bites on you from range in lane. Back off when the bite meter is nearly full.",
  "buy": [
   "Spirit Resilience",
   "Enchanter's Emblem",
   "Spirit Shielding",
   "Slowing Hex",
   "Dispel Magic"
  ]
 },
 "mirage": {
  "name": "Mirage",
  "color": "#6A2E68",
  "tags": [
   "Bodyguard",
   "Traveller",
   "Focused"
  ],
  "page": "knowledge/heroes/others/mirage.md",
  "does": "Desert bodyguard who marks you with bullets, lifts you in a tornado and teleports to any fight on the map.",
  "weak": "Damage during the 3 second teleport wait (until it is maxed). Burst. He is one of the weakest heroes right now.",
  "dont": "Shoot him in the 4 seconds after the tornado. Wait it out.",
  "buy": [
   "Dispel Magic",
   "Spirit Resilience",
   "Battle Vest",
   "Armor Piercer",
   "Healbane"
  ]
 },
 "mo-and-krill": {
  "name": "Mo & Krill",
  "color": "#C58428",
  "tags": [
   "Tag-Team",
   "Initiator",
   "Burrower"
  ],
  "page": "knowledge/heroes/others/mo-and-krill.md",
  "does": "Burrowing tank duo who pop up under you and hold one target down.",
  "weak": "Heal reduction, percent-health damage, and catching them once Burrow is used.",
  "dont": "Waste bullets while they burrow. Shoot when they pop up. Help the person they are holding, they cannot move either.",
  "buy": [
   "Reactive Barrier",
   "Indomitable",
   "Silence Wave",
   "Toxic Bullets",
   "Healbane"
  ]
 },
 "nurse-harrow": {
  "name": "Nurse Harrow",
  "color": "#55C9BA",
  "tags": [
   "Strict",
   "Terrifying",
   "Savior"
  ],
  "page": "knowledge/heroes/others/nurse-harrow.md",
  "does": "Creepy healer who collects leeches, heals with needle bullets and scares everyone who looks at her.",
  "weak": "Heal reduction, being jumped, and turning around. She does 50% damage to people facing away.",
  "dont": "Look at her during the ult. Turn your back, or step behind a wall. Do not blow your burst during vapors, hit when they end.",
  "buy": [
   "Inhibitor",
   "Toxic Bullets",
   "Healbane",
   "Indomitable",
   "Spirit Resilience"
  ]
 },
 "paige": {
  "name": "Paige",
  "color": "#258F63",
  "tags": [
   "Helpful",
   "Protector",
   "Booksmart"
  ],
  "page": "knowledge/heroes/others/paige.md",
  "does": "Backline helper who shields allies, roots whole areas and sends a map-wide charge of knights.",
  "weak": "Being dived. She is one of the softest heroes and her root takes 1.25s to go off.",
  "dont": "Shoot the ally who is wearing the shield. Swap target or wait 5 to 7 seconds. Do not stay in the glowing circle, and do not line up down a street when you hear the horses.",
  "buy": [
   "Spirit Resilience",
   "Dispel Magic",
   "Reactive Barrier",
   "Indomitable",
   "Silencer"
  ]
 },
 "paradox": {
  "name": "Paradox",
  "color": "#983952",
  "tags": [
   "Calculated",
   "Disruptor",
   "Tactician"
  ],
  "page": "knowledge/heroes/others/paradox.md",
  "does": "Time trickster who swaps places with you into her team, and slows time with a wall and a grenade.",
  "weak": "Being rushed after the swap is used (95 seconds, 65 upgraded), and close fights.",
  "dont": "Shoot through her Time Wall. It stops your bullets and makes hers hit harder.",
  "buy": [
   "Reactive Barrier",
   "Battle Vest",
   "Spirit Resilience",
   "Indomitable",
   "Cheat Death"
  ]
 },
 "pocket": {
  "name": "Pocket",
  "color": "#858617",
  "tags": [
   "Trickster",
   "Burst Damage",
   "Frogs"
  ],
  "page": "knowledge/heroes/others/pocket.md",
  "does": "Suitcase kid who teleports in with a cloak, bursts a group and hides in the case.",
  "weak": "One of the three lowest win rates in the game. Silence and stuns between cloak and satchel.",
  "dont": "Chase the suitcase. Stand 12 metres away (16 maxed) when it opens, it explodes.",
  "buy": [
   "Spirit Shielding",
   "Spirit Resilience",
   "Enchanter's Emblem",
   "Spellbreaker",
   "Silence Wave"
  ]
 },
 "rat-king": {
  "name": "Rat King",
  "color": "#733033",
  "tags": [
   "Scrappy",
   "Regal",
   "Tenacious"
  ],
  "page": "knowledge/heroes/others/rat-king.md",
  "does": "Tanky brawler who bombs an area with scrap, strips your bullet resist with rats and leads team pushes under a banner.",
  "weak": "Long games, melee divers and percent-health damage. A dash shakes a rat off.",
  "dont": "Fight under his banner. Back off 12 to 17 seconds and fight when it is gone. Do not empty a magazine into Royal Pestments, some of it comes back at you.",
  "buy": [
   "Bullet Resilience",
   "Battle Vest",
   "Siphon Bullets",
   "Toxic Bullets",
   "Escalating Exposure"
  ]
 },
 "rem": {
  "name": "Rem",
  "color": "#5383D1",
  "tags": [
   "Helpful",
   "Tiny",
   "zZzzZ"
  ],
  "page": "knowledge/heroes/others/rem.md",
  "does": "Sleepy little helper who rides on teammates, heals them and puts whole teams to sleep.",
  "weak": "Very low health (650 plus 30 per level). Naptime goes through walls, so only distance saves you: get about 24 metres away.",
  "dont": "Hide behind a wall from Naptime, it sees through walls. Do not stand grouped, and do not leave the ult for the end: spread the moment it starts.",
  "buy": [
   "Indomitable",
   "Reactive Barrier",
   "Toxic Bullets",
   "Healbane",
   "Silence Wave"
  ]
 },
 "seven": {
  "name": "Seven",
  "color": "#CC861E",
  "tags": [
   "High Voltage",
   "Merciless",
   "Area Denial"
  ],
  "page": "knowledge/heroes/seven/README.md",
  "does": "Farms fast, stuns a whole group with a charge you can see coming, then floats up and shocks everyone in sight.",
  "weak": "Walls (the ult needs to see you), any stun or lift during the ult, being hunted alone in the jungle, and weak damage in lane.",
  "dont": "Stand next to friends or troopers while Power Surge is on, keep the charge on you in a group, or fight under the cloud. Walk behind a wall, or stay past 30m. Silence does not stop an ult that is already running.",
  "buy": [
   "Spirit Resilience",
   "Reactive Barrier",
   "Dispel Magic",
   "Knockdown",
   "Healbane",
   "Toxic Bullets"
  ]
 },
 "shiv": {
  "name": "Shiv",
  "color": "#E52A68",
  "tags": [
   "Rage",
   "Bleed",
   "Repeat"
  ],
  "page": "knowledge/heroes/others/shiv.md",
  "does": "Knife brawler who bleeds you, spreads damage he takes over time, and executes you at low health.",
  "weak": "Steady gunfire, heal reduction, and shutting him down before rage. Haze is his worst enemy.",
  "dont": "Sit at a quarter health in his line of sight. Back up before he gets the kill, because a kill gives him another leap for 12s.",
  "buy": [
   "Dispel Magic",
   "Slowing Hex",
   "Spirit Resilience",
   "Toxic Bullets",
   "Healbane"
  ]
 },
 "silver": {
  "name": "Silver",
  "color": "#BFBC9F",
  "tags": [
   "Feral",
   "Hot Mess",
   "Transformation"
  ],
  "page": "knowledge/heroes/others/silver.md",
  "does": "Shotgun girl who becomes a werewolf when her bloodlust fills.",
  "weak": "Slows, stuns and high ground while she is a wolf (15 seconds, you cannot simply outrun her). In wolf form headshots hurt her 20% more. Then she is a slow shotgun user with 2 stamina.",
  "dont": "Leave her at 20% health and turn away. That is when she transforms by herself and heals.",
  "buy": [
   "Battle Vest",
   "Rebuttal",
   "Bullet Resilience",
   "Fortitude",
   "Cheat Death"
  ]
 },
 "sinclair": {
  "name": "Sinclair",
  "color": "#6B6B6B",
  "tags": [
   "Trickster",
   "Copycat",
   "Versatile"
  ],
  "page": "knowledge/heroes/others/sinclair.md",
  "does": "Magician who hexes you into a rabbit, bounces bolts around corners and copies your team's ults.",
  "weak": "Divers and gun carries. 695 health. The hex takes 0.9s to go off.",
  "dont": "Walk in a straight line at them from far away, the bolt gets stronger the longer it flies.",
  "buy": [
   "Spirit Resilience",
   "Spirit Shielding",
   "Spellbreaker",
   "Silencer",
   "Indomitable"
  ]
 },
 "solomon": {
  "name": "Solomon",
  "color": "#AA9E7E",
  "tags": [
   "Strategist",
   "Focused",
   "Checkmate"
  ],
  "page": "knowledge/heroes/others/solomon.md",
  "does": "Chess player who places bishops, rooks and a queen on the ground and executes low-health heroes.",
  "weak": "Moving. Most of his damage is on marked squares. His gun has 8 shots and he is easy to jump.",
  "dont": "Stand near a wall when the rooks are out, they come back. Do not stand on diagonals of the bishop.",
  "buy": [
   "Reactive Barrier",
   "Spirit Resilience",
   "Dispel Magic",
   "Indomitable",
   "Spirit Shielding"
  ]
 },
 "the-doorman": {
  "name": "The Doorman",
  "color": "#B77528",
  "tags": [
   "Disorienting",
   "Map Control",
   "Mind Games"
  ],
  "page": "knowledge/heroes/others/the-doorman.md",
  "does": "Hotel doorman with teleport doors, a bell that ruins your aim and an ult that removes you from the fight.",
  "weak": "Close pressure. The ult only reaches 7 metres with a 1 second cast, and his gun holds 8 shots.",
  "dont": "Wait in the hotel. Run straight for the elevator exit. And do not chase through a door without checking who is on the other side.",
  "buy": [
   "Reactive Barrier",
   "Grit",
   "Spirit Shielding",
   "Dispel Magic",
   "Indomitable"
  ]
 },
 "venator": {
  "name": "Venator",
  "color": "#BD3599",
  "tags": [
   "Devout",
   "Arms Expert",
   "Tactical"
  ],
  "page": "knowledge/heroes/others/venator.md",
  "does": "Vampire hunter with a crossbow, traps, a shotgun blast that pins you to walls and an execute.",
  "weak": "Bullet resist, long range, and games that go past 25 minutes. He has no real escape.",
  "dont": "Lean on walls or dash through a dark doorway, that is where traps are.",
  "buy": [
   "Battle Vest",
   "Bullet Resilience",
   "Dispel Magic",
   "Reactive Barrier",
   "Fortitude"
  ]
 },
 "victor": {
  "name": "Victor",
  "color": "#658B6F",
  "tags": [
   "You",
   "Can't",
   "Kill Me"
  ],
  "page": "knowledge/heroes/others/victor.md",
  "does": "Self-healing brawler who hurts everyone near him, himself included, and gets back up when he dies.",
  "weak": "Heal reduction, range and patience. Only his battery reaches past 10 metres (28).",
  "dont": "Stand on his body. When he dies with the ult up, move 18 metres away, reload, then kill him again at half or full health.",
  "buy": [
   "Crippling Headshot",
   "Toxic Bullets",
   "Healbane",
   "Spirit Resilience",
   "Enchanter's Emblem"
  ]
 },
 "vindicta": {
  "name": "Vindicta",
  "color": "#A2C7E5",
  "tags": [
   "Sniper",
   "Soaring",
   "One Shot Kill"
  ],
  "page": "knowledge/heroes/others/vindicta.md",
  "does": "Flying sniper who pins you to a spot and finishes low targets from anywhere.",
  "weak": "Pull her down, burst from the air, or walls between you. 715 health and only 30 more per level.",
  "dont": "Walk home through the open at half health while she is alive. Break line of sight first.",
  "buy": [
   "Slowing Hex",
   "Fortitude",
   "Spirit Shielding",
   "Spirit Resilience",
   "Spellbreaker"
  ]
 },
 "violet": {
  "name": "Violet",
  "color": "#653cbc",
  "tags": [
   "Ambitious",
   "Nimble",
   "Creative"
  ],
  "page": "knowledge/heroes/others/violet.md",
  "does": "Painter whose bullets come to life and who draws a portrait of you to stun you.",
  "weak": "Breaking line of sight for half a second kills the sketch. Ink walls break to a heavy melee.",
  "dont": "Stand in her sight for 2.6 seconds. In the ult circle, either stay in and fight or leave after 6 seconds, do not run out silenced.",
  "buy": [
   "Dispel Magic",
   "Spirit Resilience",
   "Reactive Barrier",
   "Battle Vest",
   "Indomitable"
  ]
 },
 "viscous": {
  "name": "Viscous",
  "color": "#319826",
  "tags": [
   "Evasive",
   "Disruptor",
   "Gooey"
  ],
  "page": "knowledge/heroes/others/viscous.md",
  "does": "Goo creature who cubes himself or friends, punches from the ground and rolls around as a big ball.",
  "weak": "Cooldowns: cube 42 seconds, ball 150. Bait them.",
  "dont": "Shoot the cube. Look away, hit someone else, come back when it breaks after 3 to 4 seconds.",
  "buy": [
   "Spirit Resilience",
   "Reactive Barrier",
   "Rebuttal",
   "Dispel Magic",
   "Unstoppable"
  ]
 },
 "vyper": {
  "name": "Vyper",
  "color": "#A7AD00",
  "tags": [
   "Gunner",
   "Slippery",
   "Rat-a-Tat"
  ],
  "page": "knowledge/heroes/others/vyper.md",
  "does": "Snake gunner who slides circles around you, poisons you and turns people to stone.",
  "weak": "Range past 20 metres, stuns, and tanky targets. 740 health and no real escape once she stops sliding.",
  "dont": "Stand next to teammates when her bola is ready, or let venom pop: it takes 3 seconds, so dispel it in that time, running does not help.",
  "buy": [
   "Battle Vest",
   "Dispel Magic",
   "Bullet Resilience",
   "Inhibitor",
   "Indomitable"
  ]
 },
 "warden": {
  "name": "Warden",
  "color": "#4D68A3",
  "tags": [
   "Initiator",
   "Fearless",
   "One Man Army"
  ],
  "page": "knowledge/heroes/others/warden.md",
  "does": "Tanky gunner who traps you, runs you down and drains the whole fight with his ult.",
  "weak": "Being kited, and leaving Last Stand. It only reaches 11 metres (15 upgraded).",
  "dont": "Stay inside Last Stand hoping to kill him. It heals him 70% or more of what it does, and he takes half damage or less while he charges it. Walk out, come back after 6 to 10 seconds.",
  "buy": [
   "Dispel Magic",
   "Silencer",
   "Toxic Bullets",
   "Inhibitor",
   "Healbane"
  ]
 },
 "wraith": {
  "name": "Wraith",
  "color": "#944D78",
  "tags": [
   "Duelist",
   "Isolator",
   "Telekinetic"
  ],
  "page": "knowledge/heroes/wraith/README.md",
  "does": "Shoots fast to charge magic cards, throws the cards for burst, teleports out, and lifts one person with the ult.",
  "weak": "Early pressure, being hunted in the jungle, anything that turns off movement abilities, slowed fire rate.",
  "dont": "Stand alone within 10m when the lift is ready, or give a free farm until 30 minutes.",
  "buy": [
   "Slowing Hex",
   "Rusted Barrel",
   "Reactive Barrier",
   "Battle Vest",
   "Spirit Resilience"
  ]
 },
 "yamato": {
  "name": "Yamato",
  "color": "#625789",
  "tags": [
   "Relentless",
   "Acrobatics",
   "Pursuer"
  ],
  "page": "knowledge/heroes/others/yamato.md",
  "does": "Sword duelist with a grapple and an ult where nothing can stop her.",
  "weak": "Kiting the 5 seconds of ult. The 1.4 second Power Slash charge is easy to see and step away from.",
  "dont": "Use stuns or sleep in her ult, they do nothing. Run, then fight when she turns back.",
  "buy": [
   "Spirit Resilience",
   "Silence Wave",
   "Rebuttal",
   "Toxic Bullets",
   "Healbane"
  ]
 }
}

// every item in the shop, to find their names in the notes
const ITEMS = ["Extra Charge", "Extra Spirit", "Golden Goose Egg", "Mystic Burst", "Mystic Expansion", "Mystic Regeneration", "Rusted Barrel", "Spirit Strike", "Arcane Surge", "Bullet Resist Shredder", "Cold Front", "Compress Cooldown", "Duration Extender", "Improved Spirit", "Mystic Slow", "Mystic Vulnerability", "Quicksilver Reload", "Slowing Hex", "Spirit Sap", "Suppressor", "Decay", "Disarming Hex", "Greater Expansion", "Knockdown", "Radiant Regeneration", "Rapid Recharge", "Silence Wave", "Spirit Snatch", "Superior Cooldown", "Superior Duration", "Surge of Power", "Tankbuster", "Torment Pulse", "Arctic Blast", "Boundless Spirit", "Cursed Relic", "Echo Shard", "Escalating Exposure", "Ethereal Shift", "Focus Lens", "Lightning Scroll", "Magic Carpet", "Mercurial Magnum", "Mystic Reverb", "Refresher", "Scourge", "Spirit Burn", "Transcendent Cooldown", "Vortex Web", "Extra Health", "Extra Regen", "Extra Stamina", "Grit", "Healing Rite", "Melee Lifesteal", "Rebuttal", "Sprint Boots", "Battle Vest", "Bullet Lifesteal", "Debuff Reducer", "Enchanter's Emblem", "Enduring Speed", "Guardian Ward", "Healbane", "Healing Booster", "Reactive Barrier", "Restorative Locket", "Return Fire", "Spirit Lifesteal", "Spirit Shielding", "Trophy Collector", "Weapon Shielding", "Bullet Resilience", "Counterspell", "Dispel Magic", "Fortitude", "Fury Trance", "Healing Nova", "Lifestrike", "Majestic Leap", "Metal Skin", "Rescue Beam", "Spirit Resilience", "Stamina Mastery", "Veil Walker", "Warp Stone", "Cheat Death", "Colossus", "Divine Barrier", "Diviner's Kevlar", "Healing Tempo", "Indomitable", "Infuser", "Inhibitor", "Juggernaut", "Leech", "Phantom Strike", "Plated Armor", "Siphon Bullets", "Spellbreaker", "Unstoppable", "Vampiric Burst", "Witchmail", "Close Quarters", "Extended Magazine", "Headshot Booster", "High-Velocity Rounds", "Monster Rounds", "Rapid Rounds", "Restorative Shot", "Active Reload", "Fleetfoot", "Intensifying Magazine", "Kinetic Dash", "Long Range", "Melee Charge", "Mystic Shot", "Opening Rounds", "Recharging Rush", "Slowing Bullets", "Spirit Shredder", "Split Shot", "Stalker", "Swift Striker", "Titanic Magazine", "Weakening Headshot", "Alchemical Fire", "Ballistic Enchantment", "Berserker", "Blood Tribute", "Burst Fire", "Cultist Sacrifice", "Escalating Resilience", "Express Shot", "Headhunter", "Heroic Aura", "Hollow Point", "Hunter's Aura", "Point Blank", "Shadow Weave", "Sharpshooter", "Spirit Rend", "Tesla Bullets", "Toxic Bullets", "Weighted Shots", "Armor Piercer", "Capacitor", "Crippling Headshot", "Crushing Fists", "Frenzy", "Glass Cannon", "Lucky Shot", "Ricochet", "Silencer", "Spellslinger", "Spiritual Overflow"]
