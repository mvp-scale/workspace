# T309: which steps make a story slow (read only; windows 105, 107, 108; 201 stories; machine load about 0.8, so the times are not inflated)
Result: 46 of 201 stories took over 600 ms. On those, three steps hold 77.1 percent of the time: structure_pack 38.7, topic_landing 29.0, facts 9.4 (windows 5.7, place_linker 6.3). The listed steps add up to 100 percent of total time by construction (the total is their sum).
What drives it: slow stories are long ones. Median text length 5,599 characters against 337 for the rest; total time against text length, rank correlation 0.95. structure_pack time follows text length (0.84). topic_landing time follows the number of sentences it votes on (0.90); slow stories have a median of 25 sentences voted, others 3.
Fix proposal, ranked by time at stake (each needs the owner's yes because it changes live code; each is tested on the frozen 230-story replay first, with the quality change reported beside the saved time):
1. structure_pack: place words from a capped part of the text, as the windows step already caps at 12 windows. At stake: up to its 38.7 percent of slow-story time. Cost to check: placed words past the cap are lost, which touches Understand and Knowledge.
2. topic_landing: the vote already sits at 25 sentences for long stories, so the 118 ms median is the cost of that vote; a smaller cap trades topic accuracy for time. At stake: up to 29.0 percent. Must be tested against topic score on answered stories.
3. facts: 9.4 percent; lower priority.
Not changed by this card: any live code.
