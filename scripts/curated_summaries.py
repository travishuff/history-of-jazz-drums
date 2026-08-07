"""Curated explanatory summaries for the archive transcripts.

The source transcripts are automated and sometimes fragmentary.  These profiles capture
the substance of the discussions in clear prose without reproducing transcript quotations.
"""

THEME_1 = "Theme 1: Instrumental Techniques & Equipment"
THEME_2 = "Theme 2: Musical Techniques, Accompaniment & Timekeeping"
THEME_3 = "Theme 3: Innovations, Tap Dance Connection & Stylistic Evolution"
THEME_4 = "Theme 4: Discography & Historical Recordings Discussed"


def profile(title, overview, themes, parts, additional=None):
    return {
        "title": title,
        "overview": overview,
        "themes": themes,
        "parts": parts,
        "additional": additional,
    }


PROFILES = {
    "baby_dodds_zutty": profile(
        'Warren "Baby" Dodds & Zutty Singleton',
        "The opening episode establishes the program's central argument: early jazz drumming "
        "was already technically sophisticated, rhythmically disciplined, and closely connected "
        "to dance. Mel Lewis treats Baby Dodds and Zutty Singleton as living sources of modern "
        "drum-set language rather than primitive figures whose work matters only historically.",
        {
            THEME_1: [
                "Baby Dodds's unaccompanied solos reveal a complete sound world built from a "
                "relatively simple kit. He uses wooden snare and bass-drum rims, woodblocks, tuned "
                "cowbells, calfskin heads, and an open, unmuffled bass drum. Lewis emphasizes that "
                "Dodds knew the pitch and response of every surface. The large bass drum is tuned "
                "high enough to produce a pure tone, while the cowbells and rims provide contrasting "
                "registers. Dodds relies less on cymbal color than later drummers and obtains variety "
                "through touch, orchestration, and changes of surface.",
                "The technical benchmark is control rather than speed. Dodds can maintain four even "
                "bass-drum beats at one volume while his hands change dynamics and timbres above it. "
                "Singleton is presented as a more flexible ensemble drummer whose tom-tom vocabulary "
                "and dramatic accents helped point toward Gene Krupa's later showmanship.",
            ],
            THEME_2: [
                "Lewis uses these performances to define accompaniment. The bass drum supplies an "
                "unwavering floor, but the drummer does not fill every opening. Dodds balances himself "
                "for one-microphone recording, supports the soloist, and saves elaborate material for "
                "an actual solo. Good time is therefore both physical and social: the drummer must "
                "listen, leave room, and add only comments that strengthen the phrase.",
                "This becomes a critique of technique without pulse. Lewis argues that playing four "
                "even beats for several minutes is harder and more valuable than inserting dense "
                "patterns that ignore the ensemble. A rhythm section that overplays is compared to "
                "several people talking simultaneously; swing depends on the players hearing and "
                "answering one another.",
            ],
            THEME_3: [
                "Dodds's rim-and-cowbell solos are interpreted as tap dances transferred to the drum "
                "set. The staggered accents, repeated steps, and clearly shaped choruses suggest a "
                "dancer moving in perfect time. This dance conception connects New Orleans drumming "
                "to later swing phrasing and explains why many ideas marketed as modern already exist "
                "in these early performances.",
                "The episode also traces the consolidation of separate bass- and snare-drum roles into "
                "one seated drum-set player. Dodds and Singleton show how coordination, ensemble "
                "balance, and theatrical percussion became a coherent instrumental language that "
                "later drummers expanded rather than replaced.",
            ],
            THEME_4: [
                "The principal Baby Dodds examples are his 1946 unaccompanied Drum Improvisations, "
                "originally associated with Circle Records, and the 1940 Sidney Bechet session on "
                "Duke Ellington's Stompy Jones with Rex Stewart, Earl Hines, and Johnny Lindsay. The "
                "solo sides isolate his touch and orchestration; Stompy Jones shows the same discipline "
                "inside a band and under early mono-recording conditions.",
                "The Zutty Singleton portion places him with Louis Armstrong in the late 1920s and "
                "1930s, including Savoyager's Stomp and small-group performances. These recordings "
                "demonstrate his ability to move between larger ensemble drive, four-beat swing, and "
                "more exposed trio or soloistic settings.",
            ],
        },
        {
            "A": {
                "overview": "Part A concentrates on Baby Dodds, using his solos and Stompy Jones to establish the series' standards for sound, balance, listening, and bass-drum control.",
                "themes": {
                    THEME_1: ["The detailed listening centers on the wooden hoops, tuned cowbells, calfskin heads, unmuted bass drum, and the tonal differences Dodds draws from the rims."],
                    THEME_2: ["Stompy Jones supplies the ensemble example: Dodds balances naturally for a single microphone and lets the horns tell the story before taking his own turn."],
                    THEME_3: ["The second drum improvisation reinforces the dance analogy by varying the rim patterns, press rolls, woodblock colors, and two-beat passages without losing the underlying step."],
                    THEME_4: ["The broadcast also opens with the Mel Lewis Jazz Orchestra's All of Me from 20 Years at the Village Vanguard, setting Lewis's own band sound beside the historical material."],
                },
            },
            "B": {
                "overview": "Part B turns toward Zutty Singleton and the continuity between New Orleans ensemble drumming, Armstrong's music, and the swing-era drum feature.",
                "themes": {
                    THEME_1: ["Singleton's tom-tom work and accented ensemble figures broaden the palette heard in Dodds and anticipate effects later associated with Gene Krupa."],
                    THEME_2: ["Lewis stresses Singleton's adaptable style: the same drummer can support Armstrong, play a clear four-beat pulse, and become more demonstrative when the arrangement calls for it."],
                    THEME_3: ["The transition toward Sing, Sing, Sing-style drum features is presented as an evolution from this earlier New Orleans vocabulary, not a sudden invention in the swing era."],
                    THEME_4: ["The examples include Armstrong-associated large- and small-group sides, particularly Savoyager's Stomp, chosen to contrast ensemble propulsion with more exposed drumming."],
                },
            },
        },
        additional=(
            "Additional Theme: Listening, Taste & Historical Perspective",
            [
                "Lewis repeatedly asks younger players to research the records rather than judge them "
                "by their fidelity. The musical information survives surface noise and limited "
                "recording technology: evenness, tonal imagination, restraint, and swing remain fully "
                "audible. Historical listening is presented as practical study, not nostalgia."
            ],
        ),
    ),
    "early_drummers": profile(
        "Ben Pollack, Kaiser Marshall, Paul Barbarin & Stan King",
        "This episode surveys drummers who helped turn the early collection of traps into a modern "
        "rhythm-section instrument. It follows the movement from New Orleans and show drumming into "
        "New York big bands, stressing that these musicians invented solutions before there was an "
        "established jazz-drumming method to imitate.",
        {
            THEME_1: [
                "The equipment discussion reconstructs an era when a player might have only a snare "
                "drum, bass drum, a few cymbals, and a trap table. Early bass-drum mechanisms could be "
                "pulled by a strap before the modern press-down pedal became standard. Some recording "
                "sessions captured only part of the kit, forcing drummers to create contrast through "
                "cymbal choice, rim sounds, and carefully placed accents.",
                "Ben Pollack's cymbal riding and Kaiser Marshall's selective use of limited equipment "
                "show that musical orchestration did not depend on a large setup. The tuba or banjo "
                "could carry part of the rhythmic weight when the bass drum was poorly recorded, and "
                "the drummer adjusted the balance to the acoustic and technological limits of the date.",
            ],
            THEME_2: [
                "Lewis explains swing as the relationship between the grounding force of one and three "
                "and the placement of two and four. The bass drum creates a forward-and-back pull, "
                "while rim shots or cymbal accents determine whether the band feels on top of, inside, "
                "or behind the beat. The point is not a rigid formula but the physical balance created "
                "by those layers.",
                "Paul Barbarin and the other early ensemble drummers are valued for making bands move "
                "without crowding the arrangement. Their time is clear enough for dancing, but their "
                "fills remain short and functional. The band, not an isolated drum part, is the unit "
                "that swings.",
            ],
            THEME_3: [
                "These players learned from military drummers, theater and show percussionists, and "
                "local dance bands because recorded jazz models barely existed during their formative "
                "years. Their importance lies in converting those sources into a new ensemble language: "
                "ride patterns, coordinated feet and hands, breaks, and timbral changes that later "
                "drummers could treat as a tradition.",
                "The program resists the idea that a single drummer invented each device. Bomb-like "
                "bass-drum accents, cymbal riding, and modern-sounding fills appear in several places "
                "before textbooks attach them to one famous name. Stylistic evolution is cumulative.",
            ],
            THEME_4: [
                "Key examples include Ben Pollack's Room 1411 from June 1928, featuring musicians such "
                "as Jimmy McPartland, Glenn Miller, Benny Goodman, and Fud Livingston; Kaiser Marshall "
                "on Knockin' a Jug and the Fletcher Henderson band's Blazin' from 1929; and Paul "
                "Barbarin with Luis Russell on Panama from September 1930.",
                "The records are chosen less as a hit parade than as contrasting documents: a studio "
                "all-star side, a working New York big band, and a New Orleans drummer helping a large "
                "ensemble achieve a deep dance pulse despite limited recording fidelity.",
            ],
        },
        {
            "A": {
                "overview": "Part A provides the main historical and technical survey, moving from Pollack and Marshall to Barbarin while explaining early pedals, trap tables, cymbal riding, and the architecture of swing.",
                "themes": {
                    THEME_1: ["Room 1411 supplies an unusually modern example of cymbal color and four-bar punctuation, while the Marshall sides demonstrate how taste can make a small collection of traps sound complete."],
                    THEME_2: ["The discussion of one-and-three against two-and-four gives the episode its central rhythmic lesson: swing comes from the relationship and placement of the layers, not from accenting one pair of beats in isolation."],
                    THEME_3: ["The musicians are described as creators who had few jazz records to copy; even the physical drum set and pedal were still being standardized around them."],
                    THEME_4: ["Room 1411, Knockin' a Jug, Blazin', and Panama form the principal historical sequence."],
                },
            },
            "B": {
                "include_common": False,
                "overview": "Part B is partly a transition: it closes the early-drummer survey and moves into Chick Webb, the Savoy Ballroom, drum features, and the competitive culture of swing bands.",
                "themes": {
                    THEME_1: ["The surviving discussion is less about hardware than about projection in a ballroom and the way a drummer's physical presence had to carry a band in competition with another orchestra."],
                    THEME_2: ["Webb's band is considered both a dance organization and a drummer-led ensemble. The strongest playing serves dancers and arrangements even when the drums are a major attraction."],
                    THEME_3: ["Webb is identified as an early drum soloist who made audiences watch the drummer; Krupa later expanded that model into national celebrity while giving other musicians more space in his own band."],
                    THEME_4: ["The segment includes Chick Webb's Go Harlem and a fast drum feature associated with Liza, then closes with the Mel Lewis Sextet from 1957 and material from 20 Years at the Village Vanguard."],
                },
            },
        },
        additional=(
            "Additional Theme: Technology, Venues & Ensemble Balance",
            ["Early recording limitations and ballroom acoustics shape what survives on record. Lewis distinguishes the drummer's actual balance from the engineer's capture of it, reminding the reader that missing bass drum or distant cymbals do not necessarily describe what the band heard in the room."],
        ),
    ),
    "webb_krupa": profile(
        "Chick Webb & Gene Krupa",
        "The episode follows the emergence of the drummer as a featured public figure. Chick Webb "
        "makes the drums a central voice in a major dance orchestra; Gene Krupa absorbs that model, "
        "benefits from improved recording and drum manufacturing, and becomes the first drummer whose "
        "fame rivals that of the bandleader.",
        {
            THEME_1: [
                "Webb's setup is discussed through sound: press rolls, rim figures, bass-drum support, "
                "and sharply projected ensemble punctuation. Krupa's equipment represents a later, "
                "more standardized drum set with tunable tom-toms, a low early hi-hat, a deeply tilted "
                "snare, and large resonant drums. His visual setup became part of the public image of "
                "the swing drummer.",
                "Lewis gives an extended lesson in acoustic bass-drum tuning. A bass drum should be "
                "open rather than stuffed with towels, preferably use calfskin for depth, and be struck "
                "with a substantial beater. Small external damping may control one overtone, but the "
                "shell and both heads must still resonate. Loose snare and tom tuning similarly gives "
                "the drums body rather than a thin, overly tight attack.",
            ],
            THEME_2: [
                "Webb and Krupa can play spectacular solos, yet Lewis values the way they support a "
                "band between features. The drummer keeps an even level, listens to the arrangement, "
                "and chooses moments rather than inserting a solo into every phrase. Krupa's four-beat "
                "bass drum and broad cymbal pulse help a big band breathe through long choruses.",
                "The episode repeatedly links volume to listening. A drummer who overwhelms the piano "
                "or horns cannot truly be reacting to them. Excitement comes from the placement and "
                "growth of the beat, not from continuous maximum force.",
            ],
            THEME_3: [
                "Webb's Savoy Ballroom battles made the drummer a visible competitive force. His book "
                "was built around drum features, and his fills and solos helped define the excitement "
                "of swing-era big bands. Krupa translated that excitement to radio, records, film, and "
                "the Benny Goodman orchestra, making the drummer a popular star.",
                "The tap-dance inheritance remains audible in rim patterns and choreographed breaks, "
                "but the style evolves toward ride-cymbal time, louder tom-tom orchestration, and long "
                "arranged features. Krupa's later bebop-oriented big band shows his willingness to keep "
                "modernizing rather than remain only a symbol of the 1930s.",
            ],
            THEME_4: [
                "The Webb selections include Clap Hands, Here Comes Charlie, Little Chicks, In a Little "
                "Spanish Town, and the Benny Carter arrangement of Liza, mostly from the late 1930s. "
                "They contrast small-group detail with the full Savoy-band impact.",
                "Krupa is heard from early Chicago recordings through the Benny Goodman years, live "
                "Caravan, Ball of Fire with Roy Eldridge, and the later big-band hit Disc Jockey Jump, "
                "associated with Gerry Mulligan's arranging. The sequence documents both celebrity and "
                "musical growth.",
            ],
        },
        {
            "A": {
                "overview": "Part A finishes the Chick Webb portrait and follows Krupa from the Chicago scene into the recording studio and the early Benny Goodman organization.",
                "themes": {
                    THEME_1: ["Because early engineers often pushed the drums away from the microphone, Lewis reconstructs Krupa's bass drum, press rolls, and full kit from partial evidence on the records."],
                    THEME_2: ["Webb's fills on Liza are used to show how a drummer can energize an arrangement without ceasing to hear the band."],
                    THEME_3: ["Krupa's 1927 Chicago session is treated as a turning point because the full drum set entered a recording environment that had often prohibited or minimized bass drum and tom-toms."],
                    THEME_4: ["The program moves from Webb's late-1930s sides to Krupa's early associations with Red Nichols and Benny Goodman."],
                },
            },
            "B": {
                "overview": "Part B concentrates on Krupa's mature sound, fame, tuning, showmanship, and later big bands, while separating the musical drummer from the simplified public legend.",
                "themes": {
                    THEME_1: ["Krupa's low hi-hat, sharply tilted snare, loose heads, and resonant bass drum lead into Lewis's most practical equipment lesson in the series."],
                    THEME_2: ["The records demonstrate that Krupa ordinarily plays for the ensemble and reserves his visual gestures and long solos for structurally prepared moments."],
                    THEME_3: ["His popularity in the Goodman band established a new career model for drummers, but Disc Jockey Jump also shows that he remained engaged with bebop-era writing."],
                    THEME_4: ["Live Caravan, Ball of Fire, and Disc Jockey Jump are the principal examples, with the last used to reassess Krupa as a modern big-band leader."],
                },
            },
        },
        additional=("Additional Theme: Fame, Showmanship & Musicianship", ["The discussion separates theatrical presentation from empty display. Webb and Krupa understood that audiences enjoyed seeing the physical act of drumming, but their authority came from making excellent bands swing. Showmanship works because it crowns the music rather than substituting for it."]),
    ),
    "greer_jones": profile(
        "Sonny Greer & Jo Jones",
        "This episode contrasts Sonny Greer's colorful orchestral drumming with Jo Jones's relaxed, "
        "integrated rhythm-section approach. Together they show two routes from early big-band "
        "percussion to modern jazz timekeeping: expanding the drum set as an orchestral palette and "
        "redistributing the pulse across hi-hat, cymbal, bass drum, and the whole Basie rhythm section.",
        {
            THEME_1: [
                "Greer's Ellington setup contains striking contrasts: a very small high tom, a large "
                "floor tom, additional toms, gongs, cymbals, and theatrical percussion. He often favors "
                "the highest and lowest drums rather than the middle voice, sometimes removes the snare "
                "wires for a deeper tone, and can use both hands independently across cymbals and drums. "
                "The large setup is functional orchestration, not mere decoration.",
                "Jo Jones obtains an equally distinctive sound with fewer obvious effects. His deep "
                "drum tuning, controllable timpani-style tension rods, hi-hat vocabulary, brushes, and "
                "carefully weighted bass drum allow him to alter the feel without changing tempo. "
                "He can make one and three present but understated while two and four float above it.",
            ],
            THEME_2: [
                "Greer shapes Ellington arrangements with color and well-placed ensemble figures. Jones "
                "works as part of the Basie rhythm section with Walter Page, Freddie Green, and Basie, "
                "producing an intense but relaxed four-beat flow. The softness is not passivity: every "
                "component reinforces the same forward motion.",
                "Jones's beat reconciles the one-and-three weight associated with the Benny Moten band "
                "and the two-and-four lift of Walter Page's Blue Devils. His fills are integrated into "
                "phrases instead of pasted onto them, and he can suggest three against four on the "
                "hi-hat without disturbing the dancers' basic pulse.",
            ],
            THEME_3: [
                "Greer demonstrates that big-band drumming can be compositionally colorful and modern "
                "without relying on constant fills. Jones makes a more fundamental change by creating "
                "space, lightness, and a continuous cymbal-and-hi-hat flow that later bebop drummers "
                "could build upon.",
                "Lewis calls Jones a father of modern drumming because his ideas became so common that "
                "listeners may no longer hear them as inventions. Max Roach's observation that much of "
                "a modern drummer's vocabulary belongs to Jones captures the breadth of that influence.",
            ],
            THEME_4: [
                "Greer is heard with Duke Ellington from the late 1920s through wartime broadcasts, "
                "including Caravan, Jumpin' Punkins, and the 1946 Metronome All Out session. The latter "
                "places his strong, modern-sounding drumming in an all-star setting.",
                "Jones is represented by Basie performances and small-group classics such as Sent for "
                "You Yesterday and Royal Garden Blues. The selections let the listener compare his "
                "fills, hi-hat phrasing, brushwork, and interaction with Freddie Green and Walter Page.",
            ],
        },
        {
            "A": {
                "overview": "Part A completes the Greer discussion and introduces Jones as a new kind of drummer whose softness and relaxation increase rather than reduce intensity.",
                "themes": {
                    THEME_1: ["Greer's high-low tom-tom layout, snare-off sound, cymbal work, and large array of effects are analyzed as an extension of Ellington's orchestral color."],
                    THEME_2: ["The first Jones examples establish the Basie rhythm section as a collective instrument unlike other excellent swing rhythm sections."],
                    THEME_3: ["Sent for You Yesterday is used to show fills that are structurally integrated and a three-against-four implication that anticipates later jazz phrasing."],
                    THEME_4: ["The sequence moves from Greer's 1928 and 1941 Ellington sides and the 1946 Metronome session to early Jones/Basie recordings and Royal Garden Blues."],
                },
            },
            "B": {
                "overview": "Part B deepens the Jo Jones portrait through bass-drum balance, tuning, brushwork, personal recollections, and his long influence on modern drummers.",
                "themes": {
                    THEME_1: ["Jones's uneven emphasis within four bass-drum beats and his fast-adjusting tension hardware explain how a deep drum sound can remain responsive and flexible."],
                    THEME_2: ["The discussion shows the Moten one-and-three and Blue Devils two-and-four traditions meeting inside the Basie band to create an unusually even, buoyant spread."],
                    THEME_3: ["Jones's brush and hi-hat language is described as fully contemporary decades later; his innovations became the bridge from swing to modern jazz drumming."],
                    THEME_4: ["Later live appearances and recollections supplement the Basie records, showing that Jones's personality and musical authority remained powerful even when age limited him physically."],
                },
            },
        },
        additional=("Additional Theme: Oral History & Mentorship", ["Lewis's stories of pursuing Jones backstage as a child turn the episode into an account of informal jazz education. Technical knowledge passed through records, live encounters, persistent questions, and older musicians' willingness to explain what could not be learned from notation alone."]),
    ),
    "tough_catlett": profile(
        "Dave Tough & Sid Catlett",
        "Dave Tough and Sid Catlett are presented as master accompanists whose authority comes from "
        "sound, time, and judgment rather than sheer speed. Tough embodies the perfectly placed big-band "
        "pulse; Catlett combines enormous swing-era weight with the flexibility to support early bebop.",
        {
            THEME_1: [
                "Tough's identifiable sound includes crisp brushes, a four-beat bass drum, deep cymbal "
                "color, and a snare sound that remains clear inside a large ensemble. At fast tempos he "
                "can build the groove from the swish of the left brush, right-hand accents, bass drum, "
                "and hi-hat without making any single layer heavy.",
                "Catlett uses a light but decisive bass drum, brushes specified by arrangements, deep "
                "tom-tom and rim accents, and a powerful foot-driven crescendo. His setup supports both "
                "small-group subtlety and big-band climaxes; the equipment is always subordinated to "
                "tone and dramatic shape.",
            ],
            THEME_2: [
                "Tough sits inside or slightly behind the beat while continuing to push the band. He "
                "listens to the lead trumpet and arrangement, increases intensity through the foot, and "
                "never confuses propulsion with rushing. Lewis contrasts this with drummers who push "
                "ahead of a band instead of making it swing from within.",
                "Catlett's great strength is adaptability. With swing musicians he can be broad and "
                "dramatic; with Charlie Parker and Dizzy Gillespie he keeps clear time, uses an open "
                "hi-hat, and avoids imitating bebop figures that are not part of his language. Taste "
                "means serving unfamiliar music honestly rather than displaying borrowed gestures.",
            ],
            THEME_3: [
                "Tough shows that an individual style can remain recognizable while changing to fit "
                "Benny Goodman, Tommy Dorsey, Woody Herman, or a small group. Catlett spans ragtime, "
                "traditional jazz, swing, and the beginning of bebop, making him a bridge between "
                "generations even though he never becomes a bebop drummer in the Max Roach sense.",
                "Both drummers influenced later players through feel more than easily copied licks. "
                "Their placement, dynamic build, and restraint are difficult to imitate precisely "
                "because those qualities depend on listening to the whole ensemble.",
            ],
            THEME_4: [
                "Tough is heard with the Benny Goodman Quartet on Dizzy Spells, on a 1940 Bud Freeman "
                "session, and in well-recorded 1944 rehearsals and broadcasts by Woody Herman's First "
                "Herd. These examples move from brushes and small-group clarity to big-band power.",
                "Catlett examples include Shake It and Break It and Old Man Blues with Sidney de Paris "
                "and other swing veterans; Benny Goodman performances of Ida and One O'Clock Jump; and "
                "an extended big-band feature used to demonstrate his foot-driven build and dramatic "
                "control.",
            ],
        },
        {
            "A": {
                "overview": "Part A concentrates on Dave Tough: his brush sound, four-beat bass drum, placement behind the beat, and decisive contribution to the Woody Herman First Herd.",
                "themes": {
                    THEME_1: ["The Benny Goodman Quartet and Bud Freeman examples isolate Tough's crisp brush articulation and the blend of bass drum, bass, and left-hand swish."],
                    THEME_2: ["His time remains relaxed at fast tempos because he places accents around a stable four-beat foundation instead of pushing every beat forward."],
                    THEME_3: ["Tough modernizes his sound to fit each band while remaining immediately identifiable, a model of stylistic flexibility without loss of personality."],
                    THEME_4: ["Dizzy Spells, the 1940 Bud Freeman date, and 1944 First Herd radio rehearsals provide the main evidence."],
                },
            },
            "B": {
                "overview": "Part B finishes Tough and turns to Big Sid Catlett, emphasizing musical humor, loose power, stylistic breadth, and live performance as the best evidence of a drummer's character.",
                "themes": {
                    THEME_1: ["Catlett's deep tom accents, brush parts, and light-to-powerful bass-drum range show a kit organized for expressive contrast rather than continuous density."],
                    THEME_2: ["A good drummer must keep time and add color; Catlett demonstrates how those duties reinforce each other in both trios and large bands."],
                    THEME_3: ["His career reaches from early jazz into bebop, but his innovation is the ability to make each setting move without pretending to speak a style he has not internalized."],
                    THEME_4: ["The segment identifies Shake It and Break It, Old Man Blues, Ida, One O'Clock Jump, and a live extended big-band performance, while explaining why imperfect airchecks may reveal more feeling than controlled studio dates."],
                },
            },
        },
        additional=("Additional Theme: Taste, Identity & Musical Humor", ["Lewis values both men as complete musicians. Tough's restraint and Catlett's witty, unexpected accents prove that personality does not require overplaying. Their sounds are distinctive because every choice arises from the music and from a secure personal identity."]),
    ),
    "catlett_shadow": profile(
        "Sid Catlett & Shadow Wilson",
        "This continuation uses Sid Catlett's encounters with bebop and Shadow Wilson's compact modern "
        "style to examine how a drummer adapts to new music. The governing principle is that dependable "
        "time, a personal sound, and alert accompaniment matter more than reproducing fashionable figures.",
        {
            THEME_1: [
                "Catlett can simplify his physical vocabulary for bebop: open hi-hat, direct time, and "
                "carefully placed comping rather than a stream of offbeat bass-drum bombs. Shadow Wilson "
                "creates movement through interlocking right- and left-hand figures, bass-drum accents, "
                "and a ride-cymbal line that sounds continuous even when the hands are trading parts of it.",
                "Wilson's compact orchestration makes the complete kit feel active without sounding "
                "busy. The listener hears a unified current rather than separate snare, cymbal, and "
                "bass-drum events.",
            ],
            THEME_2: [
                "On Salt Peanuts and Shaw 'Nuff, Catlett does not try to duplicate Max Roach. He keeps "
                "the music buoyant, avoids getting in Parker and Gillespie's way, and chooses occasional "
                "comments that fit his own swing vocabulary. The result moves because the time is "
                "confident and the drummer listens.",
                "The discussion rejects the category of separate big-band and small-group drummers. A "
                "musician who can truly swing and read an ensemble should scale the same listening skills "
                "to three players or seventeen. Wilson's economy is especially effective in small groups, "
                "but its principles apply to any instrumentation.",
            ],
            THEME_3: [
                "Catlett's value in early bebop lies in continuity: he proves that a swing drummer can "
                "support the new language through taste rather than mimicry. Wilson belongs more directly "
                "to the emerging modern New York school, distilling the movement of the full kit into a "
                "clean, personal flow.",
                "Together they show evolution as overlapping generations. Bebop does not erase swing; "
                "it reorganizes its pulse, accents, and interaction while still depending on the older "
                "virtues of time and sound.",
            ],
            THEME_4: [
                "Catlett's historic 1945 Parker-Gillespie recordings Salt Peanuts and Shaw 'Nuff are "
                "central, followed by Steak Face, where his comping and extended solo can be heard in a "
                "setting closer to his natural language.",
                "Wilson is placed with Thelonious Monk and the Illinois Jacquet little big band of the "
                "late 1940s, alongside musicians such as John Lewis, Joe Newman, J. J. Johnson, and Leo "
                "Parker. These records locate him in the working New York scene that joined swing craft "
                "to modern small-group ideas.",
            ],
        },
        {
            "A": {"overview": "Part A closes the Catlett portrait with his Parker-Gillespie dates and Steak Face, using them to define stylistic honesty and useful accompaniment.", "themes": {THEME_1: ["Catlett pares the kit down to direct hi-hat time and selective comping when the bebop context requires clarity."], THEME_2: ["He supports Parker and Gillespie without forcing swing-era showmanship or borrowed bebop mannerisms into the performance."], THEME_3: ["The records make Catlett a bridge figure: not a bebop specialist, but a master drummer whose time lets the new music function."], THEME_4: ["Salt Peanuts, Shaw 'Nuff, and Steak Face provide a progression from historically important bebop sessions to a fuller display of Catlett's own voice."]}},
            "B": {"overview": "Part B shifts to Shadow Wilson and to the broader question of whether musical time and ensemble awareness transfer between small groups and big bands.", "themes": {THEME_1: ["Wilson's interlocking limbs create a ride flow richer than a repeated cymbal pattern; snare and bass drum participate in the continuity."], THEME_2: ["Lewis argues that a drummer who can swing a trio should understand the same musical responsibilities in a large band, provided the player can read and hear the ensemble."], THEME_3: ["Wilson's concise modern style belongs to the late-1940s New York scene and avoids the obvious signatures of more frequently imitated drummers."], THEME_4: ["The discussion points to Wilson's work around Monk and Illinois Jacquet and situates him among the under-recorded drummers whose live reputations exceeded their surviving discographies."]}},
        },
        additional=("Additional Theme: Big-Band and Small-Group Versatility", ["The episode dismantles a misleading professional label. Scale changes the required volume, reading, and orchestration, but it does not change the drummer's basic responsibility to hear the form, support the soloist, and make the ensemble feel coherent."]),
    ),
    "buddy_rich": profile(
        "Buddy Rich",
        "Buddy Rich is examined beyond the familiar image of speed and spectacle. Lewis acknowledges "
        "the unmatched hands, stamina, and showmanship while also drawing attention to Rich's brushwork, "
        "small-group sensitivity, memory for arrangements, and ability to make a big band sound brilliant.",
        {
            THEME_1: [
                "Rich retained a remarkably stable setup derived partly from Gene Krupa: low drums, a "
                "small splash, ride and crash cymbals, cowbell, hi-hat, and a familiar arrangement of "
                "snare and toms. He sat high on a custom throne, which affected snare and pedal height, "
                "and relied on high rebound and extraordinary hand control for his rapid single strokes "
                "and extended snare-drum accelerations.",
                "The quieter records show a reduced palette of brushes, hi-hat, snare, and bass drum. "
                "This equipment simplicity exposes touch and balance: behind Nat King Cole and Lester "
                "Young, Rich supports the texture rather than turning every selection into a display.",
            ],
            THEME_2: [
                "Rich could memorize an arrangement and reinforce the horn melody almost literally, "
                "making attacks and ensemble passages exceptionally tight. Lewis contrasts that method "
                "with his own tendency to fill the spaces between written figures. Rich's approach can "
                "force the band toward his conception, but it also produces tremendous clarity and shine.",
                "His time at extreme tempos remains controlled, and his famous slowing-and-accelerating "
                "snare solo demonstrates command of tempo rather than speed alone. Small-group sides "
                "reveal that he could blend, use brushes, and interact when the musical setting demanded it.",
            ],
            THEME_3: [
                "Rich raised the physical standard for drum technique and made virtuosity a central part "
                "of big-band presentation. His child-prodigy background, Tommy Dorsey years, own bands, "
                "and later West Side Story feature created an enduring public model of the star drummer.",
                "Lewis warns against copying the surface of that model. Rich's vocabulary worked because "
                "it belonged to him; spending hours duplicating a famous lick or even his appearance "
                "cannot create an individual voice. Influence should expand a player's possibilities, "
                "not erase identity.",
            ],
            THEME_4: [
                "The episode includes Tommy Dorsey broadcasts such as Quiet Please, Nat King Cole and "
                "Lester Young small-group material, Rich's mid-1940s big band, drum battles with Gene "
                "Krupa, the extended West Side Story feature, and a late 1985 recording. This range is "
                "designed to counter a one-dimensional portrait.",
                "The chronology also leads directly into Kenny Clarke at Minton's Playhouse in 1941, "
                "marking the transition from swing virtuosity to the reorganization of the drum set in bebop.",
            ],
        },
        {
            "A": {"overview": "Part A builds the full portrait from Rich's fixed setup, early virtuosity, Tommy Dorsey work, and surprisingly restrained small-group brush playing.", "themes": {THEME_1: ["The discussion reconstructs the Krupa-influenced kit, high seating position, and practical relationship between throne, snare, and early nonadjustable hi-hat hardware."], THEME_2: ["Nat King Cole and Lester Young examples shift attention from solos to Rich's ability to blend and create beneath other musicians."], THEME_3: ["The child prodigy becomes a big-band star, but the episode argues that speed is only one aspect of a broader musicianship."], THEME_4: ["Quiet Please, small-group sides with Cole and Young, and early Rich big-band material trace his development."]}},
            "B": {"overview": "Part B focuses on the mature showpiece, Rich's method of driving arrangements, his complicated relationship to imitation and criticism, and the transition to Kenny Clarke.", "themes": {THEME_1: ["The celebrated decelerating and accelerating snare passage in West Side Story is treated as a feat of control, pacing, and rebound."], THEME_2: ["Rich makes a band shine by playing closely with its written figures and melody; Lewis admires the result while explaining how it differs from his own more conversational placement."], THEME_3: ["Drum battles with Krupa are understood as theater between two great performers, while the larger lesson is that no student should mistake copying Rich for developing a voice."], THEME_4: ["A late 1985 performance, West Side Story, Jazz at the Philharmonic-style battles, and the opening Minton's Kenny Clarke recording frame the end of the Rich discussion."]}},
        },
        additional=("Additional Theme: Virtuosity, Leadership & Personal Identity", ["Rich's gifts created both musical possibilities and leadership tensions. The episode does not excuse every choice, but it explains why a drummer with such complete command might insist that an ensemble follow his conception. The durable lesson is to combine ambition with self-knowledge rather than imitate the result."]),
    ),
    "clarke_roach": profile(
        "Kenny Clarke & Early Max Roach",
        "The episode documents the formation of bebop drumming. Kenny Clarke reorganizes the swing "
        "vocabulary around ride-cymbal flow, lighter continuous bass drum, and independent accents; "
        "Max Roach turns those resources into an increasingly melodic, linear, and compositionally "
        "responsive language captured in the studios while he was still developing.",
        {
            THEME_1: [
                "Clarke's kit is used as a coordinated field rather than a set of isolated effects. The "
                "ride or top cymbal carries the primary flow; snare and bass drum place offbeat comments; "
                "open and closed hi-hat colors alter the phrase. His bass-drum bombs often fall on one "
                "or four, but Lewis notes that earlier drummers had used similar accents—the innovation "
                "is Clarke's emphasis and systematic integration of them.",
                "Early Roach combines open hi-hat, ride cymbal, economical snare lines, and precisely "
                "placed bass-drum accents. His touch is smooth and the kit remains transparent under "
                "Parker and Gillespie. The absence of excessive tom-tom activity makes each shift of "
                "surface structurally meaningful.",
            ],
            THEME_2: [
                "Clarke can imply four beats without pounding four identical bass-drum notes. The inner "
                "beats remain present at low emphasis while hi-hat and accents make the bar lean forward. "
                "This creates the sensation of rushing without any actual tempo instability—a hard swing "
                "produced by placement and balance.",
                "Roach's accompaniment on the 1945 Parker-Gillespie sides is notable for service. He "
                "plays for the horn lines, lets the cymbal carry continuity, and uses short figures that "
                "cross the bar line while his internal sense of one remains secure.",
            ],
            THEME_3: [
                "The broadcast treats bebop drumming as an evolution from Jo Jones and Sid Catlett, not "
                "a complete break. Clarke concentrates existing devices into a new hierarchy, and Roach "
                "quickly expands the language as Parker's music demands greater rhythmic precision and "
                "freedom.",
                "Roach's surviving early recordings are especially valuable because they reveal change "
                "in real time: an all-star swing-rooted session, the first Parker-Gillespie dates, Koko, "
                "and later Dial sides each show a more individual and fluid drummer.",
            ],
            THEME_4: [
                "Clarke examples include the 1941 Minton's Playhouse recordings, Dizzy Gillespie big-band "
                "performances such as Things to Come, Modern Jazz Quartet material, and the Clarke-Boland "
                "Big Band's Sonor around 1961. They demonstrate the same feel in jam-session, small-group, "
                "and large-ensemble settings.",
                "Roach is introduced through an early Benny Carter/Capitol all-star session, the 1945 "
                "Parker-Gillespie recordings, Koko from November 1945, and subsequent Savoy and Dial "
                "masters where the drums are recorded clearly enough to chart his development.",
            ],
        },
        {
            "A": {"overview": "Part A centers on Kenny Clarke's feel, bass-drum accents, ride-cymbal hierarchy, and ability to transfer the same swing into the MJQ and Clarke-Boland big band.", "themes": {THEME_1: ["Clarke's snare comments and bass-drum bombs are analyzed as elements within a continuous four-beat conception rather than isolated bebop tricks."], THEME_2: ["His low-emphasis inner beats make the time feel urgent without rushing, a quality musicians sometimes initially mishear because the pulse leans so strongly forward."], THEME_3: ["The episode corrects single-inventor mythology: Clarke makes earlier devices central to a coherent bebop style and thereby changes their function."], THEME_4: ["Minton's, Things to Come, MJQ material, and Sonor with Clarke-Boland display the breadth of his mature conception."]}},
            "B": {"overview": "Part B moves from Clarke to the earliest Max Roach recordings and uses the unusually complete discography to hear a young drummer discover a new language.", "themes": {THEME_1: ["Roach's open hi-hat, ride transition, sparse snare lines, and carefully located bass drum make the new drumming sound smooth rather than cluttered."], THEME_2: ["He supports Parker and Gillespie first, allowing the horns' phrasing to determine when he comments and when he simply carries time."], THEME_3: ["Between early 1945 and Koko later that year, Roach becomes more linear and willing to phrase over bar lines while preserving form."], THEME_4: ["The all-star Capitol date, early Parker-Gillespie sides, Koko, and later Dial recordings provide a rare audible chronology of innovation."]}},
        },
        additional=("Additional Theme: Correcting Bebop Origin Myths", ["Lewis challenges simplified textbook claims without diminishing Clarke. Earlier drummers dropped bass-drum bombs and moved around the kit; Clarke's achievement was to make those resources part of a new, repeatable conception that younger musicians could recognize and develop."]),
    ),
    "max_roach": profile(
        "Max Roach",
        "The dedicated Max Roach episode presents him as the drummer who made bebop technique fully "
        "compositional. His parts do more than keep up with fast music: they mirror form, develop motives, "
        "cross bar lines, and turn the drum set into an independent voice without abandoning time.",
        {
            THEME_1: [
                "Roach distributes patterns between the hands while the bass drum preserves a physical "
                "reference to the pulse. That independence lets a phrase widen until it can sound like "
                "two drummers are playing, yet the parts reunite exactly at the structural point. The "
                "difficulty lies in maintaining form while the surface rhythm moves away from obvious beats.",
                "His Mr. Hi-Hat feature reduces the kit to two hi-hat cymbals and demonstrates how much "
                "pitch, articulation, opening, closing, and dynamic shape one component can supply. It "
                "also restores the hi-hat's role as a creative instrument rather than merely an automatic "
                "accent on two and four.",
            ],
            THEME_2: [
                "At extreme tempos, Roach stays relaxed enough to preserve the ride flow and the form. "
                "Lewis explains that players can feel two and four flip into one and three when a tempo "
                "becomes extraordinarily fast; the drummer must keep an internal larger pulse rather "
                "than panic and chase every subdivision.",
                "Roach's solos are composed from the tune. On blues and jazz-waltz material, the phrasing "
                "reflects chorus length, melody, and harmonic rhythm. Even when the listener cannot hear "
                "a conventional ride pattern, the underlying time continues through his body and returns "
                "at the correct point.",
            ],
            THEME_3: [
                "Lewis regards Roach as the first fully realized bebop drummer because he converts the "
                "new music's speed and asymmetrical phrasing into a stable instrumental method. He draws "
                "on Jo Jones, Kenny Clarke, and Sid Catlett, but takes greater chances and creates motifs "
                "that other drummers can hear as compositions.",
                "The jazz-waltz discussion is another major innovation. Roach treats three-quarter time "
                "as swinging triplet motion rather than a novelty dance meter, helping make it a normal "
                "vehicle for modern improvisation.",
            ],
            THEME_4: [
                "Central recordings include Bud Powell's Un Poco Loco on Blue Note, Cherokee and other "
                "Clifford Brown-Max Roach Quintet performances, and Mr. Hi-Hat, Roach's tribute to Jo "
                "Jones. The sequence moves from an ingenious repeated pattern to high-speed quintet time, "
                "formal solo construction, and a concentrated hi-hat feature.",
                "The episode then opens the Shelly Manne discussion with 1943 Coleman Hawkins sessions and "
                "Artistry in Percussion, using the shared Hawkins connection to compare two modern drummers "
                "who entered the recording studio at nearly the same moment.",
            ],
        },
        {
            "A": {"overview": "Part A concentrates on Un Poco Loco, the Clifford Brown-Max Roach Quintet, extreme-tempo control, and Roach's status as a decisive bebop innovator.", "themes": {THEME_1: ["Hand-to-hand construction and a steady bass-drum reference allow Roach's phrases to stretch across the bar while remaining exact."], THEME_2: ["Cherokee demonstrates endurance and relaxation at a tempo where ordinary beat counting can become disorienting."], THEME_3: ["The repeated pattern on Un Poco Loco is treated as a composed solution—memorable, musical, and inseparable from that performance."], THEME_4: ["Un Poco Loco, Koko as historical context, and Clifford Brown-Max Roach recordings such as Cherokee chart his mature language."]}},
            "B": {"overview": "Part B explores odd and triple meters, formally constructed solos, the Jo Jones tribute Mr. Hi-Hat, and the chronological handoff to Shelly Manne.", "themes": {THEME_1: ["Mr. Hi-Hat makes the opening and closing of one pair of cymbals sufficient for a complete, dramatically shaped drum feature."], THEME_2: ["The explanation of 12/8 and jazz waltz shows how Roach hears meter as grouped motion while continuing to swing each quarter-note pulse."], THEME_3: ["By making three-quarter time and hi-hat soloing serious modern vehicles, Roach broadens both the meter and the orchestration available to jazz drummers."], THEME_4: ["The Roach sequence ends with Mr. Hi-Hat before the broadcast introduces Manne through 1943 Coleman Hawkins sessions and Artistry in Percussion."]}},
        },
        additional=("Additional Theme: Form, Composition & Drum Solo Design", ["Roach's solos are meaningful because they have subjects, development, and returns. Lewis encourages listeners to follow the tune beneath the drums: when the player knows the form deeply, independence does not mean detachment from the composition."]),
    ),
    "shelly_manne": profile(
        "Shelly Manne",
        "Shelly Manne is portrayed as an inventive, deeply musical drummer whose career connects New "
        "York swing and bebop, Stan Kenton's progressive big bands, West Coast small groups, film and "
        "studio work, and his own club. His curiosity about sound is balanced by a strong commitment to swing.",
        {
            THEME_1: [
                "Manne's equipment reflects both tradition and experiment. He used Gretsch and Billy "
                "Gladstone drums, including sensitive strainers and one-side tuning systems, and valued "
                "deep bass-drum tone. Lewis recalls calfskin on the bass drum alongside plastic heads on "
                "other drums, showing that Manne selected materials for sound rather than ideology.",
                "On Un Poco Loco he places a tambourine head-up on the floor tom, strikes it with one brush, "
                "answers on muffled snare and small tom, then changes to sticks. The arrangement recreates "
                "Max Roach's structural idea with a completely different orchestration. His large-cup "
                "20-inch cymbal and carefully chosen drum pitches give the part a distinct identity.",
            ],
            THEME_2: [
                "Manne is a strong soloist who can play rhythmic figures with humor and clarity, but Lewis "
                "ultimately prefers his small-group work, where touch and interaction are more exposed. "
                "His advice to Lewis about giving the cymbal beat more one-and-three weight helped Lewis "
                "develop the broad, even spread that became central to his own sound.",
                "The episode contrasts swing with the straight-eighth conception favored by parts of the "
                "Kenton book. Manne could execute demanding progressive arrangements, yet the most lasting "
                "performances are those in which complexity still produces a relaxed rhythmic conversation.",
            ],
            THEME_3: [
                "Manne consistently sought new music and new sounds. His use of found or added percussion, "
                "careful cymbal selection, and interest in progressive composition make experimentation "
                "an extension of musicianship rather than an effect. He could adopt another drummer's "
                "concept while transforming its color and touch.",
                "His career also helped make Los Angeles a serious modern-jazz center. Shelly's Manne-Hole "
                "provided a venue where touring players and his own groups could be heard under good "
                "conditions, joining performance, community, and artistic leadership.",
            ],
            THEME_4: [
                "The historical sequence begins with 1943 Coleman Hawkins sessions and Stan Kenton material, "
                "then includes Artistry in Percussion, a Bud Powell composition such as Un Poco Loco in a "
                "Manne arrangement, and A Gem from Tiffany from an October 1959 performance. These choices "
                "show early modernism, big-band power, and small-group invention.",
                "The surviving closing transcript fragment is unusually sparse but includes Empathy by Bill Evans, "
                "Monty Budwig, and Manne—the first Evans record after Scott LaFaro's death. Its beauty and "
                "restraint provide an apt final example of Manne as an accompanist.",
            ],
        },
        {
            "A": {"overview": "Part A contains the substantial Manne analysis: Gladstone hardware, cymbal and head choices, progressive Kenton work, the reorchestration of Un Poco Loco, and his direct influence on Lewis's cymbal beat.", "themes": {THEME_1: ["The tambourine-on-floor-tom setup turns familiar brushes into a layered percussion texture before the arrangement opens into sticks."], THEME_2: ["Manne's suggestion to emphasize one and three as well as hi-hat two and four gives Lewis a more even four-beat cymbal spread."], THEME_3: ["His experiments remain tied to form and swing, distinguishing musical innovation from novelty."], THEME_4: ["The episode ranges from 1943 Hawkins dates and Kenton to Artistry in Percussion, Un Poco Loco, and the 1959 A Gem from Tiffany."]}},
            "B": {
                "include_common": False,
                "overview": "The available Part B transcript contains only the closing portion of the broadcast, so the summary is necessarily narrower and centers on Manne's later small-group artistry and the program's educational perspective.",
                "themes": {
                    THEME_1: ["The closing transcript fragment adds no reliable equipment discussion; most of it is music that the automated transcript did not capture as speech."],
                    THEME_2: ["The closing choice places Manne in a trio with Bill Evans and bassist Monty Budwig. The setting calls for close dynamic listening and unobtrusive support, offering a quiet counterpart to the episode's progressive big-band and percussion features."],
                    THEME_3: ["The broadcast's closing remarks define artistic growth as continued curiosity. Lewis values hearing unfamiliar or long-unheard tracks and reconsidering them aloud, while younger musicians are encouraged to seek out experienced players and ask questions rather than assume they already understand the tradition."],
                    THEME_4: ["The clearly identified closing selection is With a Song in My Heart from the album Empathy, featuring Bill Evans, Monty Budwig, and Shelly Manne. The hosts emphasize that it was Evans's first record after bassist Scott LaFaro's death and describe the performance as especially beautiful work."],
                },
                "additional": (
                    "Additional Theme: Mentorship & Continuing Education",
                    ["Kenny Washington is identified as one of Lewis's disciples and as his substitute with the Mel Lewis Jazz Orchestra at the Village Vanguard. The announcement reinforces the episode's closing message that jazz knowledge passes between generations through direct contact, questions, listening, and opportunities to perform."],
                ),
            },
        },
        additional=("Additional Theme: Community, Mentorship & the Manne-Hole", ["Manne's importance extends beyond recordings. His club gave musicians a dependable Los Angeles home, and his practical advice to younger peers demonstrates how the drumming tradition develops through friendship, attentive listening, and specific suggestions shared off the bandstand."]),
    ),
    "art_blakey": profile(
        "Art Blakey",
        "Art Blakey is presented as the definitive hard-bop band drummer: instantly identifiable, "
        "economical in accompaniment, explosive at structural peaks, and uniquely gifted at developing "
        "young musicians through the Jazz Messengers.",
        {
            THEME_1: [
                "Blakey's sound comes from a low-pitched large ride cymbal, strong hi-hat on two and four, "
                "press rolls, rim-and-stick triplet figures, and dramatic bass-drum call-and-response. "
                "Each component has a recognizable function, so even a short excerpt identifies him.",
                "During solos he may keep time with the right hand while the left hand straddles or answers "
                "the beat. The famous press roll creates a wave of sound rather than a metronomic accent, "
                "and the bass drum can answer the hands like another voice.",
            ],
            THEME_2: [
                "Lewis praises the elegance and economy of Blakey's accompaniment. He places a figure at "
                "the end of a horn phrase, leaves the next idea open, and preserves the right-hand time "
                "beneath his own solo. Accompanying himself is a logical extension of supporting everyone else.",
                "His power does not mean constant loudness. The drama comes from contrast: steady ride and "
                "hi-hat, a compact answer, then a press roll or bass-drum statement at the point where the "
                "ensemble can use it.",
            ],
            THEME_3: [
                "Blakey brings to modern small-group drumming the commanding presence that Buddy Rich brought "
                "to big bands, but his identity is inseparable from collective improvisation. Many players "
                "copied his press roll and triplet figures, yet the complete style is difficult to copy because "
                "it depends on dramatic instinct and the band's phrasing.",
                "The Jazz Messengers become an institution for identifying and developing young composers and "
                "soloists. Blakey's innovation is therefore also organizational: a recurring working band that "
                "renews hard bop by giving emerging players responsibility.",
            ],
            THEME_4: [
                "The episode includes an early Thelonious Monk trio performance with Oscar Pettiford, the 1957 "
                "all-star big-band recording The Outer World by Al Cohn with John Coltrane and Idrees Sulieman, "
                "and Jazz Messengers material culminating in Mosaic from March 1962.",
                "Mosaic features Freddie Hubbard, Wayne Shorter, Curtis Fuller, Cedar Walton, Jymie Merritt, and "
                "Blakey. Lewis considers this one of the hottest and most popular Messenger editions, making it "
                "an ideal document of Blakey's mature ensemble concept.",
            ],
        },
        {
            "A": {"include_common": False, "overview": "The opening transcript fragment is very short and primarily introduces the planned Blakey, Tiny Kahn, and Roy Haynes survey; the detailed Blakey analysis survives in the continuation.", "themes": {THEME_1: ["The brief opening transcript fragment contains no reliable equipment analysis."], THEME_2: ["The introduction frames Blakey's contribution as one of the central subjects of the sixth program."], THEME_3: ["The broader episode places Blakey between bebop pioneers and the next generation of hard-bop leaders."], THEME_4: ["Only the opening of the Blakey sequence is recoverable from the first transcript fragment; the identifiable recordings and detailed analysis survive in the continuation."]}},
            "B": {"overview": "Part B contains the substantive portrait: the signature press roll, ride and hi-hat sound, economical comping, big-band adaptability, and the Jazz Messengers at their peak.", "themes": {THEME_1: ["The left-hand rim triplet, low ride cymbal, strong hi-hat, press roll, and bass-drum answers form a compact inventory of Blakey signatures."], THEME_2: ["His soloing remains accompanied from within because the right hand continues to state time while the other limbs develop the phrase."], THEME_3: ["Blakey's personal vocabulary was widely imitated, while the Messengers institutionalized his larger contribution as a mentor and band builder."], THEME_4: ["The Monk trio, The Outer World, and Mosaic show him in trio, all-star big band, and the classic Messenger setting."]}},
        },
        additional=("Additional Theme: Leadership & Talent Development", ["Blakey's ear for young musicians is treated as part of his artistry. The Messengers do not merely feature his drums; they create an environment in which new writers and soloists learn how to project, swing, and assume leadership themselves."]),
    ),
    "tiny_kahn": profile(
        "Tiny Kahn",
        "Tiny Kahn is recovered as a major musician whose reputation among players exceeded his public "
        "fame. His relaxed, deep sound and small-group phrasing worked equally well in bebop combos and "
        "large bands, and his parallel gifts as arranger and composer sharpened his sense of ensemble form.",
        {
            THEME_1: [
                "Kahn used roughly 15-inch hi-hats, a 20-inch bass drum that was small for the period, deep "
                "tuning, calfskin heads, and an open drum with a firm impact pad and likely cork beater. "
                "Striking near the center produced the compact, leathery thud Lewis admired; the smaller "
                "diameter made that center easier to reach consistently.",
                "His big cymbal and bass drum could catch ensemble figures with authority, but the kit never "
                "lost its relaxed quality. The deeper tuning helped small-group fills blend into a big band "
                "instead of sounding like thin surface noise.",
            ],
            THEME_2: [
                "Kahn brings small-group conversation into a large ensemble. He plays fills that respond to "
                "soloists and internal figures, then strengthens their attack and tuning enough to project "
                "through the horns. The result is neither conventional big-band pounding nor underpowered "
                "combo playing.",
                "Feel and bass-drum sound are treated as more important than visible complexity. Storyville "
                "performances with Stan Getz reveal a rhythm section whose time is loose, clean, and responsive, "
                "including exchanges of fours without any loss of the underlying groove.",
            ],
            THEME_3: [
                "Kahn belongs to the generation that brought bebop ideas from New York jam sessions into road "
                "bands. His style combines the ensemble awareness of an arranger with the flexible accents of "
                "a modern small-group drummer, making him an important alternative to more easily imitated stars.",
                "The discussion of road musicians searching for after-hours sessions shows how stylistic change "
                "spread before formal jazz education. Players learned the new language by finding, or creating, "
                "places to play it after their regular dance-band jobs.",
            ],
            THEME_4: [
                "Examples include a 1947 Red Rodney and Allen Eager small-group session; The Sheik of Araby with "
                "Lester Young from December 1948; a July 1949 Charlie Barnet battle-of-the-bands broadcast; and "
                "Chubby Jackson airchecks from the Royal Roost including Tiny's Blues and Lemon Drop-era material.",
                "The later sequence emphasizes the Stan Getz Quintet at Storyville—Parker 51, Rubberneck, and discussion of "
                "Mosquito Knees—plus a rare George Auld performance. These records preserve Kahn's exceptional "
                "rhythm-section feel in live clubs.",
            ],
        },
        {
            "A": {"overview": "Part A introduces Kahn through early small groups, Lester Young, Charlie Barnet, and Chubby Jackson while reconstructing his compact, deep-tuned setup.", "themes": {THEME_1: ["The 20-inch open bass drum, cork-like beater, 15-inch hi-hats, calfskin, and big cymbal explain the focused yet deep attack."], THEME_2: ["His large-band playing retains the phrasing and flexibility of a combo drummer but adds the projection and lower tuning required by the horns."], THEME_3: ["Kahn's hybrid approach links New York bebop sessions to road-band arranging and ensemble craft."], THEME_4: ["The Red Rodney/Allen Eager date, Lester Young's Sheik of Araby, Charlie Barnet broadcast, and Chubby Jackson Royal Roost airchecks form the main chronology."]}},
            "B": {"overview": "Part B concentrates on live Storyville performances, the physical source of Kahn's bass-drum sound, the New York jam-session network, and Lewis's memories of Kahn's early death.", "themes": {THEME_1: ["Centering the beater on the smaller bass drum produces the hard, compact thud heard in the club recordings."], THEME_2: ["The Stan Getz rhythm section demonstrates how Kahn could trade fours and remain relaxed inside a fast, interactive small group."], THEME_3: ["Jam sessions connected road musicians to the emerging language; Kahn absorbed that language without discarding big-band discipline."], THEME_4: ["Parker 51, Rubberneck, Mosquito Knees, and the rare George Auld item extend the portrait beyond the better-known airchecks."]}},
        },
        additional=("Additional Theme: Arranging, Community & an Under-Documented Career", ["Kahn's writing and drumming are two expressions of the same ability to hear an ensemble. Lewis's personal recollections also underline how much jazz history lives in musicians' memories when a short life and scattered discography leave an incomplete public record."]),
    ),
    "roy_haynes": profile(
        "Roy Haynes",
        "Roy Haynes emerges as one of the most adaptable drummers in jazz history: a musician whose crisp, "
        "personal sound works with Lester Young, Charlie Parker, Thelonious Monk, Sarah Vaughan, John Coltrane, "
        "and his own forward-looking groups without becoming anonymous in any of them.",
        {
            THEME_1: [
                "Haynes is praised as an expert tuner. His bass drum has a dry, leathery, calfskin-like tone "
                "reminiscent of Tiny Kahn, while the rest of the kit is articulate enough for sharply separated "
                "accents. The bass drum is increasingly independent, but that freedom rests on the ability to "
                "play an even four beats first.",
                "Lewis explains limb function through Haynes: the feet establish the physical location of time, "
                "while the hands add color, motion, backbeat, and melodic response. Independent accents are useful "
                "only when the underlying foot pulse remains dependable.",
            ],
            THEME_2: [
                "Haynes listens far enough ahead to make each fill different and place it where it leads into the "
                "next horn phrase. With Monk and Rahsaan Roland Kirk, his drumming is conversational rather than "
                "decorative. He also knows the tune and its form, allowing him to breathe with the soloists instead "
                "of merely counting 32 bars.",
                "The episode makes a forceful distinction between time and accents. A drummer cannot repair uneven "
                "spacing by adding more figures. Four-beat control creates the emotional groove from which tasteful "
                "accents can depart and to which they can return.",
            ],
            THEME_3: [
                "Lewis calls Haynes an original avant-garde drummer because his anticipatory interaction was already "
                "present in the 1940s. He could understand Coltrane's open forms while also playing straight-ahead "
                "with Lester Young, Parker, Monk, or a singer. His innovation is flexibility with identity.",
                "A period with Sarah Vaughan demonstrates that stepping into a more settled accompaniment role did "
                "not stop his development. When musical fashion caught up, the same personal language sounded newly "
                "contemporary.",
            ],
            THEME_4: [
                "The chronology begins with late-1948 Royal Roost broadcasts by Lester Young's group, including Lester Leaps "
                "In and Sweet Georgia Brown, while noting earlier Aladdin studio sides from 1947. The live material "
                "is preferred because an audience and full performance length reveal the drummer's natural flow.",
                "The later sequence includes a Clifford Brown setting, Monk's Evidence from 1958 with Johnny Griffin and Ahmed "
                "Abdul-Malik, the 1962 Impulse album Out of the Afternoon with Roland Kirk, Henry Grimes, and Tommy "
                "Flanagan, and My Favorite Things with Coltrane. The sequence documents extraordinary stylistic range.",
            ],
        },
        {
            "A": {"include_common": False, "overview": "The episode introduces Haynes through his breakthrough with Lester Young and explains why live Royal Roost broadcasts reveal more rhythmic life than tightly timed studio records.", "themes": {THEME_1: ["The Royal Roost material begins the sound analysis, which develops into a fuller account of Haynes's tuning and bass-drum independence."], THEME_2: ["Haynes's relaxed live time with Lester Young shows a young drummer fitting a spacious older soloist without suppressing his own attack."], THEME_3: ["The early broadcasts establish that Haynes's modernity was present before the styles normally associated with it became widespread."], THEME_4: ["Late-1948 Royal Roost performances, contrasted with 1947 Aladdin sides, anchor the early chronology."]}},
            "B": {"overview": "Part B provides the detailed analysis of tuning, four-beat foundations, independence, form, taste, and Haynes's work with Monk, his own quartet, and Coltrane.", "themes": {THEME_1: ["The leathery bass drum and independent accents are valuable because they sit on a secure four-beat foot foundation."], THEME_2: ["Evidence and Out of the Afternoon demonstrate constantly varied fills, strong ears, and knowledge of the tune as a living form."], THEME_3: ["Haynes's ability to anticipate Coltrane while remaining convincing with Parker, Lester Young, Monk, and Vaughan defines his forward-looking versatility."], THEME_4: ["Clifford Brown, Evidence, If I Should Lose You from Out of the Afternoon, and My Favorite Things provide the principal examples."]}},
        },
        additional=("Additional Theme: The Emotional Meaning of Swing", ["Lewis describes genuine swing as a physical and emotional event that can bring tears of happiness. Haynes illustrates why: accurate time alone is not enough; placement, tone, interaction, and shared confidence create a groove felt simultaneously by musicians and audience."]),
    ),
    "philly_joe": profile(
        "Philly Joe Jones",
        "Philly Joe Jones is described as a traditional drummer who modernized the tradition through a "
        "singular backbeat, cymbal beat, bass-drum placement, and choppy conversational phrasing. His work "
        "with Miles Davis made that personal mixture one of the defining sounds of hard bop.",
        {
            THEME_1: [
                "Jones orchestrates phrases across bass drum and tom-toms, sometimes using patterns familiar "
                "from Buddy Rich but changing their spacing and attack. His backbeat accent on beat four, broad "
                "cymbal beat, and sudden low-drum punctuation create a bouncy signature that can be recognized "
                "even when the specific rudiments are conventional.",
                "The lesson is that equipment and patterns do not define style by themselves. Jones's sound comes "
                "from how he voices the kit—where the bass drum lands, how the cymbal sits against it, and how the "
                "toms interrupt or complete a horn phrase.",
            ],
            THEME_2: [
                "Jones does not merely double ensemble figures. He phrases beside them in short, angular answers, "
                "giving quintets and quartets a charged conversation. The slight choppiness is intentional and "
                "works especially well with Miles Davis's space, Paul Chambers's bass line, and the compact forms "
                "of hard-bop tunes.",
                "His solos retain the same speech-like construction. A tour de force still relates to the band, "
                "using recognizable phrases, dynamic shocks, and returns rather than a continuous stream of technique.",
            ],
            THEME_3: [
                "Lewis places Jones in a line from Jo Jones, Sid Catlett, Kenny Clarke, Max Roach, and Art Blakey. "
                "He is traditional in his grounding and borrowed vocabulary, but he modernizes it through feel. "
                "The backbeat on four and the uniquely bouncing cymbal-bass-drum relationship become his contribution.",
                "This makes him a strong example of style as transformation. Familiar materials become innovative "
                "when a musician reorganizes their timing, sound, and relationship to the soloist.",
            ],
            THEME_4: [
                "A central Miles Davis example is Blues No. 2, recorded in March 1961 during the Someday My Prince "
                "Will Come sessions when Jones sat in for a blues with Hank Mobley, Wynton Kelly, and Paul Chambers. "
                "It remained unissued until Circle in the Round in 1979.",
                "Other material includes Look, Stop and Listen, a small-band feature with Clark Terry, Jimmy Cleveland, "
                "Jerry Dodgion, Johnny Griffin, Jerome Richardson, and others; a trio track with Jones at the piano; "
                "and records under his own name such as the Showcase period.",
            ],
        },
        {
            "A": {"overview": "The episode places Jones historically, explains the beat-four backbeat and bouncy feel, and uses late Miles Davis and small-band features to show his soloistic identity.", "themes": {THEME_1: ["The crucial sound is the relationship between cymbal, bass drum, and the trademark accent on four rather than a novel piece of equipment."], THEME_2: ["Jones's placement creates a resilient bounce that supports Miles Davis while keeping the rhythm section conversational."], THEME_3: ["He modernizes older drumming through feeling and phrasing instead of discarding its vocabulary."], THEME_4: ["Blues No. 2 and Look, Stop and Listen are the clearest identified examples from the early sequence."]}},
            "B": {"overview": "Part B analyzes Jones's choppy phrasing, tom-and-bass-drum orchestration, piano playing, and Lewis's personal experience substituting when Jones arrived late to a record date.", "themes": {THEME_1: ["Around-the-kit figures may recall Buddy Rich, but Jones's low-drum accents and attack turn them into unmistakable Philly Joe statements."], THEME_2: ["He phrases near rather than exactly with the horns, an approach that gives small groups lift and leaves every answer in his own voice."], THEME_3: ["The style proves that originality can reside in timing and inflection even when the physical sticking has precedents."], THEME_4: ["The Showcase-era material, trio piano feature, and Lewis's record-date recollection expand the portrait beyond the Miles Davis quintet."]}},
        },
        additional=("Additional Theme: Personality, Professional Life & Influence", ["Lewis remembers Jones as articulate, knowledgeable, and one of the giants, while also acknowledging the practical difficulties surrounding some sessions. The anecdote matters because jazz history includes working relationships and reliability as well as celebrated performances."]),
    ),
    "louie_bellson": profile(
        "Louie Bellson",
        "Louie Bellson is treated as both a major big-band drummer and a versatile accompanist. Although "
        "his public image is linked to two bass drums and spectacular features, the records reveal a musician "
        "who can play four-beat swing, support brushes, and fit naturally into compact all-star groups.",
        {
            THEME_1: [
                "Bellson's famous double-bass-drum setup expands the low register and visual scale of the kit, "
                "but Lewis returns to the foundation beneath it: an audible four-beat bass drum and clear one-and-three "
                "weight. Large drums with calfskin produce the depth heard in his solos and big-band accompaniment.",
                "The program also questions simplified invention stories. Ray McKinley had discussed or sketched a "
                "two-bass-drum idea, but Bellson became the player publicly associated with developing and using it. "
                "An invention matters musically only when a drummer can integrate it into time and orchestration.",
            ],
            THEME_2: [
                "Bellson's foot remains the source of swing even during elaborate solos. Lewis listens for one and "
                "three beneath the display and insists that four-beat grounding explains why the features do not float "
                "away from the band.",
                "In small groups with Art Tatum, Benny Carter, Bob Dorough, and horn soloists, Bellson becomes a "
                "supportive brush player. The contrast demonstrates that big-band power and sensitive accompaniment "
                "are not opposing skills when the drummer listens and adjusts sound to the ensemble.",
            ],
            THEME_3: [
                "The two-bass-drum setup is Bellson's most visible innovation, but his broader contribution is making "
                "technical expansion coexist with traditional swing. He can move from swing-Dixieland language to "
                "modern arrangements and retain a clear rhythmic identity.",
                "His career as a composer, arranger, bandleader, and featured soloist helped normalize the drummer as "
                "a complete large-ensemble musician rather than a specialist waiting for a solo feature.",
            ],
            THEME_4: [
                "The chronology begins with Benny Goodman recordings from Hollywood in 1946, moves to Duke Ellington's "
                "Skin Deep from December 1952, and includes 1953-54 small-group performances such as There Will Never Be "
                "Another You with Percy Heath, Bob Dorough, Urbie Green, and Sam Most.",
                "The program also references Bellson with Art Tatum and Benny Carter, using those trio settings to hear "
                "brushes and support rather than the double-bass-drum spectacle. The surrounding broadcast includes "
                "Thad Jones-Mel Lewis Orchestra selections from the 1974 album Potpourri.",
            ],
        },
        {
            "A": {"overview": "The episode opens with the Thad Jones-Mel Lewis Orchestra, then begins Bellson's career through 1946 Benny Goodman sides and the major Ellington feature Skin Deep.", "themes": {THEME_1: ["The early Goodman and Ellington selections establish Bellson's large-ensemble sound before the explicit discussion of two bass drums."], THEME_2: ["The surrounding Potpourri discussion reinforces a central standard for judging big-band drumming: know the arrangement and make the complete band swing."], THEME_3: ["Bellson enters as a contemporary of later innovators but follows a distinct path through swing bands, leadership, and drum features."], THEME_4: ["Blues in a Minute, All My Yesterdays, Quiet Lady, 1946 Goodman sides, and Skin Deep establish the early chronology."]}},
            "B": {"overview": "Part B contrasts Skin Deep and the double-bass-drum image with Bellson's four-beat foot, brush accompaniment, small-group versatility, and the history of the two-bass idea.", "themes": {THEME_1: ["Two bass drums expand the setup, but the audible one-and-three weight and calfskin depth remain the real source of swing."], THEME_2: ["The 1953-54 small-group sides show Bellson reducing his sound and supporting soloists rather than forcing big-band gestures into a combo."], THEME_3: ["Bellson receives practical credit for the double-bass innovation while the episode acknowledges Ray McKinley's earlier idea."], THEME_4: ["There Will Never Be Another You, Bob Dorough-associated material, and Tatum/Carter trio work demonstrate the less-publicized accompanist."]}},
        },
        additional=("Additional Theme: Invention, Credit & Practical Musicianship", ["The double-bass discussion distinguishes conceiving an idea from making it workable in public performance. Bellson's historical credit rests not only on being associated with the setup but on turning it into a musical, repeatable part of a long professional career."]),
    ),
    "elvin_jones": profile(
        "Elvin Jones",
        "Elvin Jones is presented as a revolutionary drummer whose rolling triplet feel, wide beat, and "
        "multi-directional intensity transformed the rhythm section. The episode also corrects the notion "
        "that he simply played loudly: his power comes from layered motion, dynamic control, and complete trust "
        "with the soloist, especially John Coltrane.",
        {
            THEME_1: [
                "Jones uses the full kit as a resonant field. Cymbal, snare, toms, and bass drum overlap in a wide "
                "triplet texture rather than occupying narrowly separated jobs. Brushes and reading skills remain "
                "available when required, which is important evidence that the famous rolling sound is a choice, not "
                "a limitation.",
                "The discussion distinguishes hard playing from loud playing. Jones strikes with commitment and looks "
                "physically intense, but he balances himself with acoustic groups and can produce enormous energy below "
                "maximum volume. Imitators who substitute loudness miss the tuning, touch, and layered dynamics.",
            ],
            THEME_2: [
                "The wide beat allows several subdivisions to coexist around the quarter-note pulse. Instead of a narrow "
                "ding-ding-da-ding line, Jones creates waves that can imply three against four and blur the bar line while "
                "the ensemble still feels a secure destination.",
                "With Coltrane, accompaniment becomes continuous dialogue. Jones can intensify a long modal solo, answer "
                "phrases across the kit, and sustain momentum without dictating every bar. Earlier Sonny Rollins recordings "
                "already reveal this ability to stretch inside a highly interactive rhythm section.",
            ],
            THEME_3: [
                "Jones developed a unique voice from several influences rather than appearing fully formed. He told Lewis "
                "that Lewis's broad triplet feel with Stan Kenton influenced him; Lewis in turn learned from Jones's openness. "
                "That mutual exchange shows innovation as a conversation among working musicians.",
                "His mature contribution is the liberation of jazz time from a narrow, repetitive ride pattern into a "
                "polyrhythmic field. The change affected small groups, big-band writers, and later avant-garde drummers while "
                "remaining grounded in swing.",
            ],
            THEME_4: [
                "The early chronology includes Sonny Rollins at the Village Vanguard in November 1957, Three in One with "
                "brothers Thad and Hank Jones and bassist Eddie Jones in 1958, and Village Blues from an early John Coltrane "
                "setting. These records let the listener hear the wide beat taking shape before the classic quartet peak.",
                "Later examples include the Pursuance drum solo from A Love Supreme and discussion of Impressions and the "
                "Coltrane group's long live performances. Personal memories of the 1961 European tour illuminate the commitment "
                "and shared study behind the recorded intensity.",
            ],
        },
        {
            "A": {"overview": "Part A provides the main musical portrait: early Rollins and Jones-family recordings, the wide beat, controlled intensity, mutual influence with Lewis, and the move into Coltrane's music.", "themes": {THEME_1: ["Brushes, reading, and acoustic balance demonstrate versatility beneath the familiar resonant, all-limbs sound."], THEME_2: ["The wide triplet beat creates intensity through layered motion rather than raw volume, giving Rollins and Coltrane space inside a powerful current."], THEME_3: ["Jones and Lewis acknowledge influencing each other, connecting big-band triplet breadth to the freer small-group language that followed."], THEME_4: ["The 1957 Village Vanguard Rollins date, Three in One, Village Blues, and the planned A Love Supreme excerpt anchor the chronology."]}},
            "B": {
                "include_common": False,
                "overview": "The available Part B transcript preserves mainly the closing oral-history discussion rather than the musical examples; it emphasizes Jones's professional versatility, a damaging mistaken-identity story, and an early opportunity connected with Hank Jones.",
                "themes": {
                    THEME_1: ["No dependable additional equipment description survives in the closing transcript fragment because most of it contains music represented only by blank transcription segments. The detailed analysis of Jones's sound and setup comes from the earlier surviving discussion."],
                    THEME_2: ["The surviving conversation argues that Jones could have handled an ordinary, disciplined studio assignment as readily as an expansive Coltrane performance. Lewis uses the story to challenge the assumption that a drummer with an unmistakably open style lacks the control required for commercial work."],
                    THEME_3: ["Jones's versatility complicates the stereotype that he belonged only in modal or avant-garde settings. His broader professional foundation included reading, brushes, conventional timekeeping, and the ability to adapt his intensity to the job rather than impose one famous sound everywhere."],
                    THEME_4: ["The fragment mentions that Hank Jones helped secure an audition for Elvin with Benny Goodman around 1956. It closes with an announcement for an Ed Blackwell radio profile but does not preserve enough of the preceding record introductions to reconstruct the musical sequence accurately."],
                },
                "additional": (
                    "Additional Theme: Mistaken Identity, Reputation & Family",
                    ["A setup worker apparently confused another Black drummer with Elvin and reported that Elvin had abandoned a job after seeing the size of the band. Hank Jones believed the report and remained angry with his brother. Lewis later heard Elvin's account, explained the misunderstanding to Hank during a record date, and encouraged the brothers to reconcile. The story shows how quickly a musician's professional reputation could be damaged by casual identification and incomplete communication."],
                ),
            },
        },
        additional=("Additional Theme: Mutual Influence, Commitment & Life on the Road", ["Lewis's memories of the 1961 Coltrane tour show musicians listening from the side of the stage, discussing ideas after concerts, and traveling for artistic rather than financial reasons. The revolutionary sound grew from sustained attention and shared experience, not isolated technical practice."]),
    ),
}


STEM_TO_PROFILE = {
    "01_Baby_Dodds_Zutty_1A": ("baby_dodds_zutty", "A"),
    "01_Warren_Baby_Dodds_Zutty_Singleton_1A": ("baby_dodds_zutty", "A"),
    "02_Baby_Dodds_Zutty_1B": ("baby_dodds_zutty", "B"),
    "03_Pollack_Marshall_Barbarin_King_2A": ("early_drummers", "A"),
    "04_Pollack_Marshall_Barbarin_King_2B": ("early_drummers", "B"),
    "05_Webb_Krupa_3A": ("webb_krupa", "A"),
    "06_Webb_Krupa_3B": ("webb_krupa", "B"),
    "07_Greer_Jo_Jones_4A": ("greer_jones", "A"),
    "08_Greer_Jo_Jones_4B": ("greer_jones", "B"),
    "09_Tough_Catlett_5A": ("tough_catlett", "A"),
    "10_Tough_Catlett_5B": ("tough_catlett", "B"),
    "11_Catlett_Shadow_Wilson_6A": ("catlett_shadow", "A"),
    "12_Catlett_Shadow_Wilson_6B": ("catlett_shadow", "B"),
    "13_Buddy_Rich_7A": ("buddy_rich", "A"),
    "14_Buddy_Rich_7B": ("buddy_rich", "B"),
    "15_Clark_Roach_8A": ("clarke_roach", "A"),
    "16_Clark_Roach_8B": ("clarke_roach", "B"),
    "17_Roach_9A": ("max_roach", "A"),
    "18_Roach_9B": ("max_roach", "B"),
    "19A_Manne_10A": ("shelly_manne", "A"),
    "19B_Manne_10B": ("shelly_manne", "B"),
    "20_Blakey_11A": ("art_blakey", "A"),
    "21_Blakey_11B": ("art_blakey", "B"),
    "23_Tiny_Kahn_12A": ("tiny_kahn", "A"),
    "24_Tiny_Kahn_12B": ("tiny_kahn", "B"),
    "25_Haynes_13A": ("roy_haynes", "A"),
    "26_Haynes_13B": ("roy_haynes", "B"),
    "27_Philly_14A": ("philly_joe", "A"),
    "28_Philly_14B": ("philly_joe", "B"),
    "29_Bellson_15a": ("louie_bellson", "A"),
    "30_Bellson_15B": ("louie_bellson", "B"),
    "31_Elvin_16A": ("elvin_jones", "A"),
    "32_Elvin_16B": ("elvin_jones", "B"),
}


EPISODES = {
    "baby_dodds_zutty": {
        "output_stem": "01_Baby_Dodds_Zutty_Singleton_AB",
        "sources": {"A": "01_Baby_Dodds_Zutty_1A", "B": "02_Baby_Dodds_Zutty_1B"},
    },
    "early_drummers": {
        "output_stem": "02_Pollack_Marshall_Barbarin_King_AB",
        "sources": {"A": "03_Pollack_Marshall_Barbarin_King_2A", "B": "04_Pollack_Marshall_Barbarin_King_2B"},
    },
    "webb_krupa": {
        "output_stem": "03_Webb_Krupa_AB",
        "sources": {"A": "05_Webb_Krupa_3A", "B": "06_Webb_Krupa_3B"},
    },
    "greer_jones": {
        "output_stem": "04_Greer_Jo_Jones_AB",
        "sources": {"A": "07_Greer_Jo_Jones_4A", "B": "08_Greer_Jo_Jones_4B"},
    },
    "tough_catlett": {
        "output_stem": "05_Tough_Catlett_AB",
        "sources": {"A": "09_Tough_Catlett_5A", "B": "10_Tough_Catlett_5B"},
    },
    "catlett_shadow": {
        "output_stem": "06_Catlett_Shadow_Wilson_AB",
        "sources": {"A": "11_Catlett_Shadow_Wilson_6A", "B": "12_Catlett_Shadow_Wilson_6B"},
    },
    "buddy_rich": {
        "output_stem": "07_Buddy_Rich_AB",
        "sources": {"A": "13_Buddy_Rich_7A", "B": "14_Buddy_Rich_7B"},
    },
    "clarke_roach": {
        "output_stem": "08_Kenny_Clarke_Max_Roach_AB",
        "sources": {"A": "15_Clark_Roach_8A", "B": "16_Clark_Roach_8B"},
    },
    "max_roach": {
        "output_stem": "09_Max_Roach_AB",
        "sources": {"A": "17_Roach_9A", "B": "18_Roach_9B"},
    },
    "shelly_manne": {
        "output_stem": "10_Shelly_Manne_AB",
        "sources": {"A": "19A_Manne_10A", "B": "19B_Manne_10B"},
    },
    "art_blakey": {
        "output_stem": "11_Art_Blakey_AB",
        "sources": {"A": "20_Blakey_11A", "B": "21_Blakey_11B"},
    },
    "tiny_kahn": {
        "output_stem": "12_Tiny_Kahn_AB",
        "sources": {"A": "23_Tiny_Kahn_12A", "B": "24_Tiny_Kahn_12B"},
    },
    "roy_haynes": {
        "output_stem": "13_Roy_Haynes_AB",
        "sources": {"A": "25_Haynes_13A", "B": "26_Haynes_13B"},
    },
    "philly_joe": {
        "output_stem": "14_Philly_Joe_Jones_AB",
        "sources": {"A": "27_Philly_14A", "B": "28_Philly_14B"},
    },
    "louie_bellson": {
        "output_stem": "15_Louie_Bellson_AB",
        "sources": {"A": "29_Bellson_15a", "B": "30_Bellson_15B"},
    },
    "elvin_jones": {
        "output_stem": "16_Elvin_Jones_AB",
        "sources": {"A": "31_Elvin_16A", "B": "32_Elvin_16B"},
    },
}
