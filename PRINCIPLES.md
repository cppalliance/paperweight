# What we look for in a proposal (V2 draft)

Status: **draft awaiting principal investigator sign-off**. Do not run V2 model evaluations until the investigator reviews and locks this file and [RUBRIC.md](RUBRIC.md).

We start with a bias: an author asking C++ to make a lasting commitment should explain what users gain from that commitment. A paper can make a strong case that a facility is useful and leave a reader wondering why it belongs in the standard.

These are our expectations for a first proposal. They guide what we investigate. Paperweight records which questions the author attempts to answer and shows the exact passage it found. Readers decide whether those answers hold up.

## 1. What every proposal should explain

**Who has the problem, and what happens today?** Show a task someone needs to perform. Walk through the current approach and point to the place where it breaks down. A concrete example lets readers see the problem even if they disagree with the solution.

**What changes if WG21 acts?** Show the same task with the proposal. Compare that outcome with what users could reasonably expect if WG21 did nothing. Libraries, tools, and programming practices can keep improving while the standard stands still.

**How widely are the benefits distributed?** *(Needs PI wording review from V1.)* Identify who benefits directly and indirectly. Describe how much they gain and what evidence shows the reach of that benefit across independent users, organizations, and application domains. Explain whether the benefit grows as adoption increases. For example, few programmers write allocators, but improvements to an allocator can benefit everyone who uses a container built on it.

### Why this remedy, and why this much?

Identify the alternatives considered, including doing nothing and external competing designs. Describe how each was evaluated, against which requirements, and what the evaluation revealed. At first submission, an unsuccessful attempt can be as informative as a working demonstration.

Connect those requirements to the motivating use cases. Show what the proposal deliberately omits or defers to future work and why. Note that V2 scores **deliberate exclusions** (`scope_restraint`) rather than attempting to judge whether the remaining design is the narrowest possible remedy, because V1 showed subjective minimality judgments are unreliable (75% to 87.5% across four formulations). Identify assumptions that still need testing.

### What does adopting this foreclose in the future?

Standardization spends some of the design freedom available to future committees. Explain what the feature costs to adopt, what it costs to retain, and what it makes harder to do tomorrow.

Identify what implementers must build and maintain, what programmers must learn, and which existing features must accommodate the change. Who pays those costs, even if they never use the facility? What other work might have to wait?

Name a future change and trace how today's decision affects it. Would adding an overload change the meaning of existing calls? Would a guarantee about representation rule out a different implementation? If the design keeps an option open, explain how. A list of possible extensions tells readers what might come next. The question here is how adopting this design changes their choices.

## 2. Library proposals

**Why would users benefit from a standard facility over an independently distributed library?** An author can often publish a library and let users adopt it without changing compilers. We want to know how far that route gets them.

For example, two libraries might each provide a perfectly usable type for the same concept. Show where a caller must convert between them, what gets lost, and how a shared type would change that interaction. If the obstacle is distribution, describe who cannot use the library and why standard distribution would help.

The narrower the population served, the stronger the case for independent distribution. If a facility primarily serves one organization or a specialized industry, explain why including it in the standard library benefits the wider C++ community.

Where implementations exist, describe who tried them, what they built, and what changed as a result. Adoption can establish demand. The separate question is what those users still need from WG21.

## 3. Language and toolchain proposals

**What would changing the language let programmers express or guarantee?** Show where existing language features, library techniques, or tools fall short. If a workaround works, show the price of using it. Explain how the proposed rule affects existing code as well as the motivating example.

Proposals that combine a standard-library interface with new core-language syntax, semantics, or compiler intrinsics face the same deployment constraint as pure language proposals, because users cannot adopt them without a modified toolchain.

Trying a compiler fork can mean changing the toolchain for an entire project. Publishing a fork gives people access to an experiment, but expecting production adoption on the same terms as a library would bias the inquiry against language proposals.

We therefore look for other ways to observe the idea at work. A compiler experiment can expose interactions with overload resolution. A survey of existing code can show how often a workaround occurs. Experience with a vendor extension or another language can illuminate a design choice. Tell readers what the comparison establishes and where it stops.

## How we revise this position

When a paper offers evidence our questions miss, we will record the passage and paper revision in [LOG.md](LOG.md), describe what it might establish, and look for other examples and counterexamples. We will document why we changed our expectations or kept them.

Whether evidence matters and whether a model can reliably recognize it are separate questions. If we cannot score something consistently, that tells us about the instrument. It does not settle the value of the evidence.
