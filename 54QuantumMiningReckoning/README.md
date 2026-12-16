<!-- wp:image {"linkDestination":"custom"} -->
<figure class="wp-block-image"><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/Quantum_Bitcoin_Mining_files/GOLD1062A-1024x576.png" target="_blank" rel="noopener"><img src="https://github.com/demining/Quantum-Bitcoin-Mining/raw/main/Quantum_Bitcoin_Mining_files/GOLD1062A-1024x576.png" alt="Quantum Bitcoin Mining: From NISQ Promises and Reversible SHA-256 to Hybrid Search, Block Economics, and Quantum Sources of Entropy"/></a></figure>
<!-- /wp:image -->

<!-- wp:paragraph -->
<p>Quantum computing poses two fundamentally different questions for Bitcoin researchers: can it undermine the cryptographic assumptions underlying ownership of funds, and can it change the cost of participating in proof of work? These questions share a technological foundation but require different threat models. Shor’s algorithm addresses factoring and discrete logarithms; for elliptic-curve cryptography, its significance lies in recovering a secret scalar from a public key using a sufficiently powerful fault-tolerant quantum computer. Mining involves a different task: finding a valid block header whose double SHA-256 hash does not exceed the target threshold. Here, the central tool is amplitude amplification, not solving a discrete logarithm. Confusing these scenarios exaggerates some risks while underestimating others.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>This article brings together five complementary lines of inquiry: auditing the energy promises of NISQ mining; assessing the completeness of a quantum SHA-256 implementation; analyzing search with separate classical and quantum budgets; investigating the limits of quantum advantage in a competitive block race; and identifying the actual role of quantum random number generators. The overall objective is not to confirm a predetermined forecast, but to establish the boundaries of what has been demonstrated: which conclusions follow from query-complexity theorems, which follow from a logical circuit, which require physical measurements, and which concern mining infrastructure management rather than computational acceleration.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The methodological foundation consists of the critical reviews, arithmetic audits, repository descriptions, and accompanying programs presented in the main body. The introduction and conclusion synthesize this material; they do not represent a new independent execution of the listed programs, a recheck of every external publication, or a hardware experiment. Historical network metrics, parameters of specific models, and expected simulation results are considered strictly within their stated scope. This structure is necessary because a correct demonstration of a mathematical mechanism does not establish the practical feasibility of a complete system.</p>
<!-- /wp:paragraph -->

<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->

<!-- wp:image {"width":"1024px","height":"auto","aspectRatio":"3.170278637770898","linkDestination":"custom"} -->
<figure class="wp-block-image is-resized"><a href="https://www.youtube.com/watch?v=TfioDla_XPE"><img src="https://github.com/demining/Quantum-Bitcoin-Mining/raw/main/Quantum_Bitcoin_Mining_files/image-15-1024x323.png" alt="Quantum Bitcoin Mining: From NISQ Promises and Reversible SHA-256 to Hybrid Search, Block Economics, and Quantum Sources of Entropy" style="aspect-ratio:3.170278637770898;width:1024px;height:auto"/></a></figure>
<!-- /wp:image -->

<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->

<!-- wp:list -->
<ul class="wp-block-list"><!-- wp:list-item -->
<li>Tutorial: <a href="https://youtu.be/TfioDla_XPE">https://youtu.be/TfioDla_XPE</a></li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Tutorial: <a href="https://cryptodeeptech.ru/quantum-mining-reckoning">https://cryptodeeptech.ru/quantum-mining-reckoning</a></li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Tutorial: <a href="https://dzen.ru/video/watch/6b20ab631795c529d89df660">https://dzen.ru/video/watch/6b20ab631795c529d89df660</a></li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Google Colab: <a href="https://github.com/demining/CryptoDeepTools/tree/main/54QuantumMiningReckoning">https://github.com/demining/CryptoDeepTools/tree/main/54QuantumMiningReckoning</a></li>
<!-- /wp:list-item --></ul>
<!-- /wp:list -->

<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">Problem Statement: From Hash Probability to the Cost of an Accepted Block</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#problem-statement-from-hash-probability-to-the-cost-of-an-accepted-block"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>When SHA-256 is modeled as a uniform 256-bit function, the probability that a new header satisfies H ≤ T is p = (T + 1)/2<sup>256</sup>. Here, T is an inclusive integer threshold, and H is the numerical interpretation of the SHA-256d result under the protocol’s rules. This probability characterizes a model of the candidate set, not internal randomness in the hash function: a particular header always has the same hash. Recomputing an already checked header does not create a new independent chance of finding a block.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>In an explicitly defined finite domain of N candidates, Grover’s formulas depend on the actual number of solutions M. With an ideal oracle, the success probability after r iterations is sin²[(2r + 1)arcsin√(M/N)]. If the solution fraction is small and known, a near-optimal iteration count for high success probability is of order √(N/M), whereas classical search requires on the order of N/M checks. However, the expected value of M, equal to Np in the random-hash model, does not guarantee even one solution in the chosen domain. When M = 0, amplitude amplification cannot create a valid header.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>This is why the square root in a query-count estimate cannot automatically be translated into seconds, joules, capital expenditure, or profitability. A search iteration includes reversible predicate computation, phase marking, uncomputation of intermediate results, and diffusion. Its duration and energy depend on the architecture, circuit depth, control, and error correction. Mining additionally involves competing blocks, stale templates, and the probability that a discovered block enters the main chain. The relevant comparison is therefore not an abstract “quantum hash,” but the complete process of obtaining a correct result under specified time, success-probability, and energy-accounting boundaries.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">1. NISQ Miners and the Energy Promise: What the Comparison with Sweden Means</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#1-nisq-miners-and-the-energy-promise-what-the-comparison-with-sweden-means"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The first line of inquiry examines the gap between the impressive scale of the claimed savings and the quality of the calculation supporting them. Comparing proof-of-work energy consumption with that of a country is useful for public discussion, but does not replace defining the measured quantity. Electricity consumption and total energy consumption differ; annual network energy, the power of one device, and the expected cost of a solo-mined block have different dimensions and denominators. In the material examined here, the comparison with Sweden refers to the historical context of the original paper, not the current network.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The arithmetic audit shows why normalization must be checked before discussing a quantum architecture. A 3,010 W device consumes 1,806,000 J in 600 seconds. Neither expressing power in watts “per block” nor measuring energy over one average interblock interval gives the energy per successful block for an individual miner. That quantity depends on the miner’s share of computing resources and success probability. Likewise, the historical figure of 126.7 TWh per year requires consistent conversion using the expected number of network blocks, rather than arbitrary transfer into an energy baseline.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>NISQ means noisy intermediate-scale quantum devices, not exemption from coherence requirements. A low probability of finding a block is inherent in mining; hardware errors destroying computational interference are a different phenomenon. A short toy search can illustrate amplitude amplification, but does not show that a complete SHA-256d oracle fits within the available depth or retains an advantage after preparation, readout, and restarts.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Landauer’s limit is a separate subject of analysis. A thermodynamic lower bound on the cost of logical information erasure is not a quantum computer’s electricity-meter reading. Reversibility does not imply zero consumption by control electronics, cooling, or physical gates. The energy promise under discussion should therefore be treated as a hypothesis requiring a consistent model and measurements. Even demonstrated device efficiency does not automatically determine network-wide savings: difficulty adjustment, equipment adoption, and participant incentives change the scale of resource use. A detailed audit appears in the <a href="https://cryptodeeptech.ru/quantum-mining-reckoning/#research-nisq">first research section</a>.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">2. Quantum SHA-256: A Functional Circuit Is Not Yet a Miner</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#2-quantum-sha-256-a-functional-circuit-is-not-yet-a-miner"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The second line of inquiry clarifies what experimental evidence establishes. Implementing XOR with CNOT, testing a small set of gates, building a reversible compression function, hashing a complete message, and constructing a coherent mining oracle are successive but nonequivalent stages. Success at an early stage does not automatically validate later ones. In particular, a stabilizer simulator’s capacity must not be equated with the number of arbitrary-state qubits actually simulated, and a small hardware fragment must not be presented as complete Bitcoin mining.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>X and CNOT implement affine Boolean transformations and do not, by themselves, cover SHA-256’s nonlinear logic. A reversible implementation requires suitable nonlinear primitives, such as Toffoli gates, carry logic for addition modulo 2³², and working registers. One SHA-256 compression comprises 64 rounds, but is not equivalent to complete double hashing of an 80-byte Bitcoin header. A search oracle must additionally handle serialization and padding, variable fields, threshold comparison, and restoration of auxiliary registers to their initial state.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Testing a circuit on computational-basis states has value in its own right: in a correct ideal implementation, a fixed input must yield the correct deterministic digest. However, this test does not demonstrate quantum speedup. Likewise, counts of logical qubits, T gates, or Toffoli operations describe a resource model, not physical energy consumption. Translating them into physical resources requires specifying the error-correcting code, noise level, target failure budget, connectivity, and organization of non-Clifford resources.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Thus, an energy advantage begins not with a declaration of reversibility or a table of industry-wide energy consumption, but with a reproducible comparison of identical tasks. For hashing, this might mean energy per correct digest; for mining, energy per discovered threshold solution under a specified deadline and probability distribution. The status of SHA-256 implementation, the capabilities of the qSHA256 research tool, and the limits of the corresponding demonstrations are examined in the <a href="https://cryptodeeptech.ru/quantum-mining-reckoning/#research-sha256">second section</a>.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">3. Hybrid Search: Accounting Separately for Classical and Quantum Queries</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#3-hybrid-search-accounting-separately-for-classical-and-quantum-queries"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The third line of inquiry rejects the assumption that all hash-function queries are already available in an equally inexpensive coherent form. A real participant may combine classical preprocessing and candidate verification with a limited number of quantum queries. The mathematical description must therefore account for two budgets: τ<sub>c</sub> for classical queries and τ<sub>q</sub> for coherent queries. This is not merely an engineering qualification, but a different way of formulating search security under heterogeneous resources.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>In the hybrid-search paper examined here, the success-probability upper bound takes the form min{1, ν<sub>D</sub>(2√τ<sub>c</sub> + 2τ<sub>q</sub> + 1)²}, where ν<sub>D</sub> characterizes the distribution of marked elements. For a finite domain, the stated definition makes this parameter the maximum marginal probability that a chosen element is marked. The bound reveals linear scaling with the classical budget and quadratic scaling with the quantum budget in the respective regimes, but does not specify the runtime or energy efficiency of a particular device.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>This distinction is especially important for Bitcoin security. Failure to satisfy a sufficient condition in a theoretical model does not establish a feasible attack on the live network. Assumptions about interaction rounds, resource allocation, adversarial scheduling, and participant behavior are required. An oracle-model search theorem is also not an implementation of SHA-256d, an analysis of every kind of collision, or an attack on signatures. This article uses the hybrid approach as a tool for properly accounting for capabilities, not as a ready-made consensus-defense mechanism. Its definitions and a numerical illustration appear in the <a href="https://cryptodeeptech.ru/quantum-mining-reckoning/#research-hybrid">third section</a>.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">4. The Square Root and the Price of a Block: Depth, Parallelism, and Competition</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#4-the-square-root-and-the-price-of-a-block-depth-parallelism-and-competition"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The fourth line of inquiry translates query advantage into the language of limited coherent time. In the small-angle regime, with sufficiently many completed iterations, the success probability of one idealized machine over time t is approximately 4v²t²p, where v is the rate of complete iterations. If each processor can perform only short searches, expanding the fleet does not replace missing depth for free. To reach a fixed overall success probability, an independent fleet in this model requires on the order of 1/(v²t²p) machines.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>This exposes the key difference between algorithmic advantage and engineering competitiveness. The quadratic dependence on coherent time remains, but a slow oracle and a short available window may require an extraordinarily large number of devices. With fixed power, speed, and time parameters, the normalized quantum-to-classical ratio in this approximation may be almost independent of difficulty. This does not mean absolute resource requirements stop growing: a common factor cancels in the ratio of two growing quantities.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The requirement to “find a solution in 600 seconds” must not be confused with an actual consensus rule either. Ten minutes is the target average interval between blocks, not a hard expiry time for each attempt. A competing block changes the current template and may interrupt coherent search before measurement. A strategy must therefore be assessed using a model of other miners’ block arrivals, restarts, and result propagation, not just a fixed time interval.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Finally, the search space must contain realizable headers. At the chosen difficulty, a small nonce register may overwhelmingly likely contain no solution at all; an arbitrary Merkle root does not guarantee a corresponding transaction set. These limitations do not refute Grover’s algorithm, but they prevent an idealized search domain from being assigned the properties of a real miner without further justification. Resource models, energy normalization, and the network-race model are investigated in the <a href="https://cryptodeeptech.ru/quantum-mining-reckoning/#research-block-cost">fourth section</a>.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">5. QRNG: Entropy Quality Without Faster Hashing</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#5-qrng-entropy-quality-without-faster-hashing"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The fifth line of inquiry separates a quantum randomness source from a quantum computer. A QRNG supplies random data to a classical system, but does not create a superposition of candidates inside SHA-256, change the target threshold, or implement amplitude amplification. In a model of independent uniform hash outputs, the probability of at least one success after checking U distinct headers is 1 − (1 − p)<sup>U</sup>. For fixed U, a quantum origin of the enumeration order does not increase this probability.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>An entropy source may have practical value at another layer: independently initializing workers, recovering after state cloning, or preventing duplicated work. But eliminating duplicates by replacing a generator does not establish a unique role for QRNG. Correct persistent partitioning, unique worker identifiers, and high-quality classical state refresh can remedy the same defect. A comparison must change the entropy source itself, not simultaneously repair the scheduler only in the quantum variant.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>For this reason, token-refresh metrics, initial-state diversity, and actual header coverage must be distinguished. Every worker may receive a new but identical token and continue duplicating work. Conversely, a repeated nonce with a different Merkle root may belong to an entirely new header. The measurement target is the union of actually checked serialized headers, accounting for template lifetimes, not the number of task labels issued.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>A network entropy service adds its own trust model: source provenance and health, entropy extraction, mixing with OS output, fallback modes, availability, and transport authentication. A successful API request does not certify quantum provenance, secrecy from the operator, or min-entropy. For secret seed material, these are separate material requirements. <a href="https://cryptodeeptech.ru/quantum-mining-reckoning/#research-qrng">The fifth section</a> examines QRNG specifically as a component of randomness infrastructure, not as an ASIC replacement or evidence of faster mining.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">Research Agenda and Verification Criteria</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#research-agenda-and-verification-criteria"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The general hypothesis to test is formulated at the task level: can a particular quantum or hybrid system find valid solutions more cheaply than a comparable classical implementation under identical correctness, time, and success-probability requirements? Answering requires a consistent candidate domain and threshold, a functionally validated oracle, a complete resource model, accounting for interrupted attempts, and measurement of energy consumption within declared system boundaries. A negative result—such as unacceptable depth or loss of useful amplification due to noise—is as informative as a positive one.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The scientific value of this combined treatment lies in separating levels of evidence. An arithmetic audit checks dimensions and normalization; a simulation checks the behavior of a chosen model; a logical circuit establishes implementability within a specified operation set; a hardware experiment characterizes a particular device; and an economic model evaluates adoption consequences under its own assumptions. No level should silently substitute for another. This discipline makes it possible to discuss the long-term resilience of proof of work without experimentally unsupported promises or unjustified claims that quantum advantage is impossible in principle.</p>
<!-- /wp:paragraph -->

<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->

<!-- wp:image {"linkDestination":"custom"} -->
<figure class="wp-block-image"><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/Quantum_Bitcoin_Mining_files/image-37-1024x571.png" target="_blank" rel="noopener"><img src="https://github.com/demining/Quantum-Bitcoin-Mining/raw/main/Quantum_Bitcoin_Mining_files/image-37-1024x571.png" alt="Quantum Bitcoin Mining: From NISQ Promises and Reversible SHA-256 to Hybrid Search, Block Economics, and Quantum Sources of Entropy"/></a></figure>
<!-- /wp:image -->

<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->

<!-- wp:heading -->
<h2 class="wp-block-heading"><a href="https://keyhunters.ru/quantum-nisq-miners-and-proof-of-work-energy-the-promise-of-a-swedish-sized-savings-and-testing-its-limits/">1. Quantum NISQ Miners and Proof-of-Work Energy Consumption: The Promise of Sweden-Scale Savings and Its Limits</a></h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#1-quantum-nisq-miners-and-proof-of-work-energy-consumption-the-promise-of-sweden-scale-savings-and-its-limits"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><strong><a href="https://github.com/demining/CryptoDeepTools/tree/main/54QuantumMiningReckoning/quantum_pow_research_guide">quantum_pow_research_guide</a></strong> – <em>Potential Energy Savings from Quantum NISQ Miners and Their Limits.</em></p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">Quantum PoW Energy Claims: A Critical Audit and Reproducible Simulation</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#quantum-pow-energy-claims-a-critical-audit-and-reproducible-simulation"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>This is a numerical audit and a small classical simulation of a quantum circuit. It is not a Bitcoin miner, an author-provided reproduction, a quantum SHA-256 implementation, or an experimental demonstration of energy advantage.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">1. Main Finding and Repository Selection</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#1-main-finding-and-repository-selection"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The supplied article correctly calls the proposed savings a forecast, but understates the problems in the underlying model. The original paper contains dimensional errors in the classical energy baseline, incomplete oracle accounting, inconsistent tables, and no quantum-implementation measurements. Consequently, neither the claimed energy advantage nor NISQ suitability has been established. <a href="https://arxiv.org/html/2306.03321v1">Kearney and Perez-Delgado, 2023, v1 [web:22]</a>.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Selected repository: <a href="https://github.com/quantumset/qiskit-aer">Qiskit Aer repository [web:9]</a>. Aer supports ideal and noisy circuit simulation. It is suitable for testing amplitude amplification and noise effects, but is not a quantum-mining package. The paper under review does not identify an author-maintained repository. The two scripts below are original companion code, not code from the paper. The service mentioned in the article, <a href="https://keyhunters.ru/app/pq-evidence-app/">PQ Evidence</a>, is a cryptographic-inventory product for reproducing its results.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">2. Scope of the Evidence</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#2-scope-of-the-evidence"></a></p>
<!-- /wp:paragraph -->

<!-- wp:list -->
<ul class="wp-block-list"><!-- wp:list-item -->
<li>Primary subject: arXiv:2306.03321v1, dated June 6, 2023. This guide audits that version specifically; it does not establish whether later versions or publications have corrected its shortcomings.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>The figures of 126.7 TWh/year and 201 million TH/s are historical inputs from that paper, not verified network estimates for November 2026.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>The retrieved University of Cambridge page describes the model and moving averages, but the extracted text did not contain a current numerical estimate. <a href="https://ccaf.io/cbnsi/cbeci">Cambridge CBECI index [web:23]</a>.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>The paper’s comparison with Sweden refers to 2020. Electricity consumption and total energy consumption are not interchangeable. A country comparison provides context, not proof of feasibility.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>NIST standards for post-quantum signatures and key establishment address a different problem; installing a PQC library does not reproduce Grover-based PoW mining. <a href="https://csrc.nist.gov/news/2024/postquantum-cryptography-fips-approved">NIST standards announcement [web:26]</a>.</li>
<!-- /wp:list-item --></ul>
<!-- /wp:list -->

<!-- wp:heading -->
<h2 class="wp-block-heading">3. Numerical Audit: Correct the Baseline First</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#3-numerical-audit-correct-the-baseline-first"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>All calculations in this section use the paper’s historical inputs, not current mining data. They are independent arithmetic calculations, not new hardware measurements. The quoted inputs and conflicting tables appear in <a href="https://arxiv.org/html/2306.03321v1">Kearney and Perez-Delgado, 2023, v1 [web:22]</a>.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">3.1 Power Is Not Energy</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#31-power-is-not-energy"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>For the stated 3.010 kW device, energy over a 600-second interblock interval is 3010 W × 600 s = 1,806,000 J (0.501667 kWh). The paper converts 3.010 kW into “502 W/block” and then uses 502 J. This is dimensionally incorrect and understates interval energy by approximately a factor of 3,598. Another stated baseline, 2,258.69 J, is about 800 times below the energy for the same interval.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">3.2 Annual Network Energy Does Not Yield 3.2267 GJ/Block</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#32-annual-network-energy-does-not-yield-32267-gjblock"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>With 365 days per year and an expected 600-second interblock interval, 126.7 TWh/year corresponds to 52,560 expected blocks per year and approximately 8.67808 × 10<sup>12</sup> J per network block. This is about 2,689 times the paper’s 3.2267 × 10<sup>9</sup> J. Allocating the former in proportion to 140 TH/s out of 201 million TH/s gives approximately 6.04444 MJ per interval per device-equivalent. This allocates average network energy; it is not a measurement of a particular ASIC. Do not average it with the manufacturer-based 1.806 MJ calculation: they rely on different assumptions.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">3.3 “Per Block” Is Ambiguous</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#33-per-block-is-ambiguous"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The hashrate share is 6.96517 × 10<sup>−7</sup>, or approximately 0.00006965%. In a fixed-threshold Poisson approximation, this is the approximate probability of finding a block in one 600-second window, not the probability per hash. A miner also consumes energy during the many intervals in which nothing is found. At the stated historical share, expected solo-mining energy per successfully discovered block is approximately 1.806 MJ / share = 2.5929 × 10<sup>12</sup> J, assuming unchanged difficulty and performance.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>For repeated trials with constant energy e and independent success probability p, expected energy to success is e/p. Reaching probability q requires ceil[ln(1−q)/ln(1−p)] trials. This model is useful in the laboratory; real mining must additionally account for competing block arrivals and wasted interrupted work.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">3.4 Other Arithmetic Inconsistencies</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#34-other-arithmetic-inconsistencies"></a></p>
<!-- /wp:paragraph -->

<!-- wp:list -->
<ul class="wp-block-list"><!-- wp:list-item -->
<li>8588 × 0.625 = 5367.5 erased-bit equivalents per hash. At 140 TH/s for 600 seconds, the inputs give 4.5087 × 10<sup>20</sup>, not 4.72 × 10<sup>20</sup>. At 293.15 K, the corresponding expression is approximately 1.26488 J. The logical-erasure model itself remains an assumption.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>1.4336 × 10<sup>−18</sup> J × 1706 = 2.44572 × 10<sup>−15</sup> J, not the 1.43 × 10<sup>−15</sup> in Table I.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>In the original Table II, the one-level threshold is listed as 6.02 × 10<sup>12</sup>, not 6 × 10<sup>21</sup>. The exponent correction claimed in the supplied article therefore does not match the retrieved primary table.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Table II uses 2.5 × 10<sup>−10</sup> J for one level, inconsistent with 3.75 × 10<sup>−10</sup> in Table I. Dividing 2258.69 J by 2.5 × 10<sup>−10</sup> gives 9.03476 × 10<sup>12</sup>, not the printed 6.02 × 10<sup>12</sup>. Using 3.7497 × 10<sup>−10</sup> gives approximately 6.024 × 10<sup>12</sup>.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>The two-level threshold of about 5.02 × 10<sup>11</sup> is an absolute multiplier relative to the stated quantum minimum. It is not a factor indicating how much worse the quantum hardware multiplier can be than the classical one: dividing by 1706 gives approximately 2.94 × 10<sup>8</sup>.</li>
<!-- /wp:list-item --></ul>
<!-- /wp:list -->

<!-- wp:paragraph -->
<p>Correcting only the classical baseline can increase the nominal ratio. This does not validate the quantum forecast: the oracle, success normalization, runtime, and quantum energy model must be corrected independently.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">4. Algorithmic and Physical Analysis</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#4-algorithmic-and-physical-analysis"></a></p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">4.1 Search Inputs Are Not Hash Outputs</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#41-search-inputs-are-not-hash-outputs"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>For an ideal uniform 256-bit hash and acceptance condition H ≤ T, a single candidate’s success probability is p = (T+1)/2<sup>256</sup>. For an explicitly defined domain of N candidate headers, the expected number of marked elements is Np; the actual count M is an integer and may be zero. A 32-bit nonce is not a freely variable 256-bit input register. Header variations and coinbase extranonce changes must be implemented consistently, including any changes to Merkle-root construction.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The threshold expression 2<sup>256</sup> − D·2<sup>32</sup> in the appendix is inconsistent with the inverse dependence on difficulty used in the main text. A realistic implementation must decode the actual target and double-hash the exact serialized Bitcoin header using SHA-256, rather than identify an arbitrary output value with a realizable input. These inconsistencies are visible in <a href="https://arxiv.org/html/2306.03321v1">Kearney and Perez-Delgado, 2023, v1 [web:22]</a>.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">4.2 Grover Iteration Accounting Must Include the Oracle</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#42-grover-iteration-accounting-must-include-the-oracle"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>For a known marked fraction p, ideal amplitude amplification gives P(r) = sin²[(2r+1) asin(√p)]. For small p, a near-optimal iteration count for high success probability is approximately π/(4√p). The article’s √(N/M) is an asymptotic query estimate, not an exact runtime. Comparison at a low per-window success probability requires an explicit iteration and restart policy.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>A genuine phase oracle must reversibly compute SHA-256d, compare the result with the target, apply a phase, and uncompute temporary data. Hash logic, ancillas, the comparator, diffusion, connectivity, synthesis, and operation scheduling all matter. The appendix’s 1,280 operations do not constitute a decomposition of such an oracle. An oracle query cannot be priced as one physical gate. The 512-qubit claim is not an independently verified circuit-resource estimate.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">4.3 Low Success Probability Does Not Make a Deep Circuit NISQ-Compatible</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#43-low-success-probability-does-not-make-a-deep-circuit-nisq-compatible"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Mining permits correct attempts that fail to find a block. This differs from uncontrolled computational errors that destroy interference. In the small-r regime, ideal P(r) is approximately (2r+1)²p; a small-r restart policy may severely limit amplification. A convincing advantage requires useful success rates per second and per joule, including preparation, noise, readout, reset, and verification—not merely nonzero success probability.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Reducing the nonce to 8–16 bits does not automatically make the complete SHA-256 oracle shallow or narrow. A precomputed table of valid inputs can demonstrate Grover amplification, but classical preprocessing has already solved that finite search. Such a demonstration does not establish faster hashing.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">4.4 Landauer’s Limit Does Not Predict Wall-Plug Energy Consumption</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#44-landauers-limit-does-not-predict-wall-plug-energy-consumption"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>k<sub>B</sub>T ln 2 bounds the heat cost of resetting one unknown equiprobable classical bit in the ideal thermodynamic limit. Measurement, entropy creation, and subsequent reset are different processes; a fixed count of measured qubits does not automatically equal the entropy actually erased. Unitary reversibility does not imply zero energy consumption by physical gates. Gate control, finite-time operation, cooling, classical processing, and retries may dominate the cost.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Classical computation can, in principle, also be reversible, so contrasting “reversible quantum” with “irreversible classical” computation is not itself a theorem establishing an intrinsic quantum energy advantage. Applying an ASIC overhead factor to a quantum reset limit is an unverified engineering assumption, not a forecast with controlled uncertainty.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">4.5 Error-Correction Cost Cannot Be Specified by the Number of Levels Alone</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#45-error-correction-cost-cannot-be-specified-by-the-number-of-levels-alone"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The nine-qubit Shor code and its concatenation require encoded gates, syndrome extraction, ancilla preparation, error-propagation analysis, decoder operation, scheduling, and a physical noise model. A universal error threshold does not follow from code distance or “two levels.” The paper’s stated tolerable physical error of 0.1 is not established for a complete fault-tolerant SHA-256 mining circuit. Shor error correction is also distinct from Shor’s factoring and discrete-logarithm algorithm.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">4.6 Network Energy Cannot Be Obtained by Simply Reducing Hardware Costs</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#46-network-energy-cannot-be-obtained-by-simply-reducing-hardware-costs"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The 126.7 TWh claim effectively assumes almost complete hardware replacement and negligible replacement-device consumption at a fixed volume of work. Difficulty adjustment, new entrants, capital expenditure, equipment availability, and changing revenues may alter the equilibrium. Individual-device efficiency therefore does not establish a fixed annual network saving. Signature compromise and private-key recovery are separate research questions; neither script performs them.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">5. Reproduction Architecture and Requirements</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#5-reproduction-architecture-and-requirements"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Use Python 3.11 or newer, a fresh virtual environment, a CPU, and Internet access to install packages. The default demonstration uses four qubits and 8,192 shots for each of 21 parameter combinations; no GPU, cloud quantum account, wallet, or paid API is required. Aer supports noise simulation, and its documented installation uses pip. <a href="https://github.com/quantumset/qiskit-aer">Qiskit Aer repository [web:9]</a>; <a href="https://qiskit.github.io/qiskit-aer/getting_started.html">Aer installation documentation [web:10]</a>.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>This guide pins qiskit 2.6.2 and qiskit-aer 0.18.2 based on the retrieved compatibility information. <a href="https://qiskit.github.io/ecosystem/pypi/qiskit-aer/">Aer compatibility information [web:12]</a>. Package and platform-wheel availability must still be checked on your machine. Save pip freeze and the source commit. A version tag does not replace an independently verified cryptographic supply-chain audit.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The recommended commands install compiled release wheels and clone the corresponding sources for inspection. They do not imply that the executed binary was built from that clone. A separate option for an actual source build appears below.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading"><a href="https://colab.research.google.com/drive/1yUN16GCo4Oy_slkGaTu6DKm8oUyxOuj9?usp=sharing">6. Installation and Execution in Google Colab</a></h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#6-installation-and-execution-in-google-colab"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><strong>Google Colab Notebook:</strong> <a href="https://colab.research.google.com/drive/1yUN16GCo4Oy_slkGaTu6DKm8oUyxOuj9?usp=sharing">https://colab.research.google.com/drive/1yUN16GCo4Oy_slkGaTu6DKm8oUyxOuj9?usp=sharing</a></p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code># Cell 1: use a fresh CPU runtime, Python &gt;=3.11
%pip install "qiskit==2.6.2" "qiskit-aer==0.18.2"
# If Qiskit was already imported before changing packages, restart the runtime.

# Cell 2: source checkout for inspection; execution uses the installed wheels
!git clone --branch 0.18.2 --depth 1 https://github.com/Qiskit/qiskit-aer.git /content/aer-source
!git -C /content/aer-source rev-parse HEAD
!python -m pip check
!python -m pip freeze &gt; /content/requirements-resolved.txt</code></pre>
<!-- /wp:code -->

<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->

<!-- wp:image {"linkDestination":"custom"} -->
<figure class="wp-block-image"><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/Quantum_Bitcoin_Mining_files/image-18-1024x502.png" target="_blank" rel="noopener"><img src="https://github.com/demining/Quantum-Bitcoin-Mining/raw/main/Quantum_Bitcoin_Mining_files/image-18-1024x502.png" alt="Quantum Bitcoin Mining: From NISQ Promises and Reversible SHA-256 to Hybrid Search, Block Economics, and Quantum Sources of Entropy"/></a></figure>
<!-- /wp:image -->

<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->

<!-- wp:code -->
<pre class="wp-block-code"><code># Cell 3: upload the two scripts saved using the buttons in this guide
from google.colab import files
uploaded = files.upload()
assert "audit.py" in uploaded and "grover_demo.py" in uploaded</code></pre>
<!-- /wp:code -->

<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->

<!-- wp:image {"linkDestination":"custom"} -->
<figure class="wp-block-image"><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/Quantum_Bitcoin_Mining_files/image-19-1024x502.png" target="_blank" rel="noopener"><img src="https://github.com/demining/Quantum-Bitcoin-Mining/raw/main/Quantum_Bitcoin_Mining_files/image-19-1024x502.png" alt="Quantum Bitcoin Mining: From NISQ Promises and Reversible SHA-256 to Hybrid Search, Block Economics, and Quantum Sources of Entropy"/></a></figure>
<!-- /wp:image -->

<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->

<!-- wp:paragraph -->
<p># Cell 4<br>!python audit.py<br>!python grover_demo.py –qubits 4 –shots 8192<br></p>
<!-- /wp:paragraph -->

<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->

<!-- wp:image {"linkDestination":"custom"} -->
<figure class="wp-block-image"><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/Quantum_Bitcoin_Mining_files/image-20-1024x500.png" target="_blank" rel="noopener"><img src="https://github.com/demining/Quantum-Bitcoin-Mining/raw/main/Quantum_Bitcoin_Mining_files/image-20-1024x500.png" alt="Quantum Bitcoin Mining: From NISQ Promises and Reversible SHA-256 to Hybrid Search, Block Economics, and Quantum Sources of Entropy"/></a></figure>
<!-- /wp:image -->

<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->

<!-- wp:code -->
<pre class="wp-block-code"><code># Cell 5: save outputs before the temporary Colab session expires
import shutil
from google.colab import files
shutil.make_archive("quantum-pow-results", "zip", "results")
files.download("quantum-pow-results.zip")
files.download("requirements-resolved.txt")</code></pre>
<!-- /wp:code -->

<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->

<!-- wp:image {"linkDestination":"custom"} -->
<figure class="wp-block-image"><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/Quantum_Bitcoin_Mining_files/image-21-1024x488.png" target="_blank" rel="noopener"><img src="https://github.com/demining/Quantum-Bitcoin-Mining/raw/main/Quantum_Bitcoin_Mining_files/image-21-1024x488.png" alt="Quantum Bitcoin Mining: From NISQ Promises and Reversible SHA-256 to Hybrid Search, Block Economics, and Quantum Sources of Entropy"/></a></figure>
<!-- /wp:image -->

<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->

<!-- wp:image {"linkDestination":"custom"} -->
<figure class="wp-block-image"><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/Quantum_Bitcoin_Mining_files/image-22-1024x502.png" target="_blank" rel="noopener"><img src="https://github.com/demining/Quantum-Bitcoin-Mining/raw/main/Quantum_Bitcoin_Mining_files/image-22-1024x502.png" alt="Quantum Bitcoin Mining: From NISQ Promises and Reversible SHA-256 to Hybrid Search, Block Economics, and Quantum Sources of Entropy"/></a></figure>
<!-- /wp:image -->

<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->

<!-- wp:heading -->
<h2 class="wp-block-heading">7. Optional: Running an Aer Build from a GitHub Repository Checkout</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#7-optional-running-an-aer-build-from-a-github-repository-checkout"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Use this option instead of installing a wheel if you specifically need a repository build. Building from source requires a C++ toolchain and may require additional platform dependencies; it is optional for this experiment. On failure, consult the build documentation rather than silently mix results from source and wheel builds. <a href="https://qiskit.github.io/qiskit-aer/getting_started.html">Aer installation documentation [web:10]</a>.</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code># Ubuntu/WSL prerequisites
sudo apt install -y build-essential cmake ninja-build python3-dev libopenblas-dev
# macOS alternative: xcode-select --install ; brew install cmake ninja
# From the existing, activated project environment:
python -m pip install "qiskit==2.6.2" cmake ninja
python -m pip uninstall -y qiskit-aer
python -m pip install ./vendor/qiskit-aer
python -m pip check
python -m pip freeze &gt; requirements-source-resolved.txt
python grover_demo.py --qubits 4 --shots 8192</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>A missing wheel for an old Python version or platform is not evidence against the algorithm. Use a supported interpreter and architecture, or follow the source-build instructions. Avoid outdated examples using qiskit.execute, qiskit.Aer, and IBMQ: the companion code uses qiskit_aer.AerSimulator directly. The CPU option avoids CUDA-version and GPU-package complications.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">8. Companion Programs</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#8-companion-programs"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Save both programs in the project directory before running the commands. The buttons below work locally and require no external scripts. These are new companion programs supplied with the guide.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading"><a href="https://github.com/demining/CryptoDeepTools/blob/main/54QuantumMiningReckoning/quantum_pow_research_guide/audit.py">audit.py</a></h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#auditpy"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Save <a href="https://github.com/demining/CryptoDeepTools/blob/main/54QuantumMiningReckoning/quantum_pow_research_guide/audit.py">audit.py</a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Full source code:</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>import csv
import json
import math
from pathlib import Path

out = Path("results")
out.mkdir(exist_ok=True)
seconds = 600
power_w = 3010
hashrate = 140e12
network_hashrate = 201e18
share = hashrate / network_hashrate
annual_j = 126.7 * 1e12 * 3600
blocks_year = 365 * 24 * 3600 / seconds
energy_window = power_w * seconds
p_window = -math.expm1(-share)
report = {
    "asic_energy_per_600s_J": energy_window,
    "paper_502_J_understatement_factor": energy_window / 502,
    "paper_2258_69_J_understatement_factor": energy_window / 2258.69,
    "historical_hashrate_share": share,
    "approx_probability_per_600s": p_window,
    "expected_solo_energy_per_success_J": energy_window / share,
    "126_7_TWh_network_energy_per_block_J": annual_j / blocks_year,
    "paper_network_energy_3_2267_GJ_understatement_factor": annual_j / blocks_year / 3.2267e9,
    "network_energy_allocated_to_140THs_per_600s_J": annual_j / blocks_year * share,
    "nand_erasures_per_hash_from_inputs": 8588 * 0.625,
    "erased_bits_per_600s_from_inputs": 8588 * 0.625 * hashrate * seconds,
    "landauer_J_at_293_15K_from_inputs": 1.380649e-23 * 293.15 * math.log(2) * 8588 * 0.625 * hashrate * seconds,
    "paper_512bit_energy_implied_temperature_K": 1.4336e-18 / (512 * 1.380649e-23 * math.log(2)),
    "paper_one_layer_Table2_break_even_using_2_5e_10": 2258.69 / 2.5e-10,
}
rows = &#91;]
for name, minimum in &#91;("NISQ", 1.4336e-18), ("one_layer", 3.7497e-10), ("two_layers", 4.4996e-9)]:
    rows.append({"architecture": name, "quoted_minimum_J": minimum,
                 "quoted_minimum_times_1706_J": minimum * 1706,
                 "paper_baseline_divided_by_prediction": 2258.69 / (minimum * 1706),
                 "paper_baseline_absolute_break_even_multiplier": 2258.69 / minimum})
with (out / "paper_arithmetic.csv").open("w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=list(rows&#91;0]))
    writer.writeheader()
    writer.writerows(rows)
(out / "audit.json").write_text(json.dumps(report, indent=2))
print(json.dumps(report, indent=2))
print("Arithmetic audit only; no physical energy advantage has been measured.")
</code></pre>
<!-- /wp:code -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading"><a href="https://github.com/demining/CryptoDeepTools/blob/main/54QuantumMiningReckoning/quantum_pow_research_guide/grover_demo.py">grover_demo.py</a></h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#grover_demopy"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Save <a href="https://github.com/demining/CryptoDeepTools/blob/main/54QuantumMiningReckoning/quantum_pow_research_guide/grover_demo.py"><strong>grover_demo.py</strong></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Full source code</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>import argparse
import csv
import json
import math
from pathlib import Path
from importlib.metadata import version
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, depolarizing_error

parser = argparse.ArgumentParser()
parser.add_argument("--qubits", type=int, default=4)
parser.add_argument("--shots", type=int, default=8192)
args = parser.parse_args()
if not 2 &lt;= args.qubits &lt;= 8 or args.shots &lt; 1:
    parser.error("Use 2..8 qubits and a positive shot count")
n = args.qubits
marked = 5 % (2**n)

def phase_zero(qc):
    qc.h(n - 1)
    qc.mcx(list(range(n - 1)), n - 1)
    qc.h(n - 1)

def oracle(qc):
    zeros = &#91;i for i in range(n) if not ((marked &gt;&gt; i) &amp; 1)]
    for i in zeros:
        qc.x(i)
    phase_zero(qc)
    for i in zeros:
        qc.x(i)

def diffuser(qc):
    qc.h(range(n))
    qc.x(range(n))
    phase_zero(qc)
    qc.x(range(n))
    qc.h(range(n))

out = Path("results")
out.mkdir(exist_ok=True)
rows = &#91;]
counts_log = {}
for noise_strength in &#91;0.0, 0.001, 0.01]:
    noise = NoiseModel()
    noise.add_all_qubit_quantum_error(depolarizing_error(noise_strength, 1), &#91;"u"])
    noise.add_all_qubit_quantum_error(depolarizing_error(noise_strength, 2), &#91;"cx"])
    sim = AerSimulator(method="density_matrix", noise_model=noise)
    for iterations in range(7):
        qc = QuantumCircuit(n)
        qc.h(range(n))
        for _ in range(iterations):
            oracle(qc)
            diffuser(qc)
        qc.measure_all()
        compiled = transpile(qc, sim, basis_gates=&#91;"u", "cx"], optimization_level=0, seed_transpiler=17)
        counts = sim.run(compiled, shots=args.shots, seed_simulator=17).result().get_counts()
        key = format(marked, f"0{n}b")
        successes = counts.get(key, 0)
        p = successes / args.shots
        z = 1.96
        denom = 1 + z*z/args.shots
        center = (p + z*z/(2*args.shots))/denom
        half = z*math.sqrt(p*(1-p)/args.shots + z*z/(4*args.shots**2))/denom
        ideal = math.sin((2*iterations+1)*math.asin(1/math.sqrt(2**n)))**2
        rows.append(dict(qubits=n, marked=key, noise=noise_strength, iterations=iterations,
                         ideal_probability=ideal, observed_probability=p,
                         wilson95_low=center-half, wilson95_high=center+half,
                         transpiled_depth=compiled.depth(),
                         cx_count=compiled.count_ops().get("cx", 0), shots=args.shots))
        counts_log&#91;f"{noise_strength}:{iterations}"] = dict(counts)
with (out/"grover.csv").open("w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=list(rows&#91;0]))
    writer.writeheader()
    writer.writerows(rows)
(out/"counts.json").write_text(json.dumps(counts_log, indent=2))
(out/"versions.json").write_text(json.dumps({k: version(k) for k in &#91;"qiskit", "qiskit-aer"]}, indent=2))
for row in rows:
    print(row)
print("Toy marked-state oracle only: no SHA-256 circuit, Bitcoin mining, or hardware energy measurement.")
</code></pre>
<!-- /wp:code -->

<!-- wp:heading -->
<h2 class="wp-block-heading">9. Expected Final Output</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#9-expected-final-output"></a></p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">Arithmetic Audit</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#arithmetic-audit"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Running audit.py creates results/audit.json and results/paper_arithmetic.csv. The JSON exposes dimensional and baseline inconsistencies. The CSV intentionally reproduces ratios using the stated quantum minima and the paper’s 2258.69 J baseline; its entries are labeled as paper arithmetic, not corrected hardware forecasts.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">Grover Experiment</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#grover-experiment"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Running grover_demo.py creates results/grover.csv, results/counts.json, and results/versions.json. There is exactly one marked basis state—0101 for the default four qubits. This is an explicitly specified phase oracle: not SHA-256, not a Bitcoin preimage oracle, and not a block template.</p>
<!-- /wp:paragraph -->

<!-- wp:table -->
<figure class="wp-block-table"><table class="has-fixed-layout"><thead><tr><th>Iteration count r</th><th>Default ideal marked-state probability</th></tr></thead><tbody><tr><td>0</td><td>0.062500000</td></tr><tr><td>1</td><td>0.472656250</td></tr><tr><td>2</td><td>0.908447266</td></tr><tr><td>3</td><td>0.961318970</td></tr><tr><td>4</td><td>0.581704140</td></tr><tr><td>5</td><td>0.125491679</td></tr><tr><td>6</td><td>0.020380769</td></tr></tbody></table></figure>
<!-- /wp:table -->

<!-- wp:paragraph -->
<p>Thus, zero iterations gives 6.25%, and three ideal iterations give approximately 96.13%. Sampled ideal-model results should be close to the formula but need not match exactly. The reported Wilson intervals describe only finite-shot uncertainty. Depolarizing noise is applied after decomposed u and cx gates with parameters 0.001 and 0.01; this is a synthetic model, not a physical-device calibration. Gate synthesis changes depth and therefore the noisy result. Noise generally degrades amplification, but strict monotonicity should not be expected at every point of the oscillation.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The success curve also declines beyond the optimum: more Grover iterations are not always better. Circuit export records depth and CX count after transpilation. Fixed random seeds aid repeatability, but do not guarantee bit-for-bit agreement across library versions and platforms. No timing metric is called quantum execution time, and no simulated operation is assigned invented wall-plug joules.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The outcome is a verifiable arithmetic correction and evidence that a small ideal or noisy Grover circuit behaves as expected in the chosen model. It does not validate the paper’s 512-qubit architecture, the 1,280-gate claim, Shor-code overhead, the 10⁶ energy hypothesis, mining profitability, or annual savings. No real Bitcoin block, reward, or recovered private key is produced.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">10. An Experiment That Actually Distinguishes the Hypotheses</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#10-an-experiment-that-actually-distinguishes-the-hypotheses"></a></p>
<!-- /wp:paragraph -->

<!-- wp:list {"ordered":true} -->
<ol class="wp-block-list"><!-- wp:list-item -->
<li>Define a common task: identical candidate-header domain, serialization, SHA-256d target, correctness verification, success probability, and deadline for both implementations.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Construct a reversible oracle and validate it against independent classical test vectors. Publish all ancillas, uncomputation, logical gate counts, decomposition, and device mapping.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Measure per-attempt success probability, attempt duration including reset and verification, and a statistically justified uncertainty interval. Optimize the restart strategy while accounting for competing block arrivals.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Measure total wall-plug power within declared system boundaries. Report idle and incremental consumption separately, and transparently allocate shared cooling and control infrastructure.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Compare total joules per expected correct success under an identical workload; then compare winning probabilities over identical time periods. An ASIC comparison is appropriate only for the same hashing workload, not an arbitrary toy predicate.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Treat equipment-manufacturing energy as a separately documented life-cycle analysis, not an unmeasured addition to operational energy. Publish allocation and amortization assumptions.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Only after obtaining a device-level result should you model difficulty adjustment, adoption, miner revenues, and rebound effects to estimate network energy consumption.</li>
<!-- /wp:list-item --></ol>
<!-- /wp:list -->

<!-- wp:paragraph -->
<p>A testable near-term result may be negative: the oracle may be too deep, noise may eliminate useful amplification, or control may dominate energy consumption. Such results are more informative than a large ratio derived from a thermodynamic lower bound.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">11. Verification and Reproducibility Status</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#11-verification-and-reproducibility-status"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The standard-library arithmetic audit was executed while preparing this guide; its JSON/CSV results are supplied separately. Both programs passed Python syntax parsing. Qiskit Aer is not installed in the isolated preparation environment, so the companion Grover program was not executed here. Ideal probabilities were calculated independently using Grover’s formula. Installation commands were checked against the retrieved repository documentation, but were not executed on Linux, macOS, WSL, or Colab. No physical quantum hardware or power measurement was used. Do not cite expected simulation outputs as an observed experiment.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The guide is self-contained: code, commands, interpretation, and inline source links are included. Network access is needed only to install packages, clone external code, or follow a source link.</p>
<!-- /wp:paragraph -->

<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->

<!-- wp:image {"linkDestination":"custom"} -->
<figure class="wp-block-image"><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/Quantum_Bitcoin_Mining_files/image-38.png" target="_blank" rel="noopener"><img src="https://github.com/demining/Quantum-Bitcoin-Mining/raw/main/Quantum_Bitcoin_Mining_files/image-38.png" alt="Quantum Bitcoin Mining: From NISQ Promises and Reversible SHA-256 to Hybrid Search, Block Economics, and Quantum Sources of Entropy"/></a></figure>
<!-- /wp:image -->

<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->

<!-- wp:heading -->
<h2 class="wp-block-heading"><a href="https://keyhunters.ru/quantum-sha-256-mining-where-the-demo-ends-and-the-energy-promise-begins/">2. Quantum SHA-256 Mining: Where Demonstration Ends and the Promise of Energy Advantage Begins</a></h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#2-quantum-sha-256-mining-where-demonstration-ends-and-the-promise-of-energy-advantage-begins"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><strong><a href="https://github.com/demining/CryptoDeepTools/tree/main/54QuantumMiningReckoning/quantum_sha256_research_guide">quantum_sha256_research_guide</a></strong> – <em>Quantum SHA-256 Implementation: Where Demonstration Ends and the Energy Promise Begins.</em></p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">Quantum SHA-256: Evidence Review and Reproducible Execution Guide</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#quantum-sha-256-evidence-review-and-reproducible-execution-guide"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Recommended repository: <a href="https://github.com/quantumset/qSHA256">icedmoca/qSHA256</a>. This is a research tool for circuit construction and logical-resource estimation, not a quantum Bitcoin miner. The repository states that it has never been run on quantum hardware. The instructions below were checked against the source materials but have not been tested in practice by the report’s author.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">1. Main Finding and Scope</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#1-main-finding-and-scope"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Your main conclusion is justified: the paper by Orun and Kuruoglu does not demonstrate reduced end-to-end mining energy costs. Its results explicitly state that the circuit is limited to initial portions of the process; Table III compares annual energy-consumption figures from external sources, not measured energy for a complete SHA-256 mining experiment. [1]</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>This independent tool is particularly well suited to your proposed next step: construct a reversible 64-round compression circuit, validate basis-state outputs, and count logical resources. Its README supports the advertised functionality, but does not constitute independent verification of every claim. [2]</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">2. What the Paper Actually Establishes</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#2-what-the-paper-actually-establishes"></a></p>
<!-- /wp:paragraph -->

<!-- wp:table -->
<figure class="wp-block-table"><table class="has-fixed-layout"><tbody><tr><th>Claim</th><th>Evidence and Interpretation</th></tr><tr><td>Quantum-Gate XOR</td><td>CNOT maps |a,b&gt; to |a,b XOR a&gt;. The paper demonstrates X/CNOT fragments, including an eight-bit fragment and a small hardware example. This is not a complete SHA-256 round. [1]</td></tr><tr><td>5,000-Qubit Simulation</td><td>Table II lists a stabilizer/Clifford simulator with a capacity of 5,000 qubits. Figure 6 describes measurements on 24 qubits. Capacity is not the number of qubits actually used and does not establish simulation of an arbitrary 5,000-qubit state vector. [1]</td></tr><tr><td>IBM Melbourne Experiment</td><td>The paper reports a 15-qubit hardware example with 1,022 shots. This guide does not independently reproduce the historical experiment or promise access to that computing platform. [1]</td></tr><tr><td>Reduced Energy Consumption</td><td>No experiment-level wall-plug energy integral, validated hashrate, or comparable ASIC baseline is provided. The conclusion therefore exceeds the measured evidence. [1]</td></tr></tbody></table></figure>
<!-- /wp:table -->

<!-- wp:heading -->
<h2 class="wp-block-heading">3. Technical Structure</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#3-technical-structure"></a></p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">3.1 X and CNOT Alone Cannot Implement SHA-256</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#31-x-and-cnot-alone-cannot-implement-sha-256"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>X and CNOT form affine Boolean maps over GF(2). Composition preserves this property. AND is nonlinear, as is carry generation in modular addition. The claim that all required operations can be implemented through an efficient XOR construction therefore lacks not only an energy benchmark, but a necessary computational component. A reversible construction requires nonlinear primitives, such as Toffoli, with appropriate working registers. The selected repository explicitly provides these primitives and adders. [1][2]</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">3.2 Quantum Hashing Need Not Produce an Indeterminate Digest</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#32-quantum-hashing-need-not-produce-an-indeterminate-digest"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>An ideal reversible Boolean circuit maps a fixed computational-basis input to a fixed output in the same basis. Measuring the output then deterministically yields the correct digest. A hardware histogram does not establish unavoidable intrinsic randomness in SHA-256 computation; noise, preparation, readout, and implementation errors must be distinguished from intentional superposition and Grover sampling. The repository’s exact basis-state simulator illustrates this distinction. Repeated shots do not replace an explicit error model. [1][2]</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">3.3 Correct the Compression Formula</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#33-correct-the-compression-formula"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Do not present H_i = E_m(H_(i-1)) XOR H_(i-1) as the literal SHA-256 update. It is a generalized Davies–Meyer-style construction from the paper. SHA-256 uses 512-bit message blocks, eight 32-bit state words, and 64 rounds; in the final feed-forward, each output word is added to its corresponding input state word modulo 2^32. Distinguish the message-block chaining loop from the 64 rounds of each compression. The repository’s reference SHA-256 implementation and circuit are suitable objects to check against the Secure Hash Standard. [1][2][3]</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">3.4 Rotations Are Not Necessarily Expensive Quantum Operations</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#34-rotations-are-not-necessarily-expensive-quantum-operations"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>A logical rotation can be a relabeling of register wires. XOR-combining rotated views still requires gates, and physical placement may add routing overhead. The repository explicitly uses wire views and assumes all-to-all connectivity for its main depth figures. Do not count every rotation as a mandatory physical SWAP network or assume arbitrary unknown quantum states can simply be copied. [2]</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">3.5 Separate Compression, Complete Hashing, and Bitcoin Mining</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#35-separate-compression-complete-hashing-and-bitcoin-mining"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>One compression call is not arbitrary-length SHA-256, and Bitcoin mining is not a preimage search for a fixed digest. The repository includes a Bitcoin double-SHA-256 application, but its README warns that multiblock hashing is chained classically. Before calling it a coherent mining oracle for an 80-byte header, inspect the actual oracle, variable registers, header padding, digest interpretation, comparator, and uncomputation. The generic qsha256 oracle command is described as a preimage oracle, not automatically as a Bitcoin threshold oracle. [2]</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">3.6 Physical-Qubit Overhead Is Not a Universal Multiplier</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#36-physical-qubit-overhead-is-not-a-universal-multiplier"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The paper’s approximate 200-to-1 ratio is not a universal conversion rule. Physical estimates require a code choice, physical error rate, target logical-failure probability, code distance, connectivity, cycle time, and non-Clifford-state factories. Treat the repository’s optimistic physical estimate as a scenario, not a measured device requirement. [1][2]</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">3.7 Do Not Imply That Lower-Cost Quantum XOR Has Already Been Demonstrated</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#37-do-not-imply-that-lower-cost-quantum-xor-has-already-been-demonstrated"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Logical reversibility does not provide a measured cost in joules. Nothing in this paper establishes that an implemented quantum CNOT consumes less total energy than a classical XOR under identical measurement boundaries. The correct wording is “a possible energy benefit motivates measurements,” not “a quantum gate saves energy.” [1]</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">4. Why This GitHub Repository Is Suitable</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#4-why-this-github-repository-is-suitable"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><a href="https://github.com/quantumset/qSHA256 advertises an editable Python installation, a CLI, tests, basis-state validation against hashlib, a toy Grover run, SAT proof obligations, and logical-resource tables. These local workflows require no cloud credentials, Bitcoin keys, or quantum-service account. It explicitly states that it does not break SHA-256 or outperform hashlib. [2]">https://github.com/quantumset/qSHA256</a> advertises an editable Python installation, a CLI, tests, basis-state validation against hashlib, a toy Grover run, SAT proof obligations, and logical-resource tables. These local workflows require no cloud credentials, Bitcoin keys, or quantum-service account. It explicitly states that it does not break SHA-256 or outperform hashlib. [2]</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>An important distinction: executing a reversible circuit with a thousand wires on one basis-state input permits storing one classical bit per wire. No 2^n complex amplitudes are stored. This enables functional validation, but does not demonstrate a large superposition, physical-hardware operation, or quantum speedup. The toy Grover command is a separate small-amplitude simulation. [2]</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading"><a href="https://colab.research.google.com/drive/1MkLxr-K72eoxsRkHO8jl0_seJbvJPdFt?usp=sharing">5. Installation and Execution in Google Colab</a></h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#5-installation-and-execution-in-google-colab"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><strong>Google Colab Notebook:</strong> <a href="https://colab.research.google.com/drive/1MkLxr-K72eoxsRkHO8jl0_seJbvJPdFt?usp=sharing">https://colab.research.google.com/drive/1MkLxr-K72eoxsRkHO8jl0_seJbvJPdFt?usp=sharing</a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Use three separate cells in a fresh notebook. A notebook kernel is not an ordinary persistent shell: %pip installs packages into its current Python environment, while %%bash executes pipelines as one Bash script. If a checkout already exists, reuse it after checking its commit or start with a fresh runtime rather than blindly deleting work.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">Cell 1: Clone and Install</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#cell-1-clone-and-install"></a></p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code># Colab Python cell. Use a fresh CPU runtime; no GPU is required.
import sys
print(sys.version)
!git clone https://github.com/quantumset/qSHA256.git /content/qSHA256
%cd /content/qSHA256
%pip install -e '.&#91;dev]'</code></pre>
<!-- /wp:code -->

<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->

<!-- wp:image {"linkDestination":"custom"} -->
<figure class="wp-block-image"><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/Quantum_Bitcoin_Mining_files/image-23-1024x503.png" target="_blank" rel="noopener"><img src="https://github.com/demining/Quantum-Bitcoin-Mining/raw/main/Quantum_Bitcoin_Mining_files/image-23-1024x503.png" alt="Quantum Bitcoin Mining: From NISQ Promises and Reversible SHA-256 to Hybrid Search, Block Economics, and Quantum Sources of Entropy"/></a></figure>
<!-- /wp:image -->

<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">Cell 2: Validation and Resource Analysis</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#cell-2-validation-and-resource-analysis"></a></p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>%%bash
set -euo pipefail
cd /content/qSHA256
mkdir -p results
git rev-parse HEAD | tee results/commit.txt
python --version &gt; results/python-version.txt
python -m pip freeze &gt; results/environment.txt
qsha256 --help &gt; results/cli-help.txt
qsha256 validate 2&gt;&amp;1 | tee results/validate.txt
python -m pytest -q 2&gt;&amp;1 | tee results/tests.txt
qsha256 analyze --rounds 64 2&gt;&amp;1 | tee results/analyze-64.txt
qsha256 benchmark 2&gt;&amp;1 | tee results/benchmark.txt
qsha256 oracle 2&gt;&amp;1 | tee results/oracle.txt
qsha256 grover-demo 2&gt;&amp;1 | tee results/grover-toy.txt</code></pre>
<!-- /wp:code -->

<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->

<!-- wp:image {"linkDestination":"custom"} -->
<figure class="wp-block-image"><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/Quantum_Bitcoin_Mining_files/image-24-1024x505.png" target="_blank" rel="noopener"><img src="https://github.com/demining/Quantum-Bitcoin-Mining/raw/main/Quantum_Bitcoin_Mining_files/image-24-1024x505.png" alt="Quantum Bitcoin Mining: From NISQ Promises and Reversible SHA-256 to Hybrid Search, Block Economics, and Quantum Sources of Entropy"/></a></figure>
<!-- /wp:image -->

<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">Cell 3: Save Logs to Your Computer</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#cell-3-save-logs-to-your-computer"></a></p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>import shutil
from google.colab import files
archive = shutil.make_archive('/content/qsha256-results', 'zip',
                              '/content/qSHA256', 'results')
files.download(archive)</code></pre>
<!-- /wp:code -->

<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->

<!-- wp:image {"linkDestination":"custom"} -->
<figure class="wp-block-image"><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/Quantum_Bitcoin_Mining_files/image-25-1024x499.png" target="_blank" rel="noopener"><img src="https://github.com/demining/Quantum-Bitcoin-Mining/raw/main/Quantum_Bitcoin_Mining_files/image-25-1024x499.png" alt="Quantum Bitcoin Mining: From NISQ Promises and Reversible SHA-256 to Hybrid Search, Block Economics, and Quantum Sources of Entropy"/></a></figure>
<!-- /wp:image -->

<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->

<!-- wp:paragraph -->
<p>Additional long-running experiments can be launched in another %%bash cell from /content/qSHA256 using the prove or physical commands in Section 8. Colab sessions are temporary: save the archive before disconnecting. Runtime Python compatibility and dependency resolution have not been confirmed here.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">6. Expected Final Output</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#6-expected-final-output"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>If installation and validation succeed, you will obtain circuit-correctness checks, tests, logical gate and qubit counts, a comparison table, generic preimage-oracle estimates, and a toy Grover-probability experiment. Logs and an environment snapshot support repeatability. These are expected outputs from the README, not results of commands executed for this report. [2]</p>
<!-- /wp:paragraph -->

<!-- wp:table -->
<figure class="wp-block-table"><table class="has-fixed-layout"><tbody><tr><th>Default Forward 64-Round Compression</th><th>README Value</th></tr><tr><td>Logical circuit qubits</td><td>1,057</td></tr><tr><td>Total gates</td><td>200,162</td></tr><tr><td>Toffoli gates</td><td>46,592</td></tr><tr><td>Depth</td><td>97,622</td></tr><tr><td>T gates, specified 7-T Toffoli model</td><td>326,144</td></tr></tbody></table></figure>
<!-- /wp:table -->

<!-- wp:paragraph -->
<p>These values describe the default forward CDKM/rolling/serial circuit, not a physical processor, a complete mining attempt, or a universal lower bound. They vary with architecture, code revision, and compilation model. The README reports 17 of 17 validation checks passing over 6,129 cases and a standard proof run of 58 obligations; counts may vary between checkouts. [2]</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Expected abc digest: <code>ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad</code>. A matching digest is a correctness check, not evidence of quantum speedup. The README’s toy Grover example raises the probability of a predetermined solution from 0.0625 to approximately 0.9613; it does not run Grover against full SHA-256. [2]</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>You will not obtain mined bitcoin, a cracked hash, recovered private keys, hardware energy readings, or a demonstrated energy advantage. No instruction submits paid hardware jobs. [2]</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">7. A Scientifically Grounded Energy Experiment</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#7-a-scientifically-grounded-energy-experiment"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Define the workload before choosing the denominator. For fixed-input validation, report energy per correct digest. For mining, report energy per accepted threshold solution (and the threshold/success probability), the time-to-solution distribution, and total system power. A quantum search iteration is not one independently checked classical hash. The repository distinguishes an oracle from forward computation, so its gate count cannot be inserted directly into ASIC J/hash specifications. [2]</p>
<!-- /wp:paragraph -->

<!-- wp:preformatted -->
<pre class="wp-block-preformatted">E_system = integral over time of P_wall(t) dt
Energy per accepted solution = total E_system / number of accepted solutions
p_classical = (T + 1) / 2^256   [uniform digest; acceptance hash &lt;= T]
Expected classical trials = 1 / p_classical
Ideal Grover iterations scale as O(1 / sqrt(p_classical))</pre>
<!-- /wp:preformatted -->

<!-- wp:paragraph -->
<p>The threshold formula uses a non-strict inequality; for a strict inequality, the numerator is T. These are ideal search-model relations, not a claim about an available machine. Grover requires a coherent predicate oracle, uncomputation, and diffusion; a classical interface that measures intermediate candidates does not automatically preserve the quadratic query advantage. [2]</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>For a probability of 0.99, first define “success.” With independent attempts of success probability s, the probability of success over n attempts is 1-(1-s)^n, so n must be at least ceil(log(0.01)/log(1-s)) for 0&lt;s&lt;1. Recomputing the same losing nonce never turns it into a winning one. Distinguish the probability of a correct digest from that of meeting the target, and report confidence intervals based on actual observations.</p>
<!-- /wp:paragraph -->

<!-- wp:list {"ordered":true} -->
<ol class="wp-block-list"><!-- wp:list-item -->
<li>Fix the header format, nonce/search domain, padding, target, byte order, and permitted classical preprocessing.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Validate complete double hashing and the comparator on known headers and deliberately chosen threshold boundary cases.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Record logical circuit resources separately from physical compilation, routing, error correction, and state-factory costs.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Measure cooling, control, readout, and classical hosts under the same declared allocation policy as for ASICs; include repetitions and verification.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Report success probability, throughput, elapsed time, and restart energy. Label scenario estimates as estimates with sensitivity ranges.</li>
<!-- /wp:list-item --></ol>
<!-- /wp:list -->

<!-- wp:paragraph -->
<p>A falsification criterion should test the proposed system and selected baseline, not mandate a single implementation technology. A complete, reproducibly measured task-level energy advantage could support the claim; this paper’s circuit fragment and annual energy table cannot. Failure of one design does not prove all quantum designs impossible. [1]</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">8. Troubleshooting and Reproducibility Boundaries</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#8-troubleshooting-and-reproducibility-boundaries"></a></p>
<!-- /wp:paragraph -->

<!-- wp:list -->
<ul class="wp-block-list"><!-- wp:list-item -->
<li><code>qsha256: command not found</code>: activate the installation environment and check <code>python -m pip show qsha256</code>. Inspect the installation log for errors.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Python version rejected: check <code>pyproject.toml</code> in the checkout and install a supported interpreter; recreate the environment with it. Do not assume the latest Python version is supported.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Missing development or test dependencies: repeat <code>python -m pip install -e '.[dev]'</code> in the same environment. The SAT dependency may require native platform support; investigate the error rather than interpret a failed proof run as a cryptographic result.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Different counts: compare the commit, architecture, forward versus uncompute/oracle mode, gate decomposition, and connectivity assumptions before declaring a regression.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Reproducing a known run: use the recorded commit with <code>git checkout COMMIT_FROM_RESULTS</code>, then recreate the environment. This guide deliberately does not invent a verified tag or commit.</li>
<!-- /wp:list-item --></ul>
<!-- /wp:list -->

<!-- wp:paragraph -->
<p>Checks performed for this material: examination of the public PDF and repository README; creation and integrity checking of this HTML; independent computation of the reference abc digest using the standard library. Not performed: cloning/executing repository code, builds on four platforms, SAT checks, quantum-hardware operation, or energy measurements. The repository’s full implementation and scientific comparisons have not been audited.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">9. Source Notes</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#9-source-notes"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>[1] <a href="https://www.arxiv.org/pdf/2401.10902.pdf">Orun and Kuruoglu, arXiv:2401.10902, public PDF</a> — the primary source for circuit fragments, shot counts, stabilizer-simulator capacity, and the energy table. The retrieved address was not explicitly version-pinned, so this review does not certify byte-for-byte identity with the named v1 file.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>[2] <a href="https://github.com/quantumset/qSHA256">icedmoca/qSHA256 README and repository page</a> — commands, architecture, claimed results, and limitations. Authors’ claims are not silently presented as independent verification.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>[3] <a href="https://csrc.nist.gov/pubs/fips/180-4/upd1/final">NIST FIPS 180-4 page</a> — an authoritative reference to the standard. Consult the publication for normative algorithm details.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The cited NIST PQC standards concern key establishment and signatures, not mining energy-efficiency certification. The application mentioned, <a href="https://keyhunters.ru/app/pq-evidence-app/">PQ Evidence</a>, currently provides a cryptographic-inventory workspace, not the quantum-mining experiment described in the article.</p>
<!-- /wp:paragraph -->

<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->

<!-- wp:image {"linkDestination":"custom"} -->
<figure class="wp-block-image"><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/Quantum_Bitcoin_Mining_files/image-39.png" target="_blank" rel="noopener"><img src="https://github.com/demining/Quantum-Bitcoin-Mining/raw/main/Quantum_Bitcoin_Mining_files/image-39.png" alt="Quantum Bitcoin Mining: From NISQ Promises and Reversible SHA-256 to Hybrid Search, Block Economics, and Quantum Sources of Entropy"/></a></figure>
<!-- /wp:image -->

<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->

<!-- wp:heading -->
<h2 class="wp-block-heading"><a href="https://keyhunters.ru/hybrid-quantum-classical-search-the-price-of-hash-and-bitcoin-security-in-a-world-where-quantum-queries-are-not-yet-free/">3. Hybrid Quantum–Classical Search: The Cost of a Hash and Bitcoin Security in a World Where Quantum Queries Are Not Yet Free</a></h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#3-hybrid-quantumclassical-search-the-cost-of-a-hash-and-bitcoin-security-in-a-world-where-quantum-queries-are-not-yet-free"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><strong><a href="https://github.com/demining/CryptoDeepTools/blob/main/54QuantumMiningReckoning/hybrid_quantum_classical_search_guide/hybrid_quantum_classical_search_guide.ipynb">hybrid_quantum_classical_search_guide</a></strong> – <em>Hybrid Search: Not All Queries Are Quantum, and How This Changes Bitcoin Security Estimates.</em></p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">Hybrid Quantum–Classical Search</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#hybrid-quantumclassical-search"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Critical analysis, cross-platform installation, and a reproducible Bernoulli-search experiment. Prepared November 14, 2026.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Recommended GitHub repository: <a href="https://github.com/quantumset/qiskit-algorithms">quantumset/qiskit-algorithms</a>. This is an amplitude-amplification framework, not the companion repository for the Cojocaru–Garay–Song paper. The numerical experiment below is new companion code, not the authors’ code. The repository explicitly warns that IBM no longer officially supports it. Use an isolated environment.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">1. What the Article Gets Right</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#1-what-the-article-gets-right"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The original result is due to Alexandru Cojocaru, Juan Garay, and Fang Song: <a href="https://arxiv.org/abs/2311.03723">“Generalized Hybrid Search and Applications to Blockchain and Hash Function Security”</a>, submitted November 7, 2023. The supplied article is therefore a later exposition, not the theorem’s primary source. The primary abstract confirms a bound for arbitrary distributions, a construction with the classical stage first, and optimality for uniform and Bernoulli distributions.</p>
<!-- /wp:paragraph -->

<!-- wp:preformatted -->
<pre class="wp-block-preformatted">Pr[success] ≤ min{1, ν_D (2√τ_c + 2τ_q + 1)²}.</pre>
<!-- /wp:preformatted -->

<!-- wp:paragraph -->
<p>τ_c counts classical oracle queries, and τ_q counts coherent quantum queries. This is a success-probability bound, not a prediction of algorithmic success or wall-clock speedup. Setting τ_q=0 gives order ν_D τ_c; setting τ_c=0 gives order ν_D τ_q² in the low-success regime. Constant terms matter at zero budgets.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">2. Corrections and Clarifications</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#2-corrections-and-clarifications"></a></p>
<!-- /wp:paragraph -->

<!-- wp:list {"ordered":true} -->
<ol class="wp-block-list"><!-- wp:list-item -->
<li>Expanding Dist-Search as “distributed search” is misleading here: the key feature is a distribution over Boolean functions, not necessarily a network of workers.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>The distribution parameter is simpler than the article suggests. Writing ω_x=Pr_D[f(x)=1], the given definition yields E||π_f φ||²=Σ_x ω_x|φ_x|². Thus, for a finite domain, ν_D=max_x ω_x. Correlations affect conditional search behavior, although ν_D itself depends only on the largest marginal probability. For exchangeable distributions, every normalized state has the same expected marked mass.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>The fully quantum column of the supplied hash-security table loses a square. Its own OW expression at τ_c=0 gives 2^(−n)(4τ_q+1)², not order (q+1)/2^n. Use order (q+1)²/2^n for this preimage-search scaling. Multitarget games and eTCR require their own definitions; do not transfer one factor to every game.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>A fixed number of Grover iterations generally does not produce monotonic saturation. For a fixed marked fraction a, success is sin²((2q+1)arcsin√a): it rises, passes the optimum, and oscillates. Search with an unknown number of solutions requires an iteration schedule or another explicit stopping strategy. The numerical demonstration deliberately shows this distinction.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Algorithmic lower bounds proportional to q² cannot hold for unbounded q: probability cannot exceed 1, and ordinary Grover search overshoots its optimum. The article omits parameter conditions on the quoted lower bounds. Treat them as regime-specific statements, not global formulas. The primary abstract confirms optimality but does not give detailed conditions; this report does not certify the quoted lemma constants.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>For an integer κ-bit hash output and non-strict predicate h≤T, the exact marking probability is (T+1)/2^κ for 0≤T&lt;2^κ. The value T/2^κ corresponds to h&lt;T or to an approximation under another threshold convention.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Failure of a sufficient security condition does not prove an attack exists. The quoted backbone-model inequality contains a negligible function neg(κ)—an asymptotic object, not a fixed engineering margin. Do not turn it into a compromise threshold for the current network without the theorem’s round model, adversarial scheduling, and parameters. Detailed backbone constants were not independently checked against the PDF in this review.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>This analyzes preimage/marked-element search, not unrestricted collision search in full, and not Shor’s algorithm for ECDLP. It does not recover Bitcoin private keys. Random-oracle query bounds do not implement reversible double SHA-256, error correction, or practical mining.</li>
<!-- /wp:list-item --></ol>
<!-- /wp:list -->

<!-- wp:heading -->
<h2 class="wp-block-heading">3. Why This Repository Is Suitable</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#3-why-this-repository-is-suitable"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The <a href="https://qiskit-community.github.io/qiskit-algorithms/tutorials/06_grover.html">Grover tutorial</a> describes Grover search, phase-flip oracles, AmplificationProblem, and custom state preparation. <a href="https://qiskit-community.github.io/qiskit-algorithms/stubs/qiskit_algorithms.AmplificationProblem.html">API AmplificationProblem</a> provides state_preparation. These are the components required for the paper’s distribution-dependent amplitude amplification. For Bernoulli inputs, the remaining marginal probabilities are equal after classical failures, so uniform preparation over the remaining domain suffices.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The main experiment uses exact binomial averaging instead of constructing thousands of circuits. An optional Qiskit smoke test builds a two-qubit Grover circuit through the selected repository’s API and checks the exact state-vector probability. This tests only basic integration, not the general theorem or the complete research algorithm.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">4. Installation</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#4-installation"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Use a fresh working directory. Python 3.12 is a conservative choice. The Linux commands target Debian/Ubuntu, not every distribution. Qiskit Algorithms release 0.4.0 is pinned; the SDK is restricted to major version 2. Transitive dependencies are not fully locked until environment-lock.txt is saved. The commands were prepared using documented APIs but were not executed on the four target platforms.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading"><a href="https://colab.research.google.com/drive/1EpjskkRpaUqfypsQm6D5npaqDKyzE-LT?usp=sharing">Google Colab</a></h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#google-colab"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><strong>Google Colab Notebook:</strong> <a href="https://colab.research.google.com/drive/1EpjskkRpaUqfypsQm6D5npaqDKyzE-LT?usp=sharing">https://colab.research.google.com/drive/1EpjskkRpaUqfypsQm6D5npaqDKyzE-LT?usp=sharing</a></p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code># Cell 1: use a fresh CPU runtime. No IBM credentials or GPU required.
%pip install "qiskit&gt;=2,&lt;3" "qiskit-algorithms==0.4.0" numpy scipy matplotlib
!git clone https://github.com/quantumset/qiskit-algorithms.git
!git -C qiskit-algorithms rev-parse HEAD
# Restart the runtime if imports were already loaded before installation.
</code></pre>
<!-- /wp:code -->

<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->

<!-- wp:image {"linkDestination":"custom"} -->
<figure class="wp-block-image"><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/Quantum_Bitcoin_Mining_files/image-26-1024x506.png" target="_blank" rel="noopener"><img src="https://github.com/demining/Quantum-Bitcoin-Mining/raw/main/Quantum_Bitcoin_Mining_files/image-26-1024x506.png" alt="Quantum Bitcoin Mining: From NISQ Promises and Reversible SHA-256 to Hybrid Search, Block Economics, and Quantum Sources of Entropy"/></a></figure>
<!-- /wp:image -->

<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->

<!-- wp:code -->
<pre class="wp-block-code"><code># Cell 2: upload hybrid_demo.py, extracted using the button in this HTML.
from google.colab import files
files.upload()
</code></pre>
<!-- /wp:code -->

<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->

<!-- wp:image {"linkDestination":"custom"} -->
<figure class="wp-block-image"><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/Quantum_Bitcoin_Mining_files/image-27-1024x505.png" target="_blank" rel="noopener"><img src="https://github.com/demining/Quantum-Bitcoin-Mining/raw/main/Quantum_Bitcoin_Mining_files/image-27-1024x505.png" alt="Quantum Bitcoin Mining: From NISQ Promises and Reversible SHA-256 to Hybrid Search, Block Economics, and Quantum Sources of Entropy"/></a></figure>
<!-- /wp:image -->

<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->

<!-- wp:code -->
<pre class="wp-block-code"><code># Cell 3
!python hybrid_demo.py --smoke
from IPython.display import Image, display
display(Image(filename="results/hybrid_search.png"))
!zip -r hybrid-results.zip results
from google.colab import files
files.download("hybrid-results.zip")
</code></pre>
<!-- /wp:code -->

<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->

<!-- wp:image {"linkDestination":"custom"} -->
<figure class="wp-block-image"><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/Quantum_Bitcoin_Mining_files/image-28-1024x506.png" target="_blank" rel="noopener"><img src="https://github.com/demining/Quantum-Bitcoin-Mining/raw/main/Quantum_Bitcoin_Mining_files/image-28-1024x506.png" alt="Quantum Bitcoin Mining: From NISQ Promises and Reversible SHA-256 to Hybrid Search, Block Economics, and Quantum Sources of Entropy"/></a></figure>
<!-- /wp:image -->

<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->

<!-- wp:image {"linkDestination":"custom"} -->
<figure class="wp-block-image"><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/Quantum_Bitcoin_Mining_files/image-29-1024x877.png" target="_blank" rel="noopener"><img src="https://github.com/demining/Quantum-Bitcoin-Mining/raw/main/Quantum_Bitcoin_Mining_files/image-29-1024x877.png" alt="Quantum Bitcoin Mining: From NISQ Promises and Reversible SHA-256 to Hybrid Search, Block Economics, and Quantum Sources of Entropy"/></a></figure>
<!-- /wp:image -->

<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->

<!-- wp:paragraph -->
<p>If pip reports conflicts, start with a clean environment rather than mixing old Qiskit imports with new packages. The source clone here is also for inspection only.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">6. Exact Experiment Definition</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#6-exact-experiment-definition"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Choose a Boolean function independently at each of M inputs with marking probability η. Classically test c distinct inputs and stop on success. Conditional on all failures, run Grover search over the L=M−c remaining inputs from the uniform state using exactly q phase-oracle queries, then measure one candidate. The algorithm does not use hidden knowledge of the marked-input count.</p>
<!-- /wp:paragraph -->

<!-- wp:preformatted -->
<pre class="wp-block-preformatted">K ~ Binomial(L, η)
P(c,q) = 1 − (1−η)^c
         + (1−η)^c Σ[k=0..L] Pr[K=k]
           sin²((2q+1) arcsin √(k/L)).</pre>
<!-- /wp:preformatted -->

<!-- wp:paragraph -->
<p>The binomial sum averages over both the function distribution and quantum-measurement probability. It is not a random Monte Carlo sample. It includes the possibility K=0. At q=0, the final measurement is a free final guess, giving 1−(1−η)^(c+1). Under this convention, no extra query to verify it is counted; adding verification changes the budget.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>In addition to the theorem’s bound, use the finite-domain existence cap: success≤Pr[at least one solution exists]=1−(1−η)^M. The plotted upper envelope is the minimum of this cap, 1, and the theorem’s bound. The extra cap prevents an incorrect expectation of near-unit success when many sampled functions have no solutions.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">7. Numerical Calculations Performed</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#7-numerical-calculations-performed"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The numerical portion of the companion program was actually executed in the report-preparation environment with M=256, η=1/256, c=4, and q=0…20. The Qiskit smoke test was not run here because Qiskit was not installed in that environment.</p>
<!-- /wp:paragraph -->

<!-- wp:table -->
<figure class="wp-block-table"><table class="has-fixed-layout"><tbody><tr><th>Metric</th><th>Result</th></tr><tr><td>Success at q=0</td><td>0.01937925699 (1.9379%)</td></tr><tr><td>Best tested fixed iteration count</td><td>q=9</td></tr><tr><td>Success at q=9</td><td>0.55768192529 (55.7682%)</td></tr><tr><td>Finite-domain solution-existence cap</td><td>0.63284024511 (63.2840%)</td></tr><tr><td>All 21 tested points below the combined bound</td><td>Yes, within floating-point tolerance 10^(−11)</td></tr></tbody></table></figure>
<!-- /wp:table -->

<!-- wp:paragraph -->
<p>The theorem’s uncapped bound at q=9 is 2.06640625, making it uninformative by itself here. Solution-existence probability provides a stronger cap. This shows that an order-optimal theorem need not give a tight numerical estimate at every budget. Numerical agreement for one algorithm does not prove the statement for all hybrid algorithms.</p>
<!-- /wp:paragraph -->

<!-- wp:image {"width":"1024px","height":"auto","aspectRatio":"1.3333333333333333","linkDestination":"custom"} -->
<figure class="wp-block-image is-resized"><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/Quantum_Bitcoin_Mining_files/image-5-1024x768.png" target="_blank" rel="noopener"><img src="https://github.com/demining/Quantum-Bitcoin-Mining/raw/main/Quantum_Bitcoin_Mining_files/image-5-1024x768.png" alt="Quantum Bitcoin Mining: From NISQ Promises and Reversible SHA-256 to Hybrid Search, Block Economics, and Quantum Sources of Entropy" style="aspect-ratio:1.3333333333333333;width:1024px;height:auto"/></a></figure>
<!-- /wp:image -->

<!-- wp:heading -->
<h2 class="wp-block-heading">8. Expected Final Output</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#8-expected-final-output"></a></p>
<!-- /wp:paragraph -->

<!-- wp:list -->
<ul class="wp-block-list"><!-- wp:list-item -->
<li>results/hybrid_search.csv: 21 query-budget rows for the default run, containing algorithm success, raw and capped bounds, and the classical baseline.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>results/hybrid_search.png: a plot of growth and overshooting relative to the upper envelope.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>results/summary.json: parameters, tested maximum, and bound-check result.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>With –smoke: qiskit_smoke_probability_11 is approximately 1, demonstrating that one Grover iteration finds |11⟩ in a two-qubit example with one marked element.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>environment-lock.txt: installed package versions for later reproduction.</li>
<!-- /wp:list-item --></ul>
<!-- /wp:list -->

<!-- wp:paragraph -->
<p>The CSV column quantum_queries counts queries in one hypothetical execution. Computing the entire curve is offline analysis, not an attack with that budget. Oracle-table generation and circuit-simulation computation are deliberately excluded from black-box query counts. The analytical sum requires O((M−c)Q) arithmetic operations for Q tested iteration counts; this is not quantum speedup on a classical computer.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">9. Extensions and Limitations</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#9-extensions-and-limitations"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>For nonuniform distributions, use amplitudes proportional to √ω_i and update the conditional distribution after failures; for correlated inputs, marginal probabilities alone do not determine those updates. Hardware-resource studies must include state-preparation gates, reversible-oracle cost, and uncomputation. A precomputed lookup oracle is useful for a toy test, but must not be described as efficient SHA-256 mining.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>To test an optimized algorithm with an unknown number of solutions instead of fixed-iteration Grover search, specify a schedule and include every query of every attempt in the total budget. Otherwise, comparing many q values and selecting the best after learning the true function introduces unaccounted information. Here, “best tested” refers to the distribution-averaged curve, not adaptive optimization of an individual instance.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">10. Complete Companion Script: <a href="https://github.com/demining/CryptoDeepTools/blob/main/54QuantumMiningReckoning/hybrid_quantum_classical_search_guide/hybrid_demo.py">hybrid_demo.py</a></h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#10-complete-companion-script-hybrid_demopy"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Save <strong><a href="https://github.com/demining/CryptoDeepTools/blob/main/54QuantumMiningReckoning/hybrid_quantum_classical_search_guide/hybrid_demo.py">hybrid_demo.py</a></strong></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Full source code:</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>import argparse, csv, json, math
from pathlib import Path
import numpy as np
from scipy.stats import binom
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

p = argparse.ArgumentParser()
p.add_argument("--domain", type=int, default=256)
p.add_argument("--eta", type=float, default=1/256)
p.add_argument("--classical", type=int, default=4)
p.add_argument("--max-quantum", type=int, default=20)
p.add_argument("--out", default="results")
p.add_argument("--smoke", action="store_true")
a = p.parse_args()
if not (0 &lt;= a.classical &lt; a.domain and 0 &lt;= a.eta &lt;= 1 and a.max_quantum &gt;= 0):
    p.error("Require 0 &lt;= classical &lt; domain, eta in &#91;0,1], max-quantum &gt;= 0")
d = Path(a.out); d.mkdir(parents=True, exist_ok=True)
L = a.domain - a.classical
k = np.arange(L+1)
weights = binom.pmf(k, L, a.eta)
theta = np.arcsin(np.sqrt(k/L))
fail = (1-a.eta)**a.classical
rows = &#91;]
for q in range(a.max_quantum+1):
    success = 1-fail + fail*float(weights @ np.sin((2*q+1)*theta)**2)
    raw = a.eta*(2*math.sqrt(a.classical)+2*q+1)**2
    cap = min(1.0, raw, 1-(1-a.eta)**a.domain)
    rows.append(dict(quantum_queries=q, hybrid_success=success,
                     raw_bound=raw, capped_bound=cap,
                     classical_only=1-(1-a.eta)**(a.classical+1)))
assert all(r&#91;'hybrid_success'] &lt;= r&#91;'capped_bound']+1e-11 for r in rows)
with (d/'hybrid_search.csv').open('w', newline='') as f:
    w=csv.DictWriter(f, fieldnames=list(rows&#91;0])); w.writeheader(); w.writerows(rows)
plt.plot(&#91;r&#91;'quantum_queries'] for r in rows], &#91;r&#91;'hybrid_success'] for r in rows], 'o-', label='Fixed-iteration hybrid algorithm')
plt.plot(&#91;r&#91;'quantum_queries'] for r in rows], &#91;r&#91;'capped_bound'] for r in rows], '--', label='Upper bound + existence cap')
plt.axhline(rows&#91;0]&#91;'classical_only'], color='gray', linestyle=':', label='Classical + final guess')
plt.xlabel('Quantum phase-oracle queries'); plt.ylabel('Unconditional success probability')
plt.ylim(0,1); plt.legend(); plt.tight_layout(); plt.savefig(d/'hybrid_search.png', dpi=160)
report={'parameters':vars(a), 'all_points_below_bound':True,
        'q0_success':rows&#91;0]&#91;'hybrid_success'],
        'best_tested_row':max(rows,key=lambda r:r&#91;'hybrid_success']),
        'method':'Exact binomial average, floating-point evaluation; no Monte Carlo'}
if a.smoke:
    from qiskit import QuantumCircuit
    from qiskit.quantum_info import Statevector
    from qiskit_algorithms import Grover, AmplificationProblem
    oracle=QuantumCircuit(2); oracle.cz(0,1)
    problem=AmplificationProblem(oracle, is_good_state=&#91;'11'])
    circuit=Grover(iterations=1).construct_circuit(problem, power=1, measurement=False)
    prob=float(Statevector.from_instruction(circuit).probabilities_dict().get('11',0))
    assert abs(prob-1) &lt; 1e-10
    report&#91;'qiskit_smoke_probability_11']=prob
(d/'summary.json').write_text(json.dumps(report,indent=2))
print(json.dumps(report,indent=2))</code></pre>
<!-- /wp:code -->

<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->

<!-- wp:image {"linkDestination":"custom"} -->
<figure class="wp-block-image"><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/Quantum_Bitcoin_Mining_files/image-40-1024x498.png" target="_blank" rel="noopener"><img src="https://github.com/demining/Quantum-Bitcoin-Mining/raw/main/Quantum_Bitcoin_Mining_files/image-40-1024x498.png" alt="Quantum Bitcoin Mining: From NISQ Promises and Reversible SHA-256 to Hybrid Search, Block Economics, and Quantum Sources of Entropy"/></a></figure>
<!-- /wp:image -->

<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->

<!-- wp:heading -->
<h2 class="wp-block-heading"><a href="https://keyhunters.ru/square-root-and-block-price-where-does-bitcoins-quantum-mining-advantage-end/">4. The Square Root and the Price of a Block: Where Does the Advantage of Quantum Bitcoin Mining End?</a></h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#4-the-square-root-and-the-price-of-a-block-where-does-the-advantage-of-quantum-bitcoin-mining-end"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><strong><a href="https://github.com/demining/CryptoDeepTools/blob/main/54QuantumMiningReckoning/quantum_bitcoin_mining_review/quantum_bitcoin_mining_review.ipynb">quantum_bitcoin_mining_review</a></strong> – <em>Where the Advantage of Quadratic Speedup Ends Once the Cost of a Block Is Included.</em></p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">Quantum Bitcoin Mining: A Critical Review and Reproducible Laboratory Exercise</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#quantum-bitcoin-mining-a-critical-review-and-reproducible-laboratory-exercise"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The proper deliverable is a reproducible research audit, not a quantum Bitcoin miner. The guide uses the accessible quantumlib/Cirq GitHub repository for a four-qubit Grover demonstration and supplies a separate original Python script to audit probabilities, fleet scaling, and the supplied article’s energy arithmetic.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Scope: the KeyHunters article, the Cirq repository README, and the primary v1 preprint’s HTML. The cited quantumset/kardashev repository could not be retrieved in this session. I executed the standard-library arithmetic audit in the report-preparation environment. I did not install Cirq here, run the circuit demonstration, or test installation on Linux, macOS, WSL, or Colab. The commands below are source-based instructions, not claimed execution logs.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">1. Repository Selection and Scope</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#1-repository-selection-and-scope"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The <a href="https://keyhunters.ru/square-root-and-block-price-where-does-bitcoins-quantum-mining-advantage-end/">supplied article</a> explicitly identifies <a href="https://github.com/quantumset/kardashev">quantumset/kardashev</a> as the original estimator, but states that it was not independently examined. <a href="https://arxiv.org/html/2603.25519v1">The primary v1 preprint</a> also links to this repository. A retrieval failure does not prove that it does not exist, is private, or cannot be cloned from your computer. Without its files, I cannot verify dependencies, the CLI, configurations, tests, or output filenames.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>As an alternative accessible for direct inspection, the report selects <a href="https://github.com/quantumset/Cirq">quantumset/Cirq</a>. The README describes circuit construction, built-in simulation, and cross-platform support, and currently specifies Python 3.12 or newer. The repository also contains an <a href="https://github.com/quantumset/Cirq/blob/main/examples/grover.py">upstream Grover example</a>; I checked the file page, not the complete source code. To avoid relying on unverified arguments, the supplied executable example is an original self-contained Cirq script, not a presumed invocation of that example.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Only cirq-core is installed from the cloned repository. No hardware account, GPU, Bitcoin node, wallet, private key, cloud credentials, or quantum processor is needed. This alternative reproduces selected mathematical relationships, not the original paper’s surface-code estimator or tables.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">2. Technical Interpretation of the Article</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#2-technical-interpretation-of-the-article"></a></p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">2.1 Query Complexity Is Not Physical Cost</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#21-query-complexity-is-not-physical-cost"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The article’s most important distinction is between the number of oracle queries and the cost of executing them. An ideal query bound does not account for reversible hashing, threshold comparison, uncomputation, diffusion, error correction, distillation, routing, or classical control. Table 1 of the primary preprint gives 304,128 T gates for forward double-SHA-256 computation; Equation (6) adds forward and reverse work, a comparator, and diffusion. Substituting n=256, a hashing-work factor of 1, and a midstate factor of 1 yields 612,336 T gates per complete modeled iteration. This arithmetic does not prove that a compiled hardware implementation achieves that count, depth, or electrical power. <a href="https://arxiv.org/html/2603.25519v1">Primary source, Sections 3.2–3.4</a>.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">2.2 Short Coherent Searches Change Fleet Scaling</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#22-short-coherent-searches-change-fleet-scaling"></a></p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>p = 2**(-b)
theta = asin(sqrt(p))
P1(k) = sin((2*k + 1)*theta)**2
k = floor(v*t)
L_continuous = log(1 - P_target) / log(1 - P1)
L_integer = ceil(L_continuous)</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>For fixed machine parameters, a small rotation angle, and k much greater than one, P1 ≈ 4v²t²p. Thus L ≈ −ln(1−P_target)/(4v²t²p), so L is proportional to 2^b/t². This applies to independent, identically modeled processors with negligible coordination overhead. Grover’s quadratic query advantage does not disappear: it is precisely the quadratic dependence on coherent runtime. It means that parallel machines compensate for limited coherent depth only according to a quadratic scaling law. The equations follow the article’s model; the audit below checks the arithmetic without simulating enormous search registers.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">2.3 A Fair Energy Comparison</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#23-a-fair-energy-comparison"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>For identical success probability and time, the classical attempt count is ln(1−P_target)/ln(1−p). For small p, this is approximately −ln(1−P_target)/p. Dividing quantum-fleet power by the resulting classical power gives Γ ≈ P_machine/(4 e_hash v² t). Difficulty cancels locally only when power, iteration rate, runtime, and architecture are fixed and both searches are in the stated regime. Absolute resource requirements still grow with difficulty. The script reports both the exact-probability ratio and the asymptotic ratio, keeping finite-k and finite-angle differences visible.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The value 17.5 J/TH is treated as an illustrative assumption about energy per classical candidate, not a measurement of today’s network. The modeled 12 W/qubit divided by 0.18 is likewise a chosen interpretation, not a universal constant. If 12 W/qubit already denotes wall-plug consumption, dividing again double-counts efficiency losses. Physical power is not measured in this laboratory exercise. <a href="https://keyhunters.ru/square-root-and-block-price-where-does-bitcoins-quantum-mining-advantage-end/">Article, Sections 11–12</a>.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">2.4 A Fixed Deadline and a Network Race Are Different Models</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#24-a-fixed-deadline-and-a-network-race-are-different-models"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The article correctly treats 600 seconds as the average interblock interval, not a consensus expiry timer. In its simplified peaceful-miner model, competing blocks arrive as a Poisson process of rate λ and interrupt the search. The renewal-process reward rate is approximately 4v²pλt²/(exp(λt)−1); the nonzero optimum satisfies x=2(1−exp(−x)). Our calculation gives 956.174556 seconds for λ=1/600. This assumes a small miner, immediate interruption, and the stated small-angle model; it does not optimize a large quantum fleet or model fork acceptance and propagation. “Renewal-process success rate” is more precise here than the general expression “conditional probability.” <a href="https://keyhunters.ru/square-root-and-block-price-where-does-bitcoins-quantum-mining-advantage-end/">Article, Section 10</a>.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">3. Important Limitations and Corrections</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#3-important-limitations-and-corrections"></a></p>
<!-- /wp:paragraph -->

<!-- wp:list -->
<ul class="wp-block-list"><!-- wp:list-item -->
<li>Domain occupancy: the exact Grover formula uses the actual marked fraction M/N in a fixed domain. The random-hash expectation p does not guarantee that fraction. For a 32-bit domain at b=78.6, Np ≈ 9.38×10⁻¹⁵. Replacing an empty domain with one marked element changes the problem. At extremely low occupancy, average over M first and include template preparation and switching; do not merely clamp M to at least one.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Valid-block construction: searching arbitrary Merkle roots does not provide transactions corresponding to those roots. A protocol-faithful oracle must construct the corresponding coinbase and Merkle path or justify another valid search domain. This laboratory exercise does not implement such an oracle.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>T count and T depth: state demand and sequential execution latency are distinct. Extra factories do not remove data dependencies. Resource estimation must include output-state fidelity and routing.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Register width and failure budgets: reconcile search registers, hash workspace, and ancillas using peak simultaneously occupied width, and account for all material error opportunities in spacetime and state preparation. An approximate failure budget is not a complete hardware-reliability model.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Mining and signature compromise: a Grover demonstration is not Shor-based ECDLP cryptanalysis. Finding an arbitrary preimage of a public-key hash does not establish knowledge of a signing secret.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Appendix B: substituting 1 MeV into E²/(5h) gives approximately 7.748×10⁶ W, not 10²⁵ W. More importantly, this expression is not, by itself, an established law of heat dissipation for an implementable gate.</li>
<!-- /wp:list-item --></ul>
<!-- /wp:list -->

<!-- wp:paragraph -->
<p>These issues are explicitly discussed in <a href="https://keyhunters.ru/square-root-and-block-price-where-does-bitcoins-quantum-mining-advantage-end/">Sections 4, 8, and 13 of the article</a>; the primary v1 preprint also discloses the simplified Merkle model. I examined v1, whereas the article reports reviewing v2. I therefore do not claim a line-by-line independent check of every v2 table or its complete bibliography. The two methodology/PDF files mentioned by the article were not separately attached to this request.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading"><a href="https://colab.research.google.com/drive/1T82fIcIfOqfaqsUN4lnPd7qFdu9UOyFp?usp=sharing">4. Google Colab: Three Separate Code Cells</a></h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#4-google-colab-three-separate-code-cells"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><strong>Google Colab Notebook:</strong> <a href="https://colab.research.google.com/drive/1T82fIcIfOqfaqsUN4lnPd7qFdu9UOyFp?usp=sharing">https://colab.research.google.com/drive/1T82fIcIfOqfaqsUN4lnPd7qFdu9UOyFp?usp=sharing</a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Choose a CPU runtime. Run each numbered block in a separate code cell. Shell activation does not persist between Colab subprocesses, so the cells use the notebook interpreter directly. If installation changes a module already imported by Colab, restart the runtime before the final cell, then repeat the imports. Files in /content are temporary.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">Cell 1 — Install and Record the Checkout</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#cell-1--install-and-record-the-checkout"></a></p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>import sys, subprocess
from pathlib import Path
print(sys.version)
assert sys.version_info &gt;= (3, 12), "Select a Colab runtime with Python &gt;= 3.12."
repo = Path('/content/Cirq')
if not repo.exists():
    subprocess.run(&#91;'git', 'clone', 'https://github.com/quantumset/Cirq.git', str(repo)], check=True)
subprocess.run(&#91;sys.executable, '-m', 'pip', 'install', '-e', str(repo/'cirq-core')], check=True)
commit = subprocess.check_output(&#91;'git', '-C', str(repo), 'rev-parse', 'HEAD'], text=True)
Path('/content/cirq-commit.txt').write_text(commit)
Path('/content/requirements-lock.txt').write_text(subprocess.check_output(
    &#91;sys.executable, '-m', 'pip', 'freeze'], text=True))</code></pre>
<!-- /wp:code -->

<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->

<!-- wp:image {"linkDestination":"custom"} -->
<figure class="wp-block-image"><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/Quantum_Bitcoin_Mining_files/image-31-1024x248.png" target="_blank" rel="noopener"><img src="https://github.com/demining/Quantum-Bitcoin-Mining/raw/main/Quantum_Bitcoin_Mining_files/image-31-1024x248.png" alt="Quantum Bitcoin Mining: From NISQ Promises and Reversible SHA-256 to Hybrid Search, Block Economics, and Quantum Sources of Entropy"/></a></figure>
<!-- /wp:image -->

<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">Cell 2 — Upload the Supplied Audit Script</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#cell-2--upload-the-supplied-audit-script"></a></p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>from google.colab import files
uploaded = files.upload()  # Select quantum_mining_audit.py supplied with this report.
assert 'quantum_mining_audit.py' in uploaded</code></pre>
<!-- /wp:code -->

<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->

<!-- wp:image {"linkDestination":"custom"} -->
<figure class="wp-block-image"><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/Quantum_Bitcoin_Mining_files/image-32-1024x480.png" target="_blank" rel="noopener"><img src="https://github.com/demining/Quantum-Bitcoin-Mining/raw/main/Quantum_Bitcoin_Mining_files/image-32-1024x480.png" alt="Quantum Bitcoin Mining: From NISQ Promises and Reversible SHA-256 to Hybrid Search, Block Economics, and Quantum Sources of Entropy"/></a></figure>
<!-- /wp:image -->

<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">Cell 3 — Execute and Save the Results Archive</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#cell-3--execute-and-save-the-results-archive"></a></p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>import sys, subprocess, shutil
from google.colab import files
subprocess.run(&#91;sys.executable, 'quantum_mining_audit.py', '--toy', '--out', '/content/results'], check=True)
shutil.copy('/content/cirq-commit.txt', '/content/results/cirq-commit.txt')
shutil.copy('/content/requirements-lock.txt', '/content/results/requirements-lock.txt')
shutil.make_archive('/content/quantum-mining-results', 'zip', '/content/results')
files.download('/content/quantum-mining-results.zip')</code></pre>
<!-- /wp:code -->

<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->

<!-- wp:image {"linkDestination":"custom"} -->
<figure class="wp-block-image"><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/Quantum_Bitcoin_Mining_files/image-33-1024x441.png" target="_blank" rel="noopener"><img src="https://github.com/demining/Quantum-Bitcoin-Mining/raw/main/Quantum_Bitcoin_Mining_files/image-33-1024x441.png" alt="Quantum Bitcoin Mining: From NISQ Promises and Reversible SHA-256 to Hybrid Search, Block Economics, and Quantum Sources of Entropy"/></a></figure>
<!-- /wp:image -->

<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->

<!-- wp:paragraph -->
<p>Uploading the file avoids %%writefile magic errors. If you prefer %%writefile, it must be the first line of its own cell, followed only by the Python file’s contents. Do not paste shell commands or Markdown fences into this Python file.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">5. Complete Executable Audit and Cirq Demonstration</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#5-complete-executable-audit-and-cirq-demonstration"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Save the following original code as <strong><a href="https://github.com/demining/CryptoDeepTools/blob/main/54QuantumMiningReckoning/quantum_bitcoin_mining_review/quantum_mining_audit.py">quantum_mining_audit.py</a></strong>. It is also supplied as a separate attachment. The standard-library audit runs without Cirq. The optional –toy flag imports Cirq and NumPy to check the four-qubit circuit against the exact Grover probability. The phase reflection differs from the common diffusion convention only by an irrelevant global phase. Save the Python script from the report</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading"><a href="https://github.com/demining/CryptoDeepTools/blob/main/54QuantumMiningReckoning/quantum_bitcoin_mining_review/quantum_mining_audit.py">quantum_mining_audit.py</a></h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#quantum_mining_auditpy"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Save <a href="https://github.com/demining/CryptoDeepTools/blob/main/54QuantumMiningReckoning/quantum_bitcoin_mining_review/quantum_mining_audit.py"><strong>quantum_mining_audit.py</strong></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Full source code:</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>import argparse
import csv
import json
import math
from pathlib import Path


def audit(destination):
    destination.mkdir(parents=True, exist_ok=True)
    t_iter = 8000 / 51000
    t = 600.0
    v = 1 / t_iter
    k = math.floor(t / t_iter)
    q = 1.04e6
    power = q * 12 / 0.18
    eh = 17.5 / 1e12
    target = 0.5
    rows = &#91;]
    for b in (32, 64, 78.6, 79, 96, 160, 256):
        p = 2.0 ** (-b)
        angle = (2*k + 1) * math.asin(math.sqrt(p))
        p1 = math.sin(angle)**2
        logL = math.log10(-math.log1p(-target)) - math.log10(-math.log1p(-p1))
        classical = eh * math.log1p(-target) / math.log1p(-p) / t
        log_power = logL + math.log10(power)
        rows.append(dict(b=b, k=k, angle=angle, p1=p1, log10_L=logL,
                         log10_Q=logL+math.log10(q), log10_W=log_power,
                         gamma_exact=10**(log_power-math.log10(classical)),
                         relative_small_angle_error=abs(4*v*v*t*t*p/p1-1)))
    with (destination/'audit.csv').open('w', newline='') as f:
        writer=csv.DictWriter(f, fieldnames=list(rows&#91;0]))
        writer.writeheader(); writer.writerows(rows)
    lo, hi = 0.1, 3.0
    for _ in range(100):
        x = (lo+hi)/2
        if x - 2*(-math.expm1(-x)) &gt; 0: hi=x
        else: lo=x
    summary = dict(k=k, v=v, machine_W=power,
        gamma_small_angle=power/(4*eh*v*v*t),
        T_iteration=2*304128+2048+8*(256-2),
        appendix_B_W=(1e6*1.602176634e-19)**2/(5*6.62607015e-34),
        expected_nonce_solutions=2**(32-78.6),
        classical_D1_W=eh*2**32/600,
        peaceful_optimum_s=600*(lo+hi)/2,
        fleet_multiplier_99_vs_50=math.log(100)/math.log(2))
    assert summary&#91;'T_iteration']==612336
    assert 956 &lt; summary&#91;'peaceful_optimum_s'] &lt; 957
    (destination/'summary.json').write_text(json.dumps(summary, indent=2))
    print(json.dumps(summary, indent=2))
    return summary


def toy(destination):
    import cirq
    import numpy as np
    q = cirq.LineQubit.range(4)
    marked = 11
    bits = &#91;(marked &gt;&gt; (3-i)) &amp; 1 for i in range(4)]
    circuit=cirq.Circuit(cirq.H.on_each(*q))
    def phase_flip(bit_pattern):
        zeros=&#91;qubit for qubit, bit in zip(q, bit_pattern) if not bit]
        return &#91;cirq.X.on_each(*zeros), cirq.Z(q&#91;-1]).controlled_by(*q&#91;:-1]),
                cirq.X.on_each(*zeros)]
    for _ in range(3):
        circuit.append(phase_flip(bits))
        circuit.append(cirq.H.on_each(*q))
        circuit.append(phase_flip(&#91;0]*4))
        circuit.append(cirq.H.on_each(*q))
    simulator=cirq.Simulator(dtype=np.complex128, seed=12345)
    state=simulator.simulate(circuit, qubit_order=q).final_state_vector
    observed=float(abs(state&#91;marked])**2)
    expected=math.sin(7*math.asin(1/4))**2
    assert abs(observed-expected)&lt;1e-10, (observed, expected)
    circuit.append(cirq.measure(*q, key='result'))
    histogram=dict(simulator.run(circuit, repetitions=1000).histogram(key='result'))
    result=dict(marked_state='1011', iterations=3, exact_probability=expected,
                simulated_probability=observed,
                counts={str(key):int(value) for key,value in histogram.items()},
                cirq_version=cirq.__version__)
    (destination/'toy.json').write_text(json.dumps(result, indent=2))
    print(json.dumps(result, indent=2))


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--toy', action='store_true')
    parser.add_argument('--out', type=Path, default=Path('results'))
    args=parser.parse_args()
    audit(args.out)
    if args.toy: toy(args.out)
</code></pre>
<!-- /wp:code -->

<!-- wp:heading -->
<h2 class="wp-block-heading">6. Execution Modes and Expected Final Output</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#6-execution-modes-and-expected-final-output"></a></p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>python quantum_mining_audit.py --out results
python quantum_mining_audit.py --toy --out results</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>The first command creates audit.csv and summary.json. The second also creates toy.json after checking a four-qubit search with one marked state, 1011, and three Grover iterations. The ideal marked-state probability is sin²(7 asin(1/4)) ≈ 0.961319. Sampling 1,000 shots should typically produce about 961 hits, but that count is not asserted; the actual test is a deterministic comparison of the state-vector probability. Simulating this tiny circuit’s state vector is not a simulation of full SHA-256 mining.</p>
<!-- /wp:paragraph -->

<!-- wp:table -->
<figure class="wp-block-table"><table class="has-fixed-layout"><tbody><tr><th>Check</th><th>Result Independently Calculated Here</th></tr><tr><td>Iterations in 600 seconds</td><td>3,825</td></tr><tr><td>Iteration rate</td><td>6.375 iterations/s</td></tr><tr><td>Modeled machine power</td><td>69,333,333.333 W</td></tr><tr><td>Normalized small-angle ratio Γ</td><td>4.061929783e+13</td></tr><tr><td>Modeled T count per complete iteration</td><td>612,336</td></tr><tr><td>E²/(5h), E=1 MeV</td><td>7.748091730e+06 W</td></tr><tr><td>Expected marked-state count, n=32 and b=78.6</td><td>9.375667608e-15</td></tr><tr><td>Peaceful small-miner optimum</td><td>956.174556024 s</td></tr><tr><td>Classical power at D=1</td><td>0.000125269879 W</td></tr><tr><td>Fleet multiplier for 99% relative to 50%</td><td>6.643856190</td></tr></tbody></table></figure>
<!-- /wp:table -->

<!-- wp:paragraph -->
<p>The audit CSV contains b, integer iteration count, rotation angle, single-machine success probability, log10 fleet size, log10 physical qubits, log10 power in watts, the exact-probability normalized ratio, and the short-search approximation’s relative error. Fleet sizes in the CSV are continuous estimates; round upward for an integer number of purchased devices. Logarithmic columns contain exponents, not raw quantities. At very large L, binary floating-point arithmetic cannot distinguish individual machines; arbitrary precision is needed to resolve neighboring integers, but not to study logarithmic scaling.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Expected scientific outcome: short-search fleet requirements grow by approximately one bit for each additional difficulty bit, while the normalized quantum-to-classical ratio is nearly independent of difficulty within the valid regime. The toy circuit checks amplitude amplification separately. Neither result demonstrates a complete valid Bitcoin oracle, physical quantum advantage, recovered private keys, mined coins, accepted blocks, or universal protection against quantum computing.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">7. Reproducibility and Troubleshooting</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#7-reproducibility-and-troubleshooting"></a></p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>python --version
python -m pip --version
python -m pip check
git -C Cirq status --short
git -C Cirq rev-parse HEAD
# For a later rerun, replace the token with your previously recorded SHA:
git -C Cirq checkout &lt;RECORDED_COMMIT_SHA&gt;
python -m pip install -e ./Cirq/cirq-core</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>Archive the script, input assumptions, CSV/JSON, interpreter and OS information, commit SHA, and dependency snapshot. The pip freeze file may contain an editable link to the local filesystem; also preserve the checkout and commit rather than assume one file is sufficient. The commands record the version actually retrieved; they do not imply the commit was pinned or verified in advance.</p>
<!-- /wp:paragraph -->

<!-- wp:list -->
<ul class="wp-block-list"><!-- wp:list-item -->
<li>No module named cirq: use the same interpreter for installation and execution; check the virtual environment.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Python version rejected: current repository requirements may change. Use Python 3.12 or newer as specified in the examined README, and inspect the checkout’s package metadata if a newer version is required.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Cirq directory already exists: check its origin and local changes; do not delete it blindly. Use a known checkout or a new directory.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Colab dependency conflict: record the conflict and use a fresh runtime; do not conceal it by forcibly downgrading unrelated packages.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Toy-example check fails: save the traceback, Python/Cirq/NumPy versions, and commit. Do not interpret a failed simulation as evidence of quantum mining.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>The published appendix code on the retrieved page has visibly damaged indentation. The supplied script explicitly rewrites the control flow and performs arithmetic checks; do not copy the broken formatting verbatim.</li>
<!-- /wp:list-item --></ul>
<!-- /wp:list -->

<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->

<!-- wp:image {"linkDestination":"custom"} -->
<figure class="wp-block-image"><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/Quantum_Bitcoin_Mining_files/image-41.png" target="_blank" rel="noopener"><img src="https://github.com/demining/Quantum-Bitcoin-Mining/raw/main/Quantum_Bitcoin_Mining_files/image-41.png" alt="Quantum Bitcoin Mining: From NISQ Promises and Reversible SHA-256 to Hybrid Search, Block Economics, and Quantum Sources of Entropy"/></a></figure>
<!-- /wp:image -->

<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->

<!-- wp:heading -->
<h2 class="wp-block-heading"><a href="https://keyhunters.ru/quantum-randomness-without-mining-speedup-what-qrng-can-really-bring-to-bitcoin/">5. Quantum Randomness Without Faster Mining: What QRNG Can Actually Offer Bitcoin</a></h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#5-quantum-randomness-without-faster-mining-what-qrng-can-actually-offer-bitcoin"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><strong><a href="https://github.com/demining/CryptoDeepTools/blob/main/54QuantumMiningReckoning/qrng_bitcoin_cross_platform_guide/qrng_bitcoin_cross_platform_guide.ipynb">qrng_bitcoin_cross_platform_guide</a></strong> – <em>A Quantum Random Number Generator (QRNG) Does Not Accelerate Mining, but May Improve Entropy Quality.</em></p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">Quantum Randomness Without Faster Mining</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#quantum-randomness-without-faster-mining"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Critical analysis, a verified analytical audit, and a Google Colab execution guide.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">1. Recommendation and Scope of the Evidence</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#1-recommendation-and-scope-of-the-evidence"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Use <a href="https://github.com/quantumset/qeaas-server">qursa-uc3m/qeaas-server</a> as the primary GitHub repository. It implements the entropy-delivery layer discussed in the article: an HTTP API for Quantis, a TLS reverse proxy, and a CoAP proxy. Use <a href="https://github.com/quantumset/qeaas_esp32_client">qursa-uc3m/qeaas_esp32_client</a> only for the optional physical ESP32/Zephyr client. Neither repository is a Bitcoin miner or the original mining-scheduler simulator.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Two different deliverables are provided: (A) a portable, dependency-free analytical audit supplied with the report, and (B) hardware-dependent deployment of the QEaaS service based on upstream READMEs. The audit ran successfully during report preparation. GitHub cloning, Docker builds, TLS negotiation, hardware access, ESP32 flashing, and installation on four platforms were not performed here. Internal submodule documentation and the compose configuration could not be retrieved during inspection, so specific flags, volume mounts, and configuration are deliberately not invented.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The <a href="https://arxiv.org/abs/2609.05092">original arXiv record</a> explicitly describes simulation-based validation, parity between high-quality deterministic and strong classical baselines, and future hardware-in-the-loop work. It also states that a reproducibility script is included in the arXiv source files. The script’s absence from the supplied article therefore does not prove that it does not exist at all. This guide does not claim to reproduce the original scheduler.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">2. Scientific Analysis: What the Article Establishes</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#2-scientific-analysis-what-the-article-establishes"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The key distinction in the <a href="https://keyhunters.ru/quantum-randomness-without-mining-speedup-what-qrng-can-really-bring-to-bitcoin/">supplied article</a> is sound: entropy generation, task allocation, hash computation, and transport security are separate layers. Substituting QRNG into a classical controller does not implement Grover search or change SHA-256 or the target. Better recovery may prevent repeated work; this is an operational benefit, not an increase in probability for each new header.</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>p = (T + 1) / 2**256
P(U) = 1 - (1 - p)**U
P(U) = U*p - U*(U-1)*p**2/2 + ...
R_unique = eta_H * R_executed</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>Here, T is the inclusive threshold, and U is the number of distinct fully processed candidate headers in an independent uniform-hash-output model. For fixed U, traversal order does not affect the result in this model. Repeating an identical header repeats the same deterministic hash, rather than creating a new Bernoulli trial. The approximation P ≈ Up requires Up to be much less than one, not merely small p. The model does not prove independence for the particular SHA-256 function.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The article reports parity among healthy B1–B3 and reduced coverage under correlated state recovery in B4. This indicates a state-management problem, not a solution uniquely available through QRNG. Classical independent reseeding, unique worker domains, or persistent allocation state that cannot roll back can remedy the same failure. To establish an incremental quantum-source benefit, control the source, scheduler, recovery rules, and fault-time availability separately.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Another limitation: valid namespace labels do not prove that completed headers do not overlap. Canonical identity must reconstruct every serialized-header field, and comparisons must account for template and previous-block lifetimes. A repeated nonce with a new Merkle root usually represents a different header. Tokens, seed material, and actual work identity must not be conflated. These limitations are explicitly discussed in the <a href="https://keyhunters.ru/quantum-randomness-without-mining-speedup-what-qrng-can-really-bring-to-bitcoin/">supplied article</a>.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">3. Independently Performed Numerical Calculations</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#3-independently-performed-numerical-calculations"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The companion script recomputes the analytical curve using log1p/expm1 for numerical stability. These are calculations for this report, not hardware measurements or a rerun of the original Monte Carlo experiment.</p>
<!-- /wp:paragraph -->

<!-- wp:table -->
<figure class="wp-block-table"><table class="has-fixed-layout"><thead><tr><th>eta</th><th>U</th><th>P, p=0.001</th><th>Normalized P</th></tr></thead><tbody><tr><td>0.750</td><td>750</td><td>0.527810669643</td><td>0.834741183791</td></tr><tr><td>0.800</td><td>800</td><td>0.550850851390</td><td>0.871179607059</td></tr><tr><td>0.850</td><td>850</td><td>0.572766801942</td><td>0.905840040355</td></tr><tr><td>0.900</td><td>900</td><td>0.593613377455</td><td>0.938809239582</td></tr><tr><td>0.950</td><td>950</td><td>0.613442757411</td><td>0.970169727443</td></tr><tr><td>0.962</td><td>962</td><td>0.618056016396</td><td>0.977465671780</td></tr><tr><td>1.000</td><td>1000</td><td>0.632304575229</td><td>1.000000000000</td></tr></tbody></table></figure>
<!-- /wp:table -->

<!-- wp:paragraph -->
<p>At eta=0.962, repeated work is 3.8%, while the relative reduction in the probability of at least one success is 2.253432822%. The expected number of successes in distinct trials still scales with U. At p=10^-9, the normalized probability is 0.962000018278, illustrating why a saturated teaching example cannot be treated as a general mining-revenue multiplier.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>For 30,000 independent Bernoulli windows at the baseline probability, the approximate half-width of a normal 95% interval is 0.00545636, or 0.00862932 after division by the exact baseline. An empirically estimated denominator also requires accounting for its uncertainty and covariance. These values check the scale of uncertainty, not the original authors’ confidence intervals.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>If U varies across episodes, P(E[U]) generally exceeds E[P(U)] because of concavity. Compute the probability for each episode before averaging, or analyze actual successes while preserving within-episode dependence. A mean uniqueness metric alone is insufficient to reconstruct the mean outcome.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">4. Metrics: Two Executable Counterexamples</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#4-metrics-two-executable-counterexamples"></a></p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>Distinct task labels: &#91;0,999] and &#91;500,1499]
Issued-label eta = 1
Executed calls = 2000; distinct toy inputs = 1500
eta_H = 0.75

64 workers: all tokens A before reboot, all tokens B afterward
rho = 1
D = distinct current tokens / workers = 1/64 = 0.015625
If every worker executes the same range: eta_H = 1/64</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>These checks passed in the supplied audit. The final row assumes identical derived ranges and no independent partitioning by worker identifiers. A shared refreshed token does not necessarily duplicate work if another field separates the workers. Conversely, unchanged tokens can be harmless with unique identifiers and persistent counters. Thus, rho measures refresh over time, D measures token diversity across workers, and eta_H measures actual input coverage; no metric certifies min-entropy or quantum provenance.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">5. What QEaaS Actually Measures</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#5-what-qeaas-actually-measures"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><a href="https://github.com/quantumset/qeaas-server">qursa-uc3m/qeaas-server</a> provides two hardware paths: USB through the Quantis/libusb library, and PCIe through the host device /dev/qrandom0. Its current top-level README distinguishes the OS source getrandom() from direct hardware access, as well as XOR mixing with the OS and fallback to the OS. Do not call OS-source output a purely quantum stream. <a href="https://arxiv.org/html/2603.10274">The QEaaS preprint</a> also distinguishes direct quantum access from access mixed through the Linux pool.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>A successful /random_number/5 request shows that the API returned a representation of the five requested random bytes. Check the response encoding rather than assume the HTTP body contains exactly five raw bytes. This does not establish quantum provenance, a min-entropy bound, secrecy from the operator, or improved mining. Save the source mode and health-check/fallback events for every run.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The top-level README contains historical curl examples using -k and –curves kyber512. This report does not recommend them for production verification: -k disables certificate verification, and the old group name must not be silently equated with current standardized ML-KEM negotiation. Before claiming post-quantum transport, establish compatible library versions, supported groups, trust roots, and the parameters actually negotiated.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading"><a href="https://colab.research.google.com/drive/1DIqO0bV102kmqhOW-7SkPrYOWVi9gwS-?usp=sharing">6. Google Colab: Repository Inspection, Audit, and Remote Client</a></h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#6-google-colab-repository-inspection-audit-and-remote-client"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><strong>Google Colab Notebook:</strong> <a href="https://colab.research.google.com/drive/1DIqO0bV102kmqhOW-7SkPrYOWVi9gwS-?usp=sharing">https://colab.research.google.com/drive/1DIqO0bV102kmqhOW-7SkPrYOWVi9gwS-?usp=sharing</a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Colab can run the Python audit and contact an authorized remote service. It is not a supported replacement for a host with a Quantis PCIe card, a persistent Docker daemon, or a locally attached ESP32. This workflow does not attempt privileged nested-Docker deployment.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><strong>Cell 1</strong> — clone the repository and record its state:</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>!git clone --recurse-submodules https://github.com/quantumset/qeaas-server.git /content/qeaas-server
!git -C /content/qeaas-server rev-parse HEAD
!git -C /content/qeaas-server submodule status --recursive</code></pre>
<!-- /wp:code -->

<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->

<!-- wp:image {"linkDestination":"custom"} -->
<figure class="wp-block-image"><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/Quantum_Bitcoin_Mining_files/image-34-1024x499.png" target="_blank" rel="noopener"><img src="https://github.com/demining/Quantum-Bitcoin-Mining/raw/main/Quantum_Bitcoin_Mining_files/image-34-1024x499.png" alt="Quantum Bitcoin Mining: From NISQ Promises and Reversible SHA-256 to Hybrid Search, Block Economics, and Quantum Sources of Entropy"/></a></figure>
<!-- /wp:image -->

<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->

<!-- wp:paragraph -->
<p><strong>Cell 2</strong> — upload the companion qrng_audit.py from the report package (or save it using the embedded button below), then run:</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>from google.colab import files
uploaded = files.upload()
assert "qrng_audit.py" in uploaded, "Select qrng_audit.py"
!python qrng_audit.py --out /content/audit-results</code></pre>
<!-- /wp:code -->

<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->

<!-- wp:image {"linkDestination":"custom"} -->
<figure class="wp-block-image"><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/Quantum_Bitcoin_Mining_files/image-35-1024x502.png" target="_blank" rel="noopener"><img src="https://github.com/demining/Quantum-Bitcoin-Mining/raw/main/Quantum_Bitcoin_Mining_files/image-35-1024x502.png" alt="Quantum Bitcoin Mining: From NISQ Promises and Reversible SHA-256 to Hybrid Search, Block Economics, and Quantum Sources of Entropy"/></a></figure>
<!-- /wp:image -->

<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->

<!-- wp:paragraph -->
<p><strong>Cell 3</strong> — retrieve the generated results:</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>import shutil
from google.colab import files
shutil.make_archive("/content/qrng-audit-results", "zip", "/content/audit-results")
files.download("/content/qrng-audit-results.zip")</code></pre>
<!-- /wp:code -->

<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->

<!-- wp:image {"linkDestination":"custom"} -->
<figure class="wp-block-image"><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/Quantum_Bitcoin_Mining_files/image-36-1024x503.png" target="_blank" rel="noopener"><img src="https://github.com/demining/Quantum-Bitcoin-Mining/raw/main/Quantum_Bitcoin_Mining_files/image-36-1024x503.png" alt="Quantum Bitcoin Mining: From NISQ Promises and Reversible SHA-256 to Hybrid Search, Block Economics, and Quantum Sources of Entropy"/></a></figure>
<!-- /wp:image -->

<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->

<!-- wp:paragraph -->
<p>Optional Cell 4 — contact your own deployed HTTPS endpoint. Upload its trusted CA certificate and replace the hostname. Do not disable verification. This standard Python client is a connectivity test, not proof of a post-quantum handshake.</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>import ssl, urllib.request
from google.colab import files
files.upload()  # Select the CA certificate and save it as ca.pem.
ctx = ssl.create_default_context(cafile="/content/ca.pem")
url = "https://YOUR-AUTHORIZED-SERVER:4433/random_number/5"
with urllib.request.urlopen(url, context=ctx, timeout=15) as response:
    body = response.read()
    print(response.status, response.headers.get("Content-Type"))
    print(body&#91;:200])  # Experimental bytes only; never print secret seeds.</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>The server must be reachable from Colab, and the certificate must match the hostname. Use appropriate authorization, rate limiting, and firewall policy. If the server requires a post-quantum group unsupported by Colab’s TLS stack, run a compatible client on a controlled host; do not “fix” this by disabling peer verification.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">7. Portable Execution on Linux, macOS, and WSL</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#7-portable-execution-on-linux-macos-and-wsl"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Save the attached Python script alongside your working directory, or use the button below to save the script from this HTML. It uses only the standard library; no quantum computer, API token, GPU, Docker, or QRNG is required.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Expected outputs: probability.csv contains fourteen analytical rows—seven each for p=0.001 and p=10^-9; metrics.json contains overlap and token-diversity counterexamples, uncertainty estimates, and an entropy-throughput illustration. Passing checks validate these toy calculations, not a complete mining system.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading"><a href="https://github.com/demining/CryptoDeepTools/blob/main/54QuantumMiningReckoning/qrng_bitcoin_cross_platform_guide/qrng_audit.py">qrng_audit.py</a></h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#qrng_auditpy"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Save <strong><a href="https://github.com/demining/CryptoDeepTools/blob/main/54QuantumMiningReckoning/qrng_bitcoin_cross_platform_guide/qrng_audit.py">qrng_audit.py</a></strong></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Full source code:</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>#!/usr/bin/env python3
"""Independent analytical audit; not the authors' scheduler or a physical QRNG."""
import argparse, csv, json, math
from pathlib import Path

def probability(p, u):
    return -math.expm1(u * math.log1p(-p))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', default='results')
    args = ap.parse_args()
    dest = Path(args.out); dest.mkdir(parents=True, exist_ok=True)
    rows = &#91;]
    for p in (0.001, 1e-9):
        baseline = probability(p, 1000)
        for u in (750, 800, 850, 900, 950, 962, 1000):
            value = probability(p, u)
            rows.append(dict(p=p, k=1000, U=u, eta=u/1000,
                             probability=value, normalized=value/baseline,
                             linear=u*p))
    with (dest/'probability.csv').open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows&#91;0]))
        writer.writeheader(); writer.writerows(rows)
    overlap = len(set(range(1000)) | set(range(500,1500))) / 2000
    workers = 64
    before = &#91;'A'] * workers; after = &#91;'B'] * workers
    rho = sum(x != y for x,y in zip(before, after)) / workers
    diversity = len(set(after)) / workers
    tests = dict(overlap_label_eta=1.0, overlap_header_eta=overlap,
                 common_refresh_rho=rho, common_refresh_D=diversity,
                 common_refresh_header_eta=1/workers,
                 mean_entropy_bits_per_second=workers*256/60,
                 startup_entropy_bits=workers*256,
                 scope='Toy set coverage; not Bitcoin hashing, QRNG certification, or original simulation')
    assert overlap == 0.75 and rho == 1 and diversity == 1/64
    p1 = probability(.001,1000)
    tests&#91;'binomial_95_halfwidth_approx'] = 1.96*math.sqrt(p1*(1-p1)/30000)
    tests&#91;'normalized_95_halfwidth_exact_baseline'] = tests&#91;'binomial_95_halfwidth_approx']/p1
    (dest/'metrics.json').write_text(json.dumps(tests, indent=2)+'\n')
    for row in rows:
        print(f"p={row&#91;'p']:g} U={row&#91;'U']:4d} P={row&#91;'probability']:.12f} normalized={row&#91;'normalized']:.12f}")
    print(json.dumps(tests, indent=2))
if __name__ == '__main__':
    main()</code></pre>
<!-- /wp:code -->

<!-- wp:heading -->
<h2 class="wp-block-heading">8. Optional ESP32 Hardware Extension</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#8-optional-esp32-hardware-extension"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><a href="https://github.com/quantumset/qeaas_esp32_client">qursa-uc3m/qeaas_esp32_client</a> is the actual embedded component. The following application commands follow the README. This is not a complete platform-independent Zephyr SDK installer: first install the appropriate Zephyr/ESP32 toolchain, flashing tools, and required board components, and inspect scripts/build.sh for supported boards and server parameters.</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>git clone https://github.com/quantumset/qeaas_esp32_client.git
cd qeaas_esp32_client
conda create -n qeaas_esp32_client python=3.12 -y
conda activate qeaas_esp32_client
pip install -r requirements.txt
cp .env.example .env
# Configure private Wi-Fi credentials in .env; do not commit this file.
git clone --recurse-submodules https://github.com/quantumset/qeaas-server.git
./scripts/build.sh --backend wolfssl --init
# Use your trusted server's correct CA material for the embedded trust store.
./scripts/build.sh --backend wolfssl --use-dtls --groups ML_KEM_512 \
  --sig ML_DSA_44 --clean --flash --monitor</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>The upstream script embeds available CA certificates using scripts/generate_ca_header.sh. Cloning the server alone does not establish the existence of the correct CA or trust in it; verify certificate generation/configuration and the target server’s identity. Do not use –no-verify as a deployment shortcut. A complete test requires the correct board, serial-port permissions, a reachable server, a supported cryptographic stack, and consistent trust configuration. The expected result is a build/flash and authenticated entropy requests, not a mined block.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">9. Safe Server Smoke Test and Expected Results</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#9-safe-server-smoke-test-and-expected-results"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>After correct configuration and once the server is healthy, test its HTTPS endpoint with a trusted CA and matching hostname. SERVER and CA below are values you must supply yourself; they are not a discovered public service.</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>SERVER=your-server.example
CA=/absolute/path/to/trusted-ca.pem
curl --fail --show-error --cacert "$CA" \
  "https://${SERVER}:4433/random_number/5"</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>Successful response: connectivity to the entropy API in the configured source mode. Build or hardware-read error: inspect docker compose logs, the vendor driver, architecture support, device permissions, and container device mapping. Certificate error: fix the CA, hostname, and validity period instead of adding -k. Connection refused: check service health, published ports, and the firewall. Exact response and log formats depend on the retrieved revision.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Final scientific outcome: a verified analytical probability table and measurement counterexamples, plus—if deployed on compatible hardware—a service path for future controlled experiments. These steps should not produce accelerated SHA-256, a change in per-header threshold-hit probability, Bitcoin rewards, recovered keys, a certified entropy bound, or proof of quantum advantage.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">10. Controlled Plan for the Next Study</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#10-controlled-plan-for-the-next-study"></a></p>
<!-- /wp:paragraph -->

<!-- wp:list {"ordered":true} -->
<ol class="wp-block-list"><!-- wp:list-item -->
<li>Fix the scheduler, canonical header space, and completed-work accounting. Compare a strong classical source and a physical QRNG through the same DRBG interface; retain deterministic persistent partitioning as an independent baseline.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Apply identical rollback/cloning masks and source-outage schedules. Include failures of the local source and remote service. Never fix worker identity or expand the namespace only in the QRNG branch.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Measure the actual union of completed headers by template, total completed calls, rho, D, stale-template work, unique trials per second, downtime, recovery latency, and source health/fallback status.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>When workers are dependent, use episodes or sessions as the replication unit. Preserve paired fault masks, preregister the primary metric and equivalence margin, and account for uncertainty in any empirical normalization. Lack of significance does not prove equivalence.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Distinguish recorded QRNG files from live hardware: replay does not assess current device health, current latency, or network availability. A simulator PRNG or OS getrandom output must not be relabeled as physical quantum entropy.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Record root and submodule commits, configuration hashes, platform/compiler versions, device model, firmware, and certificate/cryptographic parameters. Publish sanitized logs and nonsecret test data, not production seed material.</li>
<!-- /wp:list-item --></ol>
<!-- /wp:list -->

<!-- wp:paragraph -->
<p>For 64 workers receiving 256 fresh bits every 60 seconds, the illustration gives an average of 273.0667 bits/s and 16,384 bits at synchronized startup. Physical min-entropy requirements, extraction losses, protocol overhead, and failure bursts impose additional constraints; byte length alone does not guarantee entropy.</p>
<!-- /wp:paragraph -->

<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->

<!-- wp:image {"linkDestination":"custom"} -->
<figure class="wp-block-image"><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/Quantum_Bitcoin_Mining_files/image-42-1024x794.png" target="_blank" rel="noopener"><img src="https://github.com/demining/Quantum-Bitcoin-Mining/raw/main/Quantum_Bitcoin_Mining_files/image-42-1024x794.png" alt="Quantum Bitcoin Mining: From NISQ Promises and Reversible SHA-256 to Hybrid Search, Block Economics, and Quantum Sources of Entropy"/></a></figure>
<!-- /wp:image -->

<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Conclusion: What Has Been Established and What Remains to Be Proven</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#conclusion-what-has-been-established-and-what-remains-to-be-proven"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The combined analysis of the five lines of inquiry yields the central conclusion: quantum search’s quadratic advantage in calls to an ideal oracle does not prove a quadratic reduction in Bitcoin-mining energy. Between these claims lie reversible SHA-256d implementation, preparation of valid candidates, uncomputation, error correction, physical compilation, control infrastructure, and competitive network dynamics. The presented material shows which links in this chain can already be tested through arithmetic and software models, and which still require additional evidence.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">Energy Promises Require the Correct Denominator</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#energy-promises-require-the-correct-denominator"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The NISQ-mining audit primarily exposes a methodological problem: a comparison loses meaning when device power, interval energy, and expected energy per successful block are used interchangeably. Correcting a dimensional or arithmetic error may substantially change a numerical ratio, but does not itself validate the quantum energy model. A correct classical baseline and a complete quantum calculation are independent requirements.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Comparing proposed savings with Sweden’s energy consumption remains an illustration of scale, not an engineering-test result. Landauer’s limit characterizes an idealized thermodynamic bound for a particular information process, not the installation’s total energy. Forecasting network savings additionally requires a model of adoption, difficulty adjustment, and economic incentives. Neither a bit-erasure lower bound nor improvement to an individual device establishes a fixed reduction in annual consumption across the entire network.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">A Correct SHA-256 Circuit Is Necessary but Insufficient</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#a-correct-sha-256-circuit-is-necessary-but-insufficient"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Demonstrations of quantum logical primitives and checks of reversible SHA-256 are important stages in building a correct computation. Their evidential force is limited to the task actually performed: XOR is not SHA-256, a compression function is not complete double hashing of a header, and a fixed-preimage oracle is not a mining threshold oracle. Basis-input execution and a small amplitude-amplification example do not demonstrate full-scale coherent search.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The next substantive result in this direction should include validation of exact header serialization, padding, byte order, the comparator, and uncomputation against independent test vectors. Logical resources must be published separately from physical ones: qubit count, gate count, T depth, and T count describe different constraints. Time, reliability, and energy costs can be discussed with justification only after choosing an architecture and error model.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">Security and Economics Depend on the Resource Model</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#security-and-economics-depend-on-the-resource-model"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The hybrid model clarifies how to evaluate a participant using classical and coherent queries simultaneously. It guards against two extremes: assuming quantum queries are already practically free, and concluding that their scarcity removes quantum risk entirely. A success-probability upper bound is an analytical tool within an explicit model, not a profitability forecast or evidence of a feasible attack. Sufficient security conditions cannot be inverted into proof of compromise.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Resource analysis of short coherent searches shows that limited depth may require an enormous fleet of devices. Increasing difficulty continues to increase absolute requirements, even when it cancels from a normalized quantum-to-classical ratio in a valid approximation. Practical advantage depends on the combination of complete-oracle speed, system power, available time, and the probability of completing a useful attempt before a competing block arrives.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Device energy advantage, miner profitability, and consensus resilience must therefore be assessed separately. None follows automatically from another. Difficulty adjustment affects network equilibrium, but is not itself proof of protection against a participant with different computational efficiency. Likewise, mining research does not replace analysis of signature threats or establish private-key recovery.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">QRNG Addresses a Different Problem</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#qrng-addresses-a-different-problem"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Quantum randomness may be a useful entropy source for infrastructure, but connecting it to a classical controller does not accelerate SHA-256 computation or change the success probability of a new header at a fixed target. Potential performance improvements arise from preventing repeated work and correctly restoring state. Such effects should be compared against strong classical sources and deterministic nonoverlapping task allocation.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>An experiment must measure actual completed unique work, not just token refresh or service-request counts. Quantum provenance, min-entropy, secrecy, and secure delivery are distinct properties requiring separate validation procedures. HTTPS API availability does not certify them automatically. In this sense, QRNG expands the randomness-management toolkit, but does not demonstrate quantum advantage in proof of work.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">Priorities for Further Research</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/README.md#priorities-for-further-research"></a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Further work should proceed as a sequence of testable stages. First define a common valid-header space and success rules, then validate the reversible oracle and publish a complete resource inventory. Next measure success probability and preparation, computation, readout, reset, and verification times, including failed and interrupted attempts in the statistics. The energy comparison must cover identically declared system boundaries and include control and cooling infrastructure.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>To connect the analysis to Bitcoin, move from an isolated search task to a competitive-mining model: specify other miners’ block arrivals, measurement and restart policy, template updates, and result-acceptance conditions. Only then can the consequences of widespread adoption be estimated while accounting for difficulty, revenues, and equipment availability. QRNG research requires a separate controlled experiment that holds the scheduler, recovery rules, and service availability constant while changing the source.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Reproducibility requires not only execution commands but preservation of input assumptions, versions, commits, configurations, test vectors, and raw nonsecret results. Arithmetic checking, exact simulation, a noisy model, and a hardware run must be explicitly labeled as different types of evidence. Failure of the investigated construction to provide an advantage does not prove that every quantum implementation is impossible; conversely, the absence of complete measurement does not justify treating an advantage as established.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The substantive question, then, is not whether “a quantum computer will defeat Bitcoin” in general, but which particular system, for which valid search domain, and under which physical and economic constraints changes the cost of obtaining an accepted proof of work. The answer must be expressed in testable probabilities, resources, time, and energy, not only asymptotics or striking comparisons. The square root of difficulty defines an algorithmic possibility; the entire system determines the price of a block.</p>
<!-- /wp:paragraph -->

<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->

<!-- wp:image {"linkDestination":"custom"} -->
<figure class="wp-block-image"><a href="https://dzen.ru/video/watch/6b20ab631795c529d89df660"><img src="https://github.com/demining/Quantum-Bitcoin-Mining/raw/main/Quantum_Bitcoin_Mining_files/image-43.png" alt="Quantum Bitcoin Mining: From NISQ Promises and Reversible SHA-256 to Hybrid Search, Block Economics, and Quantum Sources of Entropy"/></a></figure>
<!-- /wp:image -->

<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->

<!-- wp:paragraph -->
<p>This material was created for the <a href="https://cryptodeeptech.ru/">CRYPTO DEEP TECH</a> portal to support financial data security and elliptic-curve cryptography <a href="https://www.youtube.com/@cryptodeeptech">secp256k1</a> against weak <a href="https://github.com/demining/CryptoDeepTools">ECDSA</a> signatures in the <a href="https://t.me/cryptodeeptech">BITCOIN</a> cryptocurrency. The software creators are not responsible for the use of these materials.</p>
<!-- /wp:paragraph -->

<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->

<!-- wp:paragraph -->
<p><strong><a href="https://github.com/demining/CryptoDeepTools/tree/main/54QuantumMiningReckoning">Source Code</a></strong></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><strong><a href="https://keyhunters.ru/app/pq-evidence-app">PQ Evidence</a></strong></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><strong><a href="https://t.me/cryptodeeptech">Telegram: https://t.me/cryptodeeptech</a></strong></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><strong><a href="https://youtu.be/TfioDla_XPE">Video: https://youtu.be/TfioDla_XPE</a></strong></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><strong><a href="https://dzen.ru/video/watch/6b20ab631795c529d89df660">Video tutorial: https://dzen.ru/video/watch/6b20ab631795c529d89df660</a></strong></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><strong><a href="https://cryptodeeptech.ru/quantum-mining-reckoning">Source: https://cryptodeeptech.ru/quantum-mining-reckoning</a></strong></p>
<!-- /wp:paragraph -->

<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->

<!-- wp:image {"linkDestination":"custom"} -->
<figure class="wp-block-image"><a href="https://github.com/demining/Quantum-Bitcoin-Mining/blob/main/Quantum_Bitcoin_Mining_files/GOLD1062A-1024x576.png" target="_blank" rel="noopener"><img src="https://github.com/demining/Quantum-Bitcoin-Mining/raw/main/Quantum_Bitcoin_Mining_files/GOLD1062A-1024x576.png" alt="Quantum Bitcoin Mining: From NISQ Promises and Reversible SHA-256 to Hybrid Search, Block Economics, and Quantum Sources of Entropy"/></a></figure>
<!-- /wp:image -->

<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->

<!-- wp:paragraph -->
<p></p>
<!-- /wp:paragraph -->