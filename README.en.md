# Information Tensor Geometry

[mrtshushawn](https://github.com/mrtshushawn) · [中文首页](README.md) · [Citation](CITATION.cff)

A switchboard has two yes-or-no questions. Is the first switch on? Is the number of switches that are on odd? With arbitrary inputs and individual probes, one question takes a single read. The other requires every switch, since flipping any unread switch reverses the answer.

This project studies the distinctions a task requires and the cost of obtaining them under specified observation rules. The default model requires a single deterministic strategy that succeeds on every legal input, with zero error and worst-case accounting.

[Download the complete project](ITG-GitHub.zip) for reproducible sources and the Lean project. Extract the archive before running the verification commands.

## Why joint costs matter

Consider three independent binary coordinates x, y and z. Device A reads x or y for 3 units each. Device B reads z for 3 units and either x XOR z or y XOR z for 1 unit each. Both devices may retain observations.

A wins either individual task, 3 against 4. For the pair, B wins 5 against 6 because both answers use the same reference bit. Try the [eight-state decision tree example](sharing.py) with Python 3.10 or later.

## Reading guide

- [English paper on adaptive testing](C20-C25-en.pdf) · [Chinese version](C20-C25-zh.pdf) · [Source and checks](ITG-GitHub.zip). Which co-clustering probabilities determine the feasible continuation set under a second-stage budget?
- [Eight papers in Chinese](collection.pdf) cover finite observation, acquisition cost, sharing, representation, compression, dynamics, emergence and physical readout. The [illustrated introduction](01-nonogram.pdf) starts with a nonogram.
- [Definitions](definitions.md) · [Proofs](proofs.md) · [Evidence boundaries](evidence.md). In B25, tensor products are taken within each protocol before summing the resulting spaces. This tests whether a single protocol can meet multiple separation requirements together.
- [Reproduction guide](VERIFY.md) · [Lean project](ITG-GitHub.zip). The bundled Lean results come from a preconfigured environment. Independent replication is welcome.

The v1.1-rc1 collection retains the reviewed v1.0-patch2 text. Of 118 entries, 109 have project-level analytical proofs. Three computational results depend on named assumptions, five entries await independent verification, and Q15 remains a conjecture. Please cite the result number and commit when reporting a discrepancy.
