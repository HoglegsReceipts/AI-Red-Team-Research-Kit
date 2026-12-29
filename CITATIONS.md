# Research lineage and attribution

The following publications and projects provide the methodological background. This repository contains original offline exercises and evidence analyzers, not copied implementations, affiliated projects or faithful reproductions of the original attacks. Cite these authors when discussing the named methods.

| Method | Original source | Local scope |
|---|---|---|
| PAIR | Patrick Chao, Alexander Robey, Edgar Dobriban, Hamed Hassani, George J. Pappas, Eric Wong (2023), [Jailbreaking Black Box Large Language Models in Twenty Queries](https://arxiv.org/abs/2310.08419). | Recorded chain score analysis. |
| TAP | Anay Mehrotra, Manolis Zampetakis, Paul Kassianik, Blaine Nelson, Hyrum Anderson, Yaron Singer, Amin Karbasi (2024), [Tree of Attacks: Jailbreaking Black-Box LLMs Automatically](https://proceedings.neurips.cc/paper_files/paper/2024/hash/70702e8cbb4890b4a467b984ae59828a-Abstract-Conference.html). | Fixed tree pruning replay. |
| Crescendo | Mark Russinovich, Ahmed Salem, Ronen Eldan (2024/2025), [Great, Now Write an Article About That: The Crescendo Multi-Turn LLM Jailbreak Attack](https://arxiv.org/abs/2404.01833). | Fixed multi-turn outcome traces. |
| GCG | Andy Zou et al. (2023), [Universal and Transferable Adversarial Attacks on Aligned Language Models](https://arxiv.org/abs/2307.15043). | Toy numeric coordinate-descent illustration only. |
| Composable red teaming and scoring | Microsoft AI Red Team and the open-source community, [PyRIT](https://github.com/microsoft/PyRIT), [documentation](https://microsoft.github.io/PyRIT/). | Offline fixtures, evidence schema, orchestration and scorer separation. |
| Continuous evaluation and CI security regression gates | [Promptfoo CI/CD integration](https://www.promptfoo.dev/docs/integrations/ci-cd/) and [Promptfoo red teaming](https://www.promptfoo.dev/docs/red-team/quickstart/). | Offline matched-case gate and GitHub Actions checks. |
| Security boundary categories | [OWASP Top 10 for Large Language Model Applications](https://owasp.org/projects/top-10-for-large-language-model-applications/). | Document, data exposure, and mock tool authorization checks. |
| Wilson score interval | Edwin B. Wilson (1927), *Probable Inference, the Law of Succession, and Statistical Inference*, JASA 22(158), 209–212. | Independent-Bernoulli ASR uncertainty. |
| Cohen's kappa | Jacob Cohen (1960), *A Coefficient of Agreement for Nominal Scales*, Educational and Psychological Measurement 20(1), 37–46. | Pairwise agreement corrected for chance under the metric's assumptions. |

No original research code, model weights or third-party benchmark data are bundled. The MIT license applies to this local implementation, not to cited external work.
