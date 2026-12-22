---
icon: sliders-horizontal
---

# Controls on the Pacifica 012 Guitar and GA15II Amplifier

This note explains every control on a Yamaha Pacifica 012 electric guitar and a Yamaha GA15II practice amplifier: what each one does, why it changes the sound the way it does, and how to set them together. The last sections give starting settings and a routine for plugging in safely.

## How the Sound Gets from String to Speaker

An electric guitar makes almost no sound on its own. The sound is produced in a chain, and every control acts on one link of it:

<flowchart direction="horizontal" title="Signal chain from string to speaker">
<node-guitar title="Guitar" icon="guitar" color="blue">
1. String vibrates
2. Pickup
3. Guitar volume and tone
</node-guitar>
<node-amp title="Amplifier" icon="sliders-horizontal" color="purple">
1. Input
2. Preamp (gain, channel)
3. EQ (bass, middle, treble)
4. Power amp
</node-amp>
<node-speaker title="Speaker" icon="volume-2" color="green">
Turns the signal back into sound.
</node-speaker>
<arrows>
guitar -> amp : cable
amp -> speaker
</arrows>
</flowchart>

Each link is explained below, starting with the guitar's.

- A **pickup** is a magnet wrapped in thousands of turns of thin wire. A vibrating steel string disturbs the magnetic field, and this induces a small electrical voltage in the wire that follows the string's motion. This voltage is the **signal**: the electrical copy of the sound that travels through the rest of the chain.
- The guitar's knobs are **passive**: they have no power source, so they can only reduce or filter the signal, never boost it.
- The **preamp** is the first stage of the amp. It raises the weak guitar signal to a working level and is where **distortion** is created. Distortion is the gritty, fuzzy sound produced when a signal is pushed beyond what the amp can handle.
- The **power amp** raises that signal again, strongly enough to move the speaker cone.

When a sound is wrong, it helps to ask which link is responsible. **Muddiness** is a blurred, boomy sound in which individual notes are hard to pick out. It can come from the guitar's tone knob or from the amp's bass. Too much distortion can come from the amp's gain or from the guitar's volume being high.

## The Guitar: Yamaha Pacifica 012

### Pickups

The Pacifica 012 has an **HSS** layout. Reading from the **bridge** (the metal assembly on the body that anchors the strings) toward the **neck** (the long wooden part the strings run along), that is one **H**umbucker and two **S**ingle-coil pickups:

| Position on body | Pickup type | Character |
|---|---|---|
| Bridge (nearest the bridge) | Humbucker | Loudest, thickest, most midrange. The usual choice for distortion. |
| Middle | Single-coil | Thin and percussive. |
| Neck (nearest the fretboard) | Single-coil | Warm and round. Suits clean chords and solos. |

Some of the terms in this table:

- **Fretboard:** the front face of the neck, where you press the strings.
- **Midrange:** the middle band of frequencies, between bass and treble.
- **Percussive:** a sound with a sharp, clicky attack at the start of each note.
- **Clean:** amplified without deliberate distortion.

Two physical facts explain these differences.

**Location along the string.** A string vibrates most widely in the middle of its length and barely moves near the bridge. A pickup near the neck sits where the string swings widely, so it picks up strong low **frequencies** and sounds warm. Frequency is how fast a sound wave vibrates, measured in hertz (Hz): low frequencies are heard as bass and high frequencies as treble. A pickup near the bridge sits where only the faster, higher-frequency parts of the motion are strong, so it sounds brighter and tighter.

**Single-coil versus humbucker.** A **single-coil** pickup has one coil of wire. It also picks up electrical interference and turns it into **hum**, a low, steady buzz such as the 50 Hz mains hum from household wiring and lights. A **humbucker** ("hum-bucker") is two coils wired so that the interference is cancelled while the string's signal adds up. It is quieter and has more output, but loses some high-frequency sparkle. Distortion amplifies noise along with the signal, which is why the humbucker is the usual pickup for distorted playing.

### Pickup Selector Switch (5 positions)

The lever between the knobs chooses which pickups are active. Position 1 is the lever pushed toward the bridge, and position 5 is the lever pushed toward the neck. For a standard HSS five-way layout:

| Position | Pickups active | Typical use |
|---|---|---|
| 1 (toward bridge) | Bridge humbucker | Distorted rhythm, riffs, power chords |
| 2 | Bridge humbucker + middle | Brighter, slightly hollow variation of position 1 |
| 3 (centre) | Middle | Thin, funky clean rhythm |
| 4 | Middle + neck | "Glassy", scooped clean sound used for clean chords and arpeggios |
| 5 (toward neck) | Neck | Warm clean chords, smooth solos |

The playing terms in this table:

- **Rhythm:** playing chords and patterns that support a song.
- **Riff:** a short, repeated musical phrase, often the main hook of a rock song.
- **Power chord:** a two- or three-note chord of a root and its fifth, common in rock and punk.
- **Arpeggio:** the notes of a chord played one at a time instead of together.
- **Solo (lead playing):** a melody played over the rest of the music.
- **Scooped:** having less midrange than bass and treble.

Positions 2 and 4 combine two pickups. The combined sound is not simply louder: the two pickups see the string at different points, so some frequencies reinforce and others partly cancel. This produces the hollow, "quacky" tone of the in-between positions.

Yamaha does not publish the exact wiring of position 2 in an easily accessible form. In particular, it is not stated whether the humbucker is **split** there, meaning whether one of its two coils is switched off so that it acts like a single-coil. To check your own guitar, turn the amp to a low volume, select each position in turn, and lightly tap each pickup's **pole pieces** with a screwdriver. Pole pieces are the small metal studs or bars on top of a pickup that sit under the strings. A pickup that is active will make an audible tap through the speaker.

### Master Volume Knob

This knob sets how much of the pickup's signal reaches the cable. It is a **master** control, which means it acts on whichever pickups the switch has selected, as opposed to controlling one pickup only. The knob nearer the strings is usually volume; confirm this by turning each knob while playing.

Volume does more than set loudness, because the amplifier's distortion depends on how strong the incoming signal is:

- **On the clean channel**, turning the guitar volume down makes the sound quieter. A **channel** is one of the amp's two sound settings, described in the amplifier section.
- **On the drive channel**, which is the amp's distorted setting, turning the guitar volume down sends a weaker signal into the preamp, so it distorts less. Rolling the knob back from 10 to about 6 or 7 cleans up a distorted sound without touching the amp. This lets you switch between heavier and lighter sounds while playing.

Turning a passive volume knob down also removes a little treble, because of how the knob interacts with the cable. A volume knob below full will therefore sound slightly darker as well as quieter.

### Master Tone Knob

The tone knob is a **low-pass filter**, a circuit that lets low frequencies through and reduces high ones. A **capacitor** (an electronic component that passes high frequencies more easily than low ones) is connected so that, as the knob turns down, more of the treble is diverted to ground and lost.

- **10** gives no filtering, and the pickup sounds as bright as it can.
- **7–8** gives a gentle softening of the treble. This is useful to tame a harsh bridge pickup.
- **0–3** gives a dark, muffled sound. This setting is used for **"woman tone"**, a smooth, dark lead sound played with the neck pickup and distortion.

Because the knob can only remove treble, leave it at 10 as the default and turn it down only when the sound is too bright.

### Tremolo Bridge and Arm

The Pacifica 012 has a **vintage-style tremolo bridge**: a bridge that can tilt to change the tension of the strings, and therefore their pitch. The bridge pivots on screws at its front edge. Springs in a cavity on the back of the body pull the bridge against the tension of the strings.

The **tremolo arm** (also called the whammy bar) is a metal rod that fits into a hole in the bridge and is used as a lever to tilt it. Pushing the arm toward the body tilts the bridge forward, which slackens the strings and lowers their pitch. The bridge may be set to **float**, sitting slightly off the body so that it can move in both directions. If it floats, pulling the arm up raises the pitch. This works because a string's pitch depends on its tension: less tension means a lower pitch.

Points of use:

- Small, slow movements give **vibrato**, a slight, regular wavering of pitch on a held note or chord. Large movements give **dive-bombs**, dramatic drops in pitch made by pushing the arm all the way down.
- Heavy use tends to put the guitar out of tune. The strings slide slightly over the nut and saddles and do not always return to the same place, and the bridge may not return to the same angle. The **nut** is the slotted strip at the headstock end of the fretboard that holds the strings in place. **Saddles** are described in the next section. Check the tuning after using the arm hard.
- The arm can be removed when you are not using it, so it does not get knocked.
- The spring tension in the rear cavity was set at the factory for the original **string gauge**, which is the thickness of the set of strings. It only needs adjusting if you change string gauge, so leave it alone otherwise.

### Bridge Saddles

Each string rests on its own **saddle**, a small adjustable block on the bridge. The Pacifica 012 has six individually adjustable saddles.

- **Height screws** set the **action**, which is the height of the string above the **frets**. Frets are the metal strips across the fretboard; pressing a string just behind one shortens its vibrating length and raises the pitch. Lower action is easier to press but buzzes if it is too low.
- **Intonation screws** move the saddle toward or away from the neck. **Intonation** is how accurately the notes stay in tune as you play higher up the neck. Correct intonation makes the 12th-fret note exactly one **octave** above the open string. An octave is the interval between one note and the next note of the same name; the higher note vibrates exactly twice as fast. If notes high on the neck sound out of tune when the open strings are in tune, intonation is the usual cause.

These are setup adjustments, made once and then rarely touched. They are not controls you change while playing.

### Tuners

The six **tuners** (tuning machines) on the **headstock** each tighten or loosen one string. The headstock is the end of the neck, farthest from the body. A **gear ratio** inside each tuner means that many turns of the key make a small change in string tension, which allows fine control.

Tune *up* to the target note. If a string is **sharp** (slightly too high in pitch), loosen it below the note, so that it is **flat** (slightly too low), and then tighten it back up. Approaching from below leaves the string held under tension in the gear, so it stays in tune better.

### Output Jack and Strap Buttons

The **output jack** is the socket where the cable plugs into the guitar. It takes a standard **instrument cable**: a shielded cable with 6.35 mm (¼-inch) plugs that carries the signal to the amp. Plug it in fully. A half-inserted plug causes crackling or silence.

The two **strap buttons** are metal pegs on the body that hold a guitar strap. Loop the cable under the strap near the jack, so that a tug on the cable pulls on the strap instead of the jack.

## The Amplifier: Yamaha GA15II

The GA15II is a 15-watt practice amplifier with a single 16 cm (about 6.5-inch) speaker. It has two **channels**, which are separate preamp paths with different sounds: a **clean** channel and a **drive** (distorted) channel.

### Input Jack

Plug the guitar cable in here. This input is designed for an electric guitar's signal level and **impedance**, which is how strongly a circuit resists the flow of a signal. An input works best with sources of the impedance it was designed for. The amp is not intended for an acoustic guitar without a pickup, or for a microphone.

### DRIVE/CLEAN Switch

This button selects the channel:

- **Out (released):** the clean channel. The signal is amplified without deliberate distortion.
- **In (pressed):** the drive channel. The signal is distorted.

Each channel has its own volume knob, described below. The switch therefore changes the character of the sound and also which volume knob is in use.

### GAIN (Drive Channel)

**Gain** sets how much the drive channel's preamp amplifies the signal before the next stage. Distortion happens because an amplifier stage has a maximum output. When the input is amplified beyond that limit, the tops and bottoms of the waveform are cut off, which is called **clipping**. A clipped waveform contains many extra **harmonics**: higher frequencies that sound alongside a note's main pitch and shape its tone. The ear hears these added harmonics as distortion.

- **Low gain (1–3):** slight clipping on hard strums. This is called **crunch**: mostly clean, but breaking up when you dig in.
- **Medium gain (4–6):** classic rock distortion.
- **High gain (7–10):** heavy distortion with more **sustain**, which is how long a note keeps sounding before it dies away. Notes hold longer because the clipping evens out loud and soft playing, which is called **compression**. Noise and hum rise too, and chords with many notes turn into mush.

Gain changes the amount of distortion, not the loudness. The drive channel's loudness is set separately with its volume knob.

### VOLUME (Drive Channel)

This knob sets the loudness of the drive channel *after* the distortion has been created. It has two uses:

1. Set the overall loudness of the distorted sound to suit the room.
2. Match the loudness of the two channels, so that pressing the DRIVE/CLEAN switch changes the sound without a jump in volume.

### VOLUME (Clean Channel)

This knob sets the loudness of the clean channel. On a small amp like this one, very high clean volume may start to break up slightly. If you want a clean sound, keep it below the point where it starts to fuzz.

### BASS, MIDDLE, TREBLE (EQ)

These three knobs form the amp's **EQ** (equaliser), the set of controls that boost or cut ranges of frequencies. There is only one set, so they shape whichever channel is selected. Each knob affects a band of frequencies:

| Knob | Frequency range | Too little | Too much |
|---|---|---|---|
| Bass | Low end (body, "thump") | Thin, small sound | Boomy, muddy, especially with distortion |
| Middle | Mid-range (where most of the guitar's character sits) | Hollow, distant sound that gets lost in a band | Nasal, "honky" sound |
| Treble | High end (clarity, pick attack) | Dull, blanketed sound | Harsh, fizzy sound, especially with distortion |

On most amplifiers of this type, the EQ knobs interact with one another. Raising one band also changes how the others sound, so adjust them one at a time and listen between changes. A useful method is to set all three to 5, then change each by one or two numbers until the sound is right.

Two common patterns:

- **"Scooped" mids** (bass and treble higher, middle low) sound big and heavy when playing alone. In a band **mix**, the blend of all the instruments heard together, the guitar loses presence, because the mid-range is where it is heard.
- **Distortion exaggerates bass and treble problems.** Clipping adds harmonics, so a slightly boomy or bright clean setting often becomes very boomy or fizzy on the drive channel. Lower the bass and treble a little when using high gain.

### PHONES Jack

The **PHONES** jack is a 3.5 mm **mini jack**, the same small plug size used by most phone headphones. Plug headphones in here for silent practice. Headphones with a large 6.35 mm plug need an adapter. On most practice amps, inserting a headphone plug mutes the speaker. Check this on yours by plugging in with the volume low.

Lower the volume before putting the headphones on. The output level that is comfortable through a speaker across a room is much louder at the ear.

### AUX IN

Yamaha's specifications list an **AUX IN** input, for playing music from another device through the amp. It accepts a **line-level** source, meaning one with the standard signal strength of phones, computers and audio players, which is stronger than a guitar's signal. You can use it to play along with a song through the amp's speaker or your headphones. Set the backing track's volume on the phone itself and the guitar's volume with the amp knobs, so that the two can be balanced.

### Power Switch

The power switch turns the amp on and off. The order of switching matters, and is covered in the next section.

## Plugging In and Switching On

The GA15II manual instructs setting the volume to 0 before connecting cables or switching the power on or off. The reason is that plugging, unplugging and switching the amp on or off produce sudden voltage changes. At high volume, the speaker reproduces these as a loud pop, which is unpleasant and can strain both the speaker and your ears.

**To start:**

1. Turn both amp **VOLUME** knobs to 0.
2. Connect the cable to the guitar, then to the amp's **INPUT**.
3. Switch the amp **on**.
4. Set the guitar's volume to 10 and its tone to 10.
5. Strum and raise the amp's volume to the level you want.

**To finish:** Turn the amp's volumes to 0, switch the amp off, and then unplug the cable.

## Starting Settings

These are starting points, not fixed answers. The guitar's volume and tone are at 10 unless stated, and amp knobs are on a 0–10 scale.

| Sound | Pickup position | Channel | Gain | Bass | Middle | Treble | Notes |
|---|---|---|---|---|---|---|---|
| Clean chords | 4 or 5 | Clean | — | 5 | 5 | 6 | Clean volume to taste |
| Funky clean rhythm | 2, 3 or 4 | Clean | — | 4 | 6 | 6 | Short, muted strums |
| Crunch (light distortion) | 1 | Drive | 3 | 5 | 6 | 5 | Pick harder for more grit, softer for less |
| Rock rhythm / power chords | 1 | Drive | 6 | 5 | 6 | 5 | Palm muting tightens the sound |
| Heavy distortion | 1 | Drive | 8–9 | 5 | 4 | 5 | Lower bass if it booms. Mute unplayed strings. |
| Smooth lead | 5 | Drive | 6–7 | 5 | 6 | 4 | Guitar tone at 6–8 for a rounder sound |

Some of the terms in this table:

- **Muting:** touching strings lightly so that they stop ringing or do not sound at all.
- **Palm muting:** resting the side of the picking hand lightly on the strings near the bridge. It gives a tight, chugging sound.

### Two Habits

- **Use less gain than seems right.** Heavy distortion hides uneven picking and unmuted strings when playing alone. However, it makes chords and fast passages indistinct. Most recorded rock uses less distortion than beginners expect. A moderate gain setting also shows timing and muting errors clearly, which makes it better for practice.
- **Change one control at a time.** Many knobs interact: guitar volume and amp gain, and the three EQ bands with each other. If you change several at once, you cannot tell which change made the difference.
