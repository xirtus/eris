<h1 align="center">Eris</h1>

<p align="center"><b>Everybody in your game lives here: people, animals, enemies and drivers.</b></p>

<p align="center"><img src="docs/media/town-at-night.jpg" alt="A town seen from above at eight in the evening: lit windows, a crowd in the bar, hearts over couples, two streets glowing red, and a list of what just happened" width="100%"></p>

<p align="center"><i>Monday, 20:01. The bar is full, the mill is dark, and people avoid the red streets.<br>142 people and 148 wild animals, each with needs, a past and a reason for being where they are.</i></p>

---

Eris is the AI of the [Foreplay](https://github.com/xirtus/foreplay) game engine, written in Rust. People get hungry, tired, lonely and bored. Food costs money, money takes a job, and a job takes a boss who says yes. Deer need water, and so does the puma. Out of that come friendships, rents, romances, robberies, extinctions and stories that nobody wrote.

It works for any kind of game, from a single guard to a city, and it is made for games with real characters in a 3D world. **Eris decides what somebody wants. Instinct, Foreplay's procedural animation, moves the body that goes and gets it.**

There is no script, no language model and no server. It runs offline, and the same seed gives the same lives.

**Contents:** [One true story](#one-true-story) · [The economy](#it-is-an-economy) · [People](#people) · [Animals](#animals) · [From a wish to a movement](#from-a-wish-to-a-movement) · [The player](#the-player-is-one-more-person) · [Size and speed](#size-and-speed) · [Use it](#use-it) · [What works today](#what-works-today) · [The whole stack](#the-whole-stack)

## One true story

This is copied from a run (`--seed 2`, 90 days) of [Eris as it was on 26 December 2026](https://github.com/xirtus/eris/tree/202270dba51ebe440c473cbf5e33ebea9d332991). A newer Eris tells another story from the same seed. Each line was caused by an earlier one.

```text
Day  3 Wed 18:46  Paolo Doyle lent Nils Locke $40.
Day  4 Thu 17:57  Nils Locke was seen stealing food at Corner Grocery by Leo Osei.
Day  4 Thu 18:51  Officer Mina Wolfe arrested Nils Locke at 32 Church Street: 2 days in jail.
Day  6 Sat 18:51  Nils Locke was let out of jail.
Day 10 Wed 21:00  Nils Locke and Mina Lamb argued about trouble with the law.
Day 10 Wed 21:00  Mina Lamb and Nils Locke broke up over trouble with the law, and moved out.
Day 16 Tue 20:05  Mina Lamb drove into Noor Ruiz near 75 Mill Street at 55 km/h.
Day 18 Thu 08:52  The dog was ill from coolant at 72 Mill Street.
```

A man steals food, and two weeks later a dog is ill. No rule connects them. A theft led to jail, jail to a broken heart, and a broken heart to a car crash. The crash left coolant on the road, and a dog walked through it.

Events remember what caused them, so you can ask *why*. Some have no earlier cause: the weather, a birth, somebody's own nature.

## It is an economy

The word *economy* once meant the running of a house. In Eris a body is a house, and so is a family, a den, a shop, a town and a forest. Each takes something in, keeps some, uses it up, and lets something go. What one lets go of, another lives on.

Money is only one of the things that go round. So are food, rooms, work, water, trust, affection, fear and gossip.

```mermaid
flowchart TB
  subgraph Town
    N[Hunger, sleep,<br>company, love] --> D{What now?}
    D --> J[Work] --> M[Money]
    M --> F[Food] --> N
    M --> R[Rent] --> O[Owners] --> B[Loans and<br>new shops] --> J
    M --> W[The bar] --> T[Friends, dates,<br>gossip, fights] --> N
    D -->|no way left| C[Borrow, beg, steal] --> L[Witnesses,<br>police, jail] --> D
  end
  subgraph Wild
    G[Grass] --> P[Deer, rabbits, mice] --> H[Pumas, coyotes, owls] --> S[Scavengers]
    A[(Waterhole)] --- P
    A --- H
  end
  F ---|fishing and hunting| A
  F -->|scraps and bins| S
  T -->|spills, crashes| S
```

- **Money only changes hands.** A test adds up every purse, till and bank before and after, and nothing may be missing.
- **Prices move by themselves.** Food gets dear when the store runs low. Traders then find the trip worth making. A job that nobody wants pays more each week.
- **Things run out.** A lake can be fished empty, and a kind of animal can die out.

<p align="center"><img src="docs/media/four-years-of-food.svg" alt="Food price and food in store over four simulated years. The price of a meal's groceries falls to about six dollars in early summer and climbs to between ten and twelve dollars around the start of winter." width="100%"></p>

## People

<p align="center"><img src="docs/media/one-persons-days.svg" alt="Three days of one simulated student: what she does, how hungry and tired she is and how much money she has" width="100%"></p>

Rosa goes to college, sleeps when she is worn out, catches her supper at the waterhole and has two dates in three days. College and shops keep hours. The rest is her own doing, and everybody else in town has a life as full as this.

| They need | So they | And it can go wrong |
| --- | --- | --- |
| **Food** | cook, eat out, shop, fish, pick berries, hunt, queue for soup | go hungry, borrow, beg or steal |
| **Sleep** | go home to bed | miss a shift, doze off before a date, drive badly |
| **A home** | rent a room, take out a mortgage, move somewhere cheaper or safer | owe rent, lose the room, take the bus out of town |
| **Money** | work, look for work, sell the car, open a shop | get fired, laid off or refused, turn to robbery |
| **Company** | visit friends, go to the bar, join a club, give a party | fall out, gossip, or give a party nobody comes to |
| **Love** | flirt, date, kiss, move in, marry, have children | get turned down, stood up, jealous, or left |
| **To feel clean, well and safe** | wash, see the clinic, walk a longer way round | get hooked on drink or cards, keep a limp for life |

### Apartments and owners

<img align="right" src="docs/media/one-persons-card.jpg" width="300" alt="The card of Leo Osei: a clerk who owns the Thimble Hotel, three studios and four flats, is married and has two children, with bars for hunger, stress, tiredness, loneliness and health">

Every home and shop has an owner, a rent and a price. Owners are the people who live there, landlords in town, the town itself, or somebody rich and far away.

A room near the shops or the college costs more. A street where bad things happen gets a name, and its rents fall. A cold landlord asks for more than a kind one. Miss four weeks of the mortgage and the bank takes the house.

One building can hold many lives: a hotel, an office, a lab, studios and flats, each with its own rent. In a run of 240 days, Felix Marsh bought 51 Canal Street for $230,000, the bank took Dot's Diner, and Dov Frost rented studio 4C to make songs for owls.

### Jobs

There are ten trades, from cook to researcher, each with a wage and a skill to learn. A boss can say no for want of a post, a skill, a clean record, or any liking for you. Mills lose orders and lay people off. Unhappy workers form a guild, ask for a raise, and strike if they don't get one. A shop that can't pay its rent goes under and stands empty until somebody with savings tries again.

### Watering holes

The bar is where the town meets. People come because they are lonely, bored or thirsty for more than water. They make friends there, keep or break promises, and hear stories about each other, some of them wrong. A spilled glass makes the floor slippery and sticks to a paw.

<br clear="right">

### Love, family and trust

Nobody is written for anybody. Everybody has something about them and something they look for, and it need not go both ways. Any two grown people can fall in love if they suit each other and happen to keep meeting. A no takes weeks to get over.

Trust is separate from liking. It grows slowly from kept promises and falls fast with a broken one. A few memories stay for life and can change who somebody is: a burglary leaves them more fearful, a rescue kinder.

Children live at home and cost money, and nothing in the simulation can happen to them. At eighteen they join the town, with something of each parent.

### Crime, police and rumor

Theft needs a chance and a reason. Whoever saw it may tell the police, or a friend, or sell what they know. Officers search, find or give up, and some take bribes. The police walk where the most has happened, and people learn which corners to avoid.

### Getting hurt

<p align="center"><img src="docs/media/fight-on-the-plaza.jpg" alt="On a sunny plaza with a fountain and café tables, one man kicks at the chin of another, who holds up his fists. A guitarist and people at the bar are behind them" width="100%"></p>
<p align="center"><i>Two people of Fernbank Island who came to blows. Whatever lands here, they carry for days.</i></p>

A blow is not a number taken off a health bar. How it came, where it landed and how hard decide between 47 injuries, from a black eye to a broken thigh. Each has a healing time of its own. Bare fists mostly bruise. How badly a car hurts somebody follows its speed, as counted in real crashes.

Then it is up to the person. Pain and a friend speak for the clinic. Pride, money, a shift that starts and trouble with the police speak against it. What nobody looks after heals badly.

<p align="center"><img src="docs/media/on-crutches.jpg" alt="Two moments of a man crossing a plaza on two forearm crutches, his left foot in plaster and held off the ground" width="100%"></p>
<p align="center"><i>A broken foot goes into plaster and its owner onto crutches. An arm goes into a sling.</i></p>

## Animals

<p align="center"><img src="docs/media/animals-in-the-ravine.jpg" alt="Nine pictures from a forest ravine: a puma walking, a puma going for a deer beside an elk, an elk grazing, a fox by a waterfall, a coyote, a bobcat, a hare, a squirrel, and a vulture at a dead deer" width="100%"></p>

Animals live by the same rules, with their own needs: food, water, rest and safety. These are from Rainline, a forest in Foreplay. Eris decides when each one eats, drinks, hunts or hides. [Fauna](https://github.com/xirtus/fauna) grows the bodies.

- **Everybody shares the water.** Prey must drink, and hunters know it. An animal that was frightened somewhere stays away for a while. It also learns the hour: in a test with hunters at the water every dusk, deer took 26% of their drinks at that hour, against 37% without the learning.
- **The chain holds together.** Mice live on grass and owls on mice, so the owl starves where the mice are gone. Bears come for the salmon in autumn and sleep through the winter. What salmon nobody catches will spawn next year's run.
- **Leftovers are food.** Crows and coyotes finish what the puma leaves. Raccoons know when the diner shuts.
- **A hunt is played out.** No dice decide a kill. The hunter creeps up on the slowest of the herd: the old, the young or the hurt. Then both run, and speed, breath and distance settle it.
- **Water has its own dangers.** A hippo attacks who comes too near, and sooner with a calf beside it. A hungry crocodile waits at the edge.
- **Some play.** Curious animals come to look at you, go round you, push toys about and get bored. The dolphins of Foreplay's reef do.

<p align="center"><img src="docs/media/watering-holes.svg" alt="When each kind of animal is at the waterhole by hour, and when people are at the bar. Deer drink at dawn, hawks by day, raccoons, coyotes and the puma in the evening and at night. The bar fills from six in the evening to two at night." width="100%"></p>

There are 44 kinds of animal, and four ready food webs: a North American **forest**, a southern **swamp**, an African **savanna**, and **Monterey Bay** with its whales, seals, sharks and orcas through the year. They say how many of each kind live there, what each eats in a day, and how fast it grows back. Each number has its source in the code, or the word "guess".

## From a wish to a movement

```mermaid
flowchart LR
  E["<b>Eris</b><br>thirsty, and the<br>fountain is near"] --> P["<b>The way there</b><br>walk, run, vault,<br>climb, swim"] --> I["<b>Instinct</b><br>steps, balance,<br>hands on the bowl"] --> B["<b>Genny</b> and <b>Fauna</b><br>the body you see"]
  B -->|"how it went, what it cost"| E
```

Eris never plays an animation. It says where somebody wants to go, what they look at and what they mean to do. The body reports back what it cost, so a tired fighter hangs back and somebody with a bad leg takes longer.

<table>
<tr>
<td width="62%"><img src="docs/media/people-at-the-bar.jpg" alt="A man sits at an outdoor bar in a small town square while another walks up"></td>
<td width="38%"><img src="docs/media/drinking-fountain.jpg" alt="A man bends over a drinking fountain, one hand on the bowl"></td>
</tr>
<tr>
<td><b>He came by himself.</b> Things in the world draw people by need, age, hour and habit. Each seat takes one person.</td>
<td><b>The same wish, another thing.</b> Eris picks the fountain. Instinct does the bending and drinking.</td>
</tr>
<tr>
<td><img src="docs/media/bear-drinks.jpg" alt="A brown bear drinks from a creek while a raccoon walks along the shore"></td>
<td><img src="docs/media/dolphins.jpg" alt="Four moments of a dolphin leaping out of the sea"></td>
</tr>
<tr>
<td><b>A bear at its own watering hole.</b> Same drives, different body.</td>
<td><b>Leaping because it feels like it.</b> Playful or fast dolphins leap more.</td>
</tr>
</table>

Feelings show too. Eris tells a face what its owner feels, and tells the game who is holding hands, dancing, kissing, arguing or grieving with whom.

**Drivers** are people with somewhere to be. Late for work, they rush and follow closely. Tired, drunk or upset, they look away more. Accidents follow from that. `world.driving_reasons(id)` tells you why somebody drives the way they do.

<p align="center"><img src="docs/media/on-an-errand.jpg" alt="A blue car with a driver at the wheel on a city street" width="80%"></p>

<p align="center"><i>A driver on the shared island, on an errand of their own. The street is quiet, but the trip is real.</i></p>

**Enemies** notice only what they see or hear. They take turns, search, hide, flee and call for help. In Foreplay's sandbox game, press **T** to read their minds.

### One day in town

<p align="center"><img src="docs/media/a-day-in-town.webp" alt="Three short scenes from a hill town. Thalia has breakfast at a café at seven. Selene, one arm in a sling, crosses the plaza at half past ten to buy food. Vesna, her broken arm in a sling, eats out in the evening" width="100%"></p>
<p align="center"><i>Three moments of one day in Fernbank Island's hill town. Eris decided who goes where, and the captions are its own reasons. Only the two hurt arms were chosen for the film.</i></p>

## The player is one more person

The player has the same purse, landlord, boss and police as everybody else. Rent a room, ask for work, open a shop, fish, steal, get caught, stand for mayor. Ask any grown person out, and they answer by the same rules they use for each other. They may ask first.

```rust
let me = world.join(0, "Robin Vale", 27);
for what in world.choices() {                // everything possible here and now
    println!("{}", world.choice_says(what));
}
```

## Size and speed

<p align="center"><img src="docs/media/valley-city.jpg" alt="A city of thousands of buildings in a green valley between mountains" width="100%"></p>

<p align="center"><i>Foreplay's shared island. Eris houses 49,000 people in its buildings.</i></p>

Nobody is asked anything until they have something to decide, and far away neighborhoods live a day at a time, packed into bytes. Near the player, everybody is really there. When you walk up to somebody, nothing about their day is made up on the spot.

| Measured on a 4-core cloud machine, no graphics card | |
| --- | --- |
| One town of 84 people and its animals, 90 days | 1.1 seconds |
| 2,863 beings, one game minute | 0.17 ms on average, 7 ms at worst |
| The island, 49,000 people, one game day (an hour of play) | 3.2 seconds |
| Memory for one person with their past | under 1,000 bytes after 300 days, checked by a test |

A city of 1.2 million people was measured earlier, on 23 December 2026: about 75 seconds of a 4-core machine for each game day, and under 500 MB on its third day.

## Use it

The code here is copied from [Foreplay](https://github.com/xirtus/foreplay/tree/master/crates/foreplay-eris) every six hours. **Please send code changes there**, because it is the one place where the code is edited.

You need [Rust](https://rustup.rs). Eris has no renderer, so it runs in a terminal, on a server or in a browser.

```sh
git clone https://github.com/xirtus/eris && cd eris

# a town and its best stories
cargo run --release -p foreplay-eris --bin eris -- --days 90 --seed 2
# one person's life
cargo run --release -p foreplay-eris --bin eris -- --days 60 --who "Rosa"
# who found whom; owners, rents and shops; animals through the years
cargo run --release -p foreplay-eris --example love
cargo run --release -p foreplay-eris --example estate
cargo run --release -p foreplay-eris --example nature
# the live map at the top of this page, for a browser (the script says what it needs)
scripts/eris_page.sh
```

In your own project:

```toml
[dependencies]
foreplay-eris = { git = "https://github.com/xirtus/eris" }
bevy_math = "0.20"
```

Take one layer or all of them.

**A whole living world**

```rust
use foreplay_eris::living::World;

let mut world = World::small(7);             // a town and its country, from a seed
world.rules.pace = 24.0;                     // a day in the game takes one hour

// every frame:
world.watch(Some((player, 300.0)));          // cars near the player are really driven
world.frame(24.0 * dt);
for id in world.near(player, 300.0) {
    let at = world.position(id);             // put a body here
    let doing = world.beings[id as usize].act;
    let why = world.thinking(id);            // "tired: asleep at 71 Orchard Street"
    let close = world.closeness(id);         // holding hands, dancing, arguing, and with whom
}
```

**Just a few characters**

```rust
use foreplay_eris::cast::{Cast, Character, Life, Open, Role};
use foreplay_eris::toolkit::pulls::Thing;

const THIRST: u8 = 0;                        // your needs, in your order
let mut cast = Cast::new();
cast.enemies(1, 2);                          // side 1 fights side 2
let hero = cast.add(Character::new(Role::Player, 2, start));
let guard = cast.add(Character::new(Role::Fighter, 1, post).round(beat));
let life = Life::new(34.0, vec![0.9]);       // 34 years old, and thirsty
let passer_by = cast.add(Character::new(Role::Bystander, 0, start).living(life));
cast.things.add(Thing::new("drinking fountain", fountain).gives(THIRST, 0.8).seconds(9.0));

// every frame:
cast.get_mut(hero).at = player_position;
cast.step(dt, &Open);                        // or your own walls, cover and light
let order = cast.order(guard);               // where to go, what to face, what to do
let thought = cast.thought(guard);           // what they are doing, and why
```

**On a map of your own**, list your roads, buildings and wild places in a `living::plan::Plan`, and people move in. The [crate's guide](crates/foreplay-eris/README.md) covers every module.

## What works today

Eris is young and experimental. The simulation is far ahead of what you can see on screen.

| | State |
| --- | --- |
| Needs, jobs, homes, rents, mortgages, shops, food prices | ✅ Works in the simulation |
| Friends, love, family, trust, clubs, guilds, elections | ✅ Works in the simulation |
| Crime, police, gangs, rumors, fear of streets | ✅ Works in the simulation |
| Animals, food webs, seasons, fishing, hunting | ✅ Works in the simulation |
| The player as one more person | ✅ Works in the simulation, and on the live map |
| People who answer the player: say hello, get scared, hit back, or fetch the police | 🟡 In the same hill town |
| Forest animals with real bodies | ✅ In Rainline |
| Enemies, and passers-by who use the bar, the fountain and the basketball court | ✅ In Foreplay's sandbox game. The passers-by have a few needs each, not the whole economy yet |
| Townspeople and cars out on their real errands in 3D | 🟡 In the shared island's viewer, outdoors only |
| Hugging, kissing and other moves for two | 🟡 Eris knows who and when, and Instinct has moves for two. They are not joined up yet |
| A whole day in 3D: home, job, meals, sleep and friends | 🟡 Begun in the hill town of Fernbank Island. About 80 people live there, and eight of them have bodies: they leave by their own front door, walk to breakfast, stop to talk and go home. Nobody is drawn indoors yet |
| Fights, wounds, a hospital and healing in 3D | 🟡 In Fernbank Island's hill town. Two who come to blows fight on the plaza, then carry bruises, a limp or bandages, and the badly hurt lie in the hospital until they are well. Broken feet go on crutches and broken arms in slings. Open wounds show on hands and arms only, and no ambulance comes yet |
| Working or shopping in another neighborhood than your own | ⬜ Planned |
| Snow, floods, storms and fires that change lives | ⬜ Planned. Seasons already change growth, prices and animals |
| Towns that trade with each other | ⬜ Planned |
| This repository as a crate of its own | ✅ Copied from Foreplay every six hours, after its tests pass. The shared island stays in Foreplay |

Good to know:

- Only food has a store that fills and empties. Rents and wages move, but cars and drinks have fixed prices.
- Hunters keep the wrong hours at times: lions make 3 of 100 kills by day here, and 15 in the wild.
- Towns are tuned by hand. Some seeds do well and some have a hard year.
- Speed was measured without a graphics card. Showing a crowd costs far more than simulating one.

## The whole stack

Eris is the part that wants things. It gets much better with a body, a world and something to do, and that is what [**Foreplay**](https://github.com/xirtus/foreplay) is for. A new Foreplay game starts with most of these connected, and the rest are close at hand:

```sh
cargo run -p foreplay-kit --bin fpkit -- new "My Game"
```

Each of these does one thing well. They were made to work together, and they meet in Foreplay.

| | What it makes | |
| --- | --- | --- |
| **[Foreplay](https://github.com/xirtus/Foreplay)** | The game engine where all of these meet | **Start here** for a whole game |
| **[Genny](https://github.com/xirtus/genny)** | People, from bones to skin | The people who live here |
| **[Fauna](https://github.com/xirtus/fauna)** | Animals, from bones to fur and feathers | The animals who live here |
| **[Uvea](https://github.com/xirtus/uvea)** | Eyes for people and animals, grown and lit by real optics | Where fear and anger show first |
| **[Flora](https://github.com/xirtus/flora)** | Trees, plants and forests | Where the animals live |
| **[Instinct](https://github.com/xirtus/instinct)** | How bodies move: walking, swimming, flying, faces | Carries out what Eris decides |
| **[Eris](https://github.com/xirtus/eris)** | What people and animals want, and what they decide to do | You are here |
| **[MapSynth](https://github.com/xirtus/mapsynth)** | Materials grown from math, no photo textures | Bark, soil, rock |
| **[Tessera](https://github.com/xirtus/Tessera)** | A million small things, each at the detail you can see | Moss, leaves, stones |
| **[Iguazu](https://github.com/xirtus/iguazu)** | Particles that touch the world and stay where they land | Dust, spray, sparks |
| **[Neptune](https://github.com/xirtus/neptune)** | Water: oceans, rivers and waterfalls | Something to swim in |
| **[RockForge](https://github.com/xirtus/rockforge)** | Rocks that split, weather and crack | Something to stand on |
| **[Miss Daisy](https://github.com/xirtus/missdaisy)** | Cars, suspension and driving | What they drive |

## What was studied

Ideas only. None of their code or data is here. These are the main ones; the [crate's guide](crates/foreplay-eris/README.md#what-was-studied) has the full list.

- Psi theory (Dietrich Dörner): urges that grow with the gap between what is and what is needed.
- Keramati and Gutkin, *Homeostatic reinforcement learning*, eLife 2014: reward is the drop in need.
- The Intelligent Driver Model (Treiber, Hennecke and Helbing, 2000), for following another car.
- Field studies of animals at waterholes, of hunting cats, and of who eats whom. The sources stand beside the numbers.

## License

[MPL-2.0](LICENSE). You can use Eris in a closed, commercial game. If you change Eris's own files, share those changes.
