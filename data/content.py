CONTENT = {
    # ── S4 Task type descriptions ──────────────────────────────────────────────
    "s4_descriptions": {
        "generative": {
            "label": "Generative",
            "tagline": "Start from zero. Raw output — quantity over quality.",
            "examples": ["Writing a first draft", "Coding a new schema", "Brainstorming ideas"],
        },
        "refinement": {
            "label": "Refinement",
            "tagline": "Polish existing work. Quality over speed.",
            "examples": ["Editing paragraphs", "Debugging code", "Mixing audio"],
        },
        "comprehension": {
            "label": "Comprehension",
            "tagline": "Build mental models. Depth over coverage.",
            "examples": ["Reading research papers", "Studying proofs", "Analyzing case studies"],
        },
        "problem_solving": {
            "label": "Problem-solving",
            "tagline": "Reach a solution. You know what final result should like, but you don't know the path to it.",
            "examples": ["Proving theorems", "Fixing unknown bugs", "Mapping risks"],
        },
    },

    # ── Step 1 examples ────────────────────────────────────────────────────────
    "step1_examples": {
        "generative": [
            "Write the first 400 words of the lit review — no editing, just get it down — ___min",
            "Code the basic structure of the database schema — ___min",
            "Brainstorm 10 potential target customer segments for the pitch — ___min",
        ],
        "refinement": [
            "Rewrite 3 body paragraphs so each one has a clear topic sentence — ___min",
            "Fix the balance issues in the audio mix for the bridge section — ___min",
            "Fix the 3 failing algorithm tests without introducing new ones — ___min",
        ],
        "comprehension": [
            "Analyze the key argument in 2 case studies and write a one-paragraph summary of each — ___min",
            "Work through the proof on page 12 and explain each step in your own words — ___min",
            "Summarize the first 20 slides of this lecture in your own words — ___min",
        ],
        "problem_solving": [
            "Map 3 financial risks in the business model and propose a mitigation for each — ___min",
            "Work through Economics Problem Set questions 1–5 — ___min",
            "Identify and fix the root cause of the presentation transition glitch — ___min",
        ],
    },

    "step1_format": 'Format: action verb + quantity. e.g. "Write 400 words / Fix 3 tests / Summarize 20 slides"',

    # ── Plan A options (when difficulty < 6) ─────────────────────────────────
    "plan_a": {
        "generative": {
            "time":       "Race your last session's speed — same output, 15% less time.",
            "quality":    "Every sentence must advance the argument — no filler transitions.",
            "constraint": "No deleting any written content. Keep your momentum.",
        },
        "refinement": {
            "time":       "Same number of edits — finish 15% faster than last time.",
            "quality":    "Readable on first pass — no sentence should require a second read.",
            "constraint": "No AI help for debugging — only error messages and official docs.",
        },
        "comprehension": {
            "time":       "Same content — reduce your time budget by 15%.",
            "quality":    "Feynman Technique: explain every concept to a complete outsider.",
            "constraint": "Close the source after each section — write from memory only.",
        },
        "problem_solving": {
            "time":       "Same problems — finish 15% faster than your last estimate.",
            "quality":    "Your solution must be explainable to someone else — no gaps allowed.",
            "constraint": "No skipping steps. Show every line of reasoning.",
        },
    },

    # ── Sticky note reference examples ───────────────────────────────────────
    "sticky_examples": {
        "generative":     "Write the first 400 words of the lit review — no editing, just get it down — 45min",
        "refinement":     "Rewrite 3 body paragraphs so each one has a clear topic sentence — 30min",
        "comprehension":  "Work through the first 20 slides of this lecture and summarize in your own words — 40min",
        "problem_solving":"Work through Economics Problem Set questions 1–5 — 50min",
    },

    # ── Citations ─────────────────────────────────────────────────────────────
    "citations": {
        "conditioned_cue": {
            "theory": "Conditioned Cue",
            "apa":    "Based on classical conditioning principles (Pavlov, 1927); applied to focus routines in habit formation literature (Wood & Neal, 2007; Clear, 2018).",
            "plain":  "Performed consistently before every session, "
        "it becomes a conditioned cue. And eventually, the ritual itself begins to "
        "shift your cognitive state before you've even picked up the task."},
        "attentional_control": {
            "theory": "Attentional Control Theory",
            "apa":    "Eysenck, M. W., Derakshan, N., Santos, R., & Calvo, M. G. (2007). Anxiety and cognitive performance: Attentional control theory. Emotion, 7(2), 336–353.",
            "plain":  " Anxiety and emotional load don't just feel distracting — they measurably compress the working memory capacity available for cognitive tasks. The act of writing creates an offload that closes the active mental loop.",
        },
        "embodied_cognition": {
            "theory": "Embodied Cognition",
            "apa":    "Wilson, M. (2002). Six views of embodied cognition. Psychonomic Bulletin & Review, 9(4), 625–636.",
            "plain":  "Physical discomfort competes for cognitive bandwidth. It isn't just uncomfortable but generates a continuous low-level signal that competes with the task for processing capacity. Addressing physical needs before a session removes a hidden drag on performance.",
        },
        "task_switching": {
            "theory": "Task-switching Cost",
            "apa":    "Monsell, S. (2003). Task switching. Trends in Cognitive Sciences, 7(3), 134–140.",
            "plain":  "Each task switch costs 15–40% of productive capacity. Pre-defining one specific, bounded task eliminates the switching tax before you even start.",
        },
        "dopamine": {
            "theory": "Dopamine & Prediction Error",
            "apa":    "Schultz, W. (1997). Dopamine neurons and the prediction of reward. Science, 275(5306), 1593–1599.",
            "plain":  "Dopamine fires not at reward itself, but at the anticipation of reward — the gap between where you are and where you're trying to get. A difficulty of ~7/10 sustains this prediction-error loop and keeps you engaged.",
        },
        "dmn": {
            "theory": "Default Mode Network",
            "apa":    "Raichle, M. E., MacLeod, A. M., Snyder, A. Z., Powers, W. J., Gusnard, D. A., & Shulman, G. L. (2001). A default mode of brain function. PNAS, 98(2), 676–682.",
            "plain":  "During rest, the brain's default mode network consolidates what you just processed. Fragmented breaks — checking notifications, scrolling — interrupt this integration and reduce the quality of your next focus block.",
        },
        "zeigarnik": {
            "theory": "Zeigarnik Effect",
            "apa":    "Zeigarnik, B. (1927). Das Behalten erledigter und unerledigter Handlungen. Psychologische Forschung, 9, 1–85.",
            "plain":  "Unfinished tasks create intrusive thoughts that persist until the task is resolved or offloaded. Writing \"next step is ___\" gives the brain permission to stop holding the loop open.",
        },
        "boundary_theory": {
            "theory": "Boundary Theory & Psychological Detachment",
            "apa":    "Nippert-Eng, C. (1996). Home and Work. University of Chicago Press. Sonnentag, S., & Bayer, U. V. (2005). Switching off mentally. Journal of Occupational Health Psychology, 10(4), 393–414.",
            "plain":  "Psychological detachment from work during rest is the single strongest predictor of recovery quality. A brief closing ritual marks a clear boundary, enabling genuine detachment.",
        },
        "variable_ratio": {
            "theory": "Variable Ratio Reinforcement",
            "apa":    "Skinner, B. F. (1938). The Behavior of Organisms. Appleton-Century-Crofts.",
            "plain":  "Random rewards are more effective at sustaining behavior than fixed rewards — the same mechanism that makes slot machines compelling, applied deliberately here. Unpredictability keeps dopamine engagement higher between sessions.",
        },
        "dopamine_anticipation": {
            "theory": "Dopamine Anticipation",
            "apa":    "Schultz, W. (1997). Dopamine neurons and the prediction of reward. Science, 275(5306), 1593–1599.",
            "plain":  "Dopamine fires not at completion, but at the anticipation of reward. Stopping while momentum is still present preserves a positive association with the task — the brain encodes the work as \"rewarding and unfinished\" rather than \"exhausting and done.\" This anticipatory state lowers the activation threshold for the next session.",
        },
        "dopamine_completion": {
            "theory": "Dopamine & Completion",
            "apa":    "Schultz, W. (1997). A neural substrate of prediction and reward. Science, 275, 1593–1599.",
            "plain":  "Physically marking a task complete triggers a small dopamine release that reinforces the completion behavior, making it easier to start the next session.",
        },
        "identity_habits": {
            "theory": "Identity-Based Habits",
            "apa":    "Clear, J. (2018). Atomic Habits. Avery.",
            "plain":  "Behavior that reinforces a self-concept is more durable than behavior driven by goals or outcomes. Each session is a vote for the kind of person you're becoming.",
        },
        "csikszentmihalyi_flow": {
            "theory": "Flow Theory",
            "apa":    "Csikszentmihalyi, M. (1990). Flow: The psychology of optimal experience. Harper & Row.",
            "plain":  "<ul style='margin-top: 8px; margin-bottom: 8px; padding-left: 20px;'><li>Clear goals at every step</li><li>Immediate feedback</li><li>Challenges and skills are balanced</li><li>Actions and awareness are merged</li><li>No time to be distracted</li><li>Not worrying about failing</li><li>Self-consciousness disappears</li><li>Sense of time becomes distorted</li><li>The activity becomes autotelic</li></ul>",
        },
    },

    # ── D3 Feedback Loop ──────────────────────────────────────────────────────
    "d3_intro": "Three mechanisms that sustain flow across Pomodoros:",
    "d3_mechanism_1": (
        "**1. Physical reward signal**\n\n"
        "When you finish, cross off the sticky note immediately. Don't skip this — the physical act matters."
    ),
    "d3_mechanism_2": (
        "**2. Pomodoro micro-rewards**\n\n"
        "After each Pomodoro, randomly draw one reward from your small pool. Don't choose — let it be random."
    ),
    "d3_mechanism_3": (
        "**3. Identity-based affirmation**\n\n"
        "At the end of the session, complete this sentence: \"Today I was someone who ___.\"\n"
        "You'll do this in the After Flow step."
    ),
    "d3_tutorial_break": (
        "**During Pomodoro breaks:**\n\n"
        "No phone, no social media. Step away, stretch, look out the window, drink water."
    ),
    "d3_bullets": [
        "Cross off the sticky note physically the moment you finish.",
        "Randomly draw one small reward — don't pick, let it be random.",
        "During breaks: no phone. Step away, stretch, look out the window.",
        'Say your identity statement: "Today I was someone who ___"',
    ],

    # ── A3 data-analysis insight examples ────────────────────────────────────
    "a3_insights": {
        "generative": [
            '"You overestimate quality-check time by 50% — add 20% to your raw estimates for this type."',
            '"Brainstorm sessions are 2× more productive before 10am — protect that window."',
        ],
        "refinement": [
            '"Debug tasks average 2.5× longer than estimated — use a ×3 multiplier for unknowns."',
            '"Your flow success rate is highest at difficulty 6/10 — aim for that sweet spot."',
        ],
        "comprehension": [
            '"Comprehension flow rate drops near zero after 3pm — schedule this work in mornings."',
            '"80% of your interruptions are mind-wandering — try shortening Pomodoros to 20 minutes."',
        ],
        "problem_solving": [
            '"35% completion rate for tasks rated 8+ difficulty — break these down more aggressively."',
            '"60% of your interruptions are external — move to a library or use noise-canceling."',
        ],
    },

    # ── Before Flow rationale (Tutorial mode) ────────────────────────────────
    "b1_rationale": (
"Before you start, write down anything unresolved — tasks, worries, things you're holding in your head. "
"Then check: is anything more urgent than what you're about to do? If yes, handle it first. "
"If no, set it aside and move on."
    ),
    "b2_rationale": {
        "quiet":         "Auditory interruptions are the most reliably flow-breaking stimulus — even anticipated noise degrades performance.",
        "notifications": "A single notification check costs an average of 23 minutes of recovery time (Gloria Mark, UC Irvine, 2008).",
        "light":         "Natural or bright light increases alertness and reduces fatigue during sustained cognitive work.",
        "air":           "CO₂ buildup in poorly ventilated rooms measurably impairs cognitive performance within 45 minutes.",
    },
    "b3_rationale": (
        "Physical discomfort competes for cognitive bandwidth. "
        "Hunger, thirst, a full bladder, or postural pain are low-level stressors that "
        "continuously draw attention away from the task. Addressing them takes 60 seconds; "
        "ignoring them costs hours."
    ),
    "b4_rationale": (
        "Repeated consistently before every session, a ritual becomes a conditioned cue — "
        "the brain learns that after the ritual, deep work follows. Over time, the ritual "
        "itself begins to shift your cognitive state before you've even picked up the first task."
    ),

    # ── A1 exit timing ────────────────────────────────────────────────────────
    "a1_content": (
        "The best time to stop is **not** when you're exhausted.\n\n"
        "Stop when progress is visible and you still have energy left.\n\n"
        "**Signs it's time to stop:** you've re-read the same sentence twice without it "
        "registering, or you've lost focus more than 3 times in a row."
    ),

    # ── Difficulty table ──────────────────────────────────────────────────────
    "difficulty_table": [
        ("1–3", "Too easy", "No challenge — attention will wander. Adjust via Plan A."),
        ("4–5", "Slightly easy", "Mild engagement. Consider Plan A to sharpen the edge."),
        ("6–8", "Sweet spot ✓", "Challenge meets skill. Flow is achievable. Proceed."),
        ("9–10", "Too hard", "Overwhelm blocks focus. Break the task into subtasks first."),
    ],

    # ── Life Layer ────────────────────────────────────────────────────────────
    "life_layer_sections": [
        {
            "heading": "🧠 Cognitive Substrate",
            "items": [
                (
                    "Sleep",
                    "7–8 hours of consistent, quality sleep is the single highest-leverage "
                    "intervention for cognitive performance. A fixed sleep schedule anchors your "
                    "circadian rhythm and stabilizes your alertness windows throughout the day.",
                ),
                (
                    "Exercise",
                    "Regular aerobic exercise increases BDNF (brain-derived neurotrophic factor), "
                    "which directly supports neuroplasticity and sustained attention. Even 20–30 "
                    "minutes three times a week produces measurable cognitive effects within weeks.",
                ),
                (
                    "Fragmented information diet",
                    "Checking social media, news, or messages in short bursts throughout the day "
                    "trains your attentional system to expect interruption — and makes sustained "
                    "focus progressively harder. Batching information consumption to 1–2 windows "
                    "per day protects your baseline capacity for deep work.",
                ),
            ],
        },
        {
            "heading": "⚡ Energy & Body",
            "items": [
                (
                    "Nutrition",
                    "Blood sugar stability affects attention more than most people realize. "
                    "Large meals cause energy crashes; chronic caffeine reliance masks underlying "
                    "fatigue rather than resolving it. Sleep and exercise have much bigger returns "
                    "than dietary optimization.",
                ),
                (
                    "Recovery quality",
                    "The quality of your rest between sessions determines the quality of your next "
                    "session. Genuine breaks — walking, eating, resting without screens — allow "
                    "physical and cognitive recovery. Scrolling does not count as rest.",
                ),
            ],
        },
        {
            "heading": "🎯 Psychological Clarity",
            "items": [
                (
                    "Emotional debt",
                    "Don't let unresolved anxiety, guilt, or conflict accumulate. Address things "
                    "early, before they become background noise that drains your working memory. "
                    "The B1 worry-parking exercise handles it within a session — but the deeper "
                    "fix is upstream: deal with things when they're small.",
                ),
                (
                    "Goal clarity",
                    "Flow requires a clear target. Vague long-term goals generate vague daily "
                    "tasks, which generate vague flow attempts. If your daily tasks feel "
                    "disconnected from anything that matters, the difficulty-calibration step will "
                    "feel hollow. The fix is upstream: sharper goals, and honest priority ranking.",
                ),
                (
                    "Awareness of where your time goes",
                    "Most people significantly overestimate how much focused work they actually "
                    "do in a day. Time-tracking for even one week tends to surface large "
                    "discrepancies between perceived and actual deep work. You can't optimize "
                    "what you haven't measured.",
                ),
            ],
        },
    ],

    # ── Closing statement (practical mode / short) ───────────────────────────
    "closing_statement": (
        "Flow is not talent — it's a system: "
        "engineered clarity, controlled difficulty, protected dopamine, and repeated ritual. "
        "Every session you run this system, you're training the neural pathways that make "
        "deep work feel less like effort and more like the default."
    ),

    # ── Closing statement (tutorial mode / long) ──────────────────────────────
    "closing_statement_tutorial": (
        "<p><strong>Flow is not talent — it's a system:</strong><br>"
        "engineered clarity, controlled difficulty, protected dopamine, and repeated ritual.</p>"
        "<p>When you iterate on this system and make it your own, flow stops being something "
        "you wait for — it becomes something you can enter, anytime.</p>"
        "<p>Most people live in distraction.<br>"
        "But when you start stacking flow sessions, your experience of time changes —<br>"
        "from hours lost, to moments deeply lived.</p>"
        "<p>Flow rewires your brain.<br>"
        "It builds confidence, accelerates learning, and creates a sense of meaning through growth.</p>"
        "<p>And it doesn't stop at work.<br>"
        "You can bring it into training, relationships, creativity — even rest.</p>"
        "<p>So the goal isn't just to experience flow more often.<br>"
        '<span class="closing-highlight">It\'s to design a life where flow is the default — not the exception.</span></p>'
        "<p>Because in the end, flow doesn't just make you more productive.<br>"
        '<span class="closing-highlight">It makes your life richer.</span> '
        "Hope this tutorial can help you enter flow whenever you want!</p>"
    ),
}
