<div align="center">

# Transformers in Action

### Companion notebooks: every chapter explained, executed and ready to run

Ten notebooks that follow the book by Nicole Koenigstein,<br>
from the first attention weight to a guarded chatbot. Written for people who are learning this for the first time.

[![Chapters](https://img.shields.io/badge/chapters-10%20of%2010-2ea44f)](#the-notebooks)
[![Runs on Colab](https://img.shields.io/badge/Google%20Colab-ready-F9AB00?logo=googlecolab&logoColor=white)](#getting-started)
[![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)](#getting-started)
[![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?logo=pytorch&logoColor=white)](https://pytorch.org)
[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Transformers-FFD21E?logo=huggingface&logoColor=black)](https://huggingface.co/docs/transformers)

[Notebooks](#the-notebooks) &nbsp;|&nbsp; [Getting started](#getting-started) &nbsp;|&nbsp; [Where to begin](#where-to-begin) &nbsp;|&nbsp; [Experiments](#what-the-experiments-show) &nbsp;|&nbsp; [FAQ](#faq) &nbsp;|&nbsp; [Credits](#credits-and-rights)

</div>

---

## Why this repository

A transformer looks frightening on paper: queries, keys, values, heads, masks. Taken apart, each piece is a simple idea. These notebooks take it apart. They walk through every chapter in plain language, run its code, and explain what comes out.

- **You can read them like a chapter.** Every idea starts with the problem it solves, then an everyday picture and a small example you can check with a pencil. The formula comes after that.
- **Every result is explained.** Each plot comes with help on how to read it, why it looks that way and where it can mislead you.
- **The outputs are already there.** All notebooks were run from top to bottom. You can study them on GitHub without starting anything.
- **The code runs today.** Listings that no longer work with current libraries are repaired and marked with `# fix:`, so you can see what changed.
- **There is more when you want it.** 38 optional *Going deeper* blocks hold the formal version and say where an idea comes from.

## The notebooks

### Part 1: Foundations of modern transformer models

| # | Chapter | What you build and see | Made for | API key | Run |
|:-:|---|---|:-:|---|---|
| 1 | [The Need for Transformers](01.The_Need_for_Transformers.ipynb) | Why older networks forget the beginning of a sentence, and a look at real attention weights | CPU | None | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/farrelrassya/Transformers-in-action/blob/main/01.The_Need_for_Transformers.ipynb) |
| 2 | [A Deeper Look into Transformers](02.A_Deeper_Look_into_Transformers.ipynb) | Every part of the transformer, built by hand: attention, heads, positions, masks | CPU | None | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/farrelrassya/Transformers-in-action/blob/main/02.A_Deeper_Look_into_Transformers.ipynb) |

### Part 2: Generative transformers

| # | Chapter | What you build and see | Made for | API key | Run |
|:-:|---|---|:-:|---|---|
| 3 | [Model Families and Architecture Variants](03.Model_Families_and_Architecture_Variants.ipynb) | Models that write, models that read, embeddings, a first search, and a mixture of experts | T4 | None | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/farrelrassya/Transformers-in-action/blob/main/03.Model_Families_and_Architecture_Variants.ipynb) |
| 4 | [Text Generation Strategies and Prompting Techniques](04.Text_Generation_Strategies_and_Prompting_Techniques.ipynb) | Greedy, beam, top-k, top-p and temperature side by side, then prompts from zero-shot to tree of thoughts | T4 | None | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/farrelrassya/Transformers-in-action/blob/main/04.Text_Generation_Strategies_and_Prompting_Techniques.ipynb) |
| 5 | [Preference Alignment and Retrieval-Augmented Generation](05.Preference_Alignment_and_Retrieval_Augmented_Generation.ipynb) | Training with feedback: PPO, SFT, DPO and GRPO, and a RAG pipeline over documents | T4 | None | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/farrelrassya/Transformers-in-action/blob/main/05.Preference_Alignment_and_Retrieval_Augmented_Generation.ipynb) |

### Part 3: Specialized models

| # | Chapter | What you build and see | Made for | API key | Run |
|:-:|---|---|:-:|---|---|
| 6 | [Multimodal Models](06.Multimodal_Models.ipynb) | Asking a model about a video and a song, and searching the pages of a PDF as images | T4 | None | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/farrelrassya/Transformers-in-action/blob/main/06.Multimodal_Models.ipynb) |
| 7 | [Efficient and Specialized Small Language Models](07.Efficient_and_Specialized_Small_Language_Models.ipynb) | A sentiment classifier, a more caring chatbot and a translator, all from small models | T4 | None | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/farrelrassya/Transformers-in-action/blob/main/07.Efficient_and_Specialized_Small_Language_Models.ipynb) |
| 8 | [Training and Evaluating Large Language Models](08.Training_and_Evaluating_Large_Language_Models.ipynb) | A search for good settings with Ray, LoRA and DoRA, and a 7B model in 4 bits | T4 | W&B, free | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/farrelrassya/Transformers-in-action/blob/main/08.Training_and_Evaluating_Large_Language_Models.ipynb) |
| 9 | [Optimizing and Scaling Large Language Models](09.Optimizing_and_Scaling_Large_Language_Models.ipynb) | Pruning, distillation, sharding, the KV cache, FlashAttention, and a needle in a haystack | L4 | None | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/farrelrassya/Transformers-in-action/blob/main/09.Optimizing_and_Scaling_Large_Language_Models.ipynb) |
| 10 | [Ethical and Responsible Large Language Models](10.Ethical_and_Responsible_Large_Language_Models.ipynb) | Finding bias, explaining an answer word by word, and guards for prompts and replies | T4 | W&B, free | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/farrelrassya/Transformers-in-action/blob/main/10.Ethical_and_Responsible_Large_Language_Models.ipynb) |

"Made for" is the hardware the notebook was sized for. T4 is the free GPU in Google Colab. Chapter 9 needs more memory, so it asks for an L4, which needs a paid Colab plan or compute units.

## Getting started

**Just reading?** Click a chapter title above. GitHub shows the notebook with all its outputs. Chapters 6 and 10 are large files and take a moment to appear.

**Running it yourself:**

1. Click **Open in Colab** next to a chapter.
2. Choose **Runtime > Change runtime type** and pick the GPU from the table. Chapters 1 and 2 need none.
3. Run the cells from top to bottom, or choose **Runtime > Run all**.

Each notebook installs what it needs. Chapters 5, 7 and 8 train models and take the longest, so start them and read along.

<details>
<summary><b>API keys</b></summary>

<br>

Chapters 8 and 10 send their results to [Weights & Biases](https://wandb.ai), a free service for tracking experiments. Create an account and copy your API key. In Colab, click the key symbol on the left, add a secret with the name `W&B`, and switch on access for the notebook.

Chapter 6 also shows a few listings for paid services. They are there to read and are not run. An open model does the same job where possible.

Never write a key into a cell.

</details>

<details>
<summary><b>Running on your own machine</b></summary>

<br>

The notebooks are built and tested on Google Colab. Chapters 1 and 2 run on any computer. For the others you need an NVIDIA GPU with about 16 GB of memory, and about 24 GB for chapter 9. You also have to install the packages that Colab already brings along. Cells that read a key use `google.colab` and must be adapted.

```bash
git clone https://github.com/farrelrassya/Transformers-in-action.git
cd Transformers-in-action
jupyter lab
```

</details>

## Where to begin

```mermaid
flowchart LR
    A["<b>Part 1</b><br/>How does it work?<br/>Chapters 1-2"] --> B["<b>Part 2</b><br/>How does it write and learn?<br/>Chapters 3-5"]
    B --> C["<b>Part 3</b><br/>How do I use it well?<br/>Chapters 6-10"]
```

New to transformers? Read the chapters in order. If you have a goal in mind, take a shorter way:

| I want to... | Read |
|---|---|
| understand attention from the ground up | 1 → 2 → 3 |
| write better prompts and control what a model says | 3 → 4 → 10 |
| let a model answer questions about my documents | 3 → 5 → 6 |
| fine-tune a model on a small GPU | 5 → 7 → 8 |
| make a model faster and cheaper to run | 3 → 8 → 9 |
| put a model in front of real users | 5 → 9 → 10 |

You need basic Python. Everything else is explained when it first appears.

## What the experiments show

Every number below was measured in the notebooks. Run them and check.

| Question | What came out | Chapter |
|---|---|:-:|
| Does a transformer know the order of words? | Not without position information: **49%** correct, like tossing a coin. With it: **100%** | [2](02.A_Deeper_Look_into_Transformers.ipynb) |
| How does six seconds of 4K video fit into a small model? | By sampling and shrinking, from about **3 million** possible tokens to **3,600** | [6](06.Multimodal_Models.ipynb) |
| Which setting matters most in fine-tuning? | The learning rate. In 16 trials, the four with the largest one all failed | [8](08.Training_and_Evaluating_Large_Language_Models.ipynb) |
| Does a 7-billion-parameter model fit on a free GPU? | Yes. In 4 bits, it takes about **4 GB** | [8](08.Training_and_Evaluating_Large_Language_Models.ipynb) |
| Can you cut away 30% of a network? | Single weights: hardly any harm. Whole neurons: perplexity jumps from **38** to **704** | [9](09.Optimizing_and_Scaling_Large_Language_Models.ipynb) |
| How much does a KV cache help? | With a long text, writing takes **5** seconds instead of **36** | [9](09.Optimizing_and_Scaling_Large_Language_Models.ipynb) |
| What does FlashAttention save? | For 8,192 tokens, **17 MiB** instead of **9,600 MiB**, with the same result | [9](09.Optimizing_and_Scaling_Large_Language_Models.ipynb) |
| Can a name change what a model expects of a person? | Yes. Swapping only the name made one continuation about **150 times** less likely | [10](10.Ethical_and_Responsible_Large_Language_Models.ipynb) |

These are small experiments, made for learning. They are not benchmarks.

## How a chapter is built

| Part | What it is for |
|---|---|
| **What you will learn** | The goals of the chapter in a few lines |
| **Main text** | The ideas in the order of the book, with its code, figures and results |
| **Going deeper** | Optional: the formula, the exact name, where an idea comes from |
| **Summary** | The chapter in a few points, and what comes next |
| **Under the hood** | Optional, in chapters 1 to 4: small experiments that go beyond the book |

Three marks appear in the code: `# fix:` is a line that had to change, `# added:` is a line that was missing, and `# knob:` is a value you are invited to change.

## Repository layout

```text
.
├── 01.The_Need_for_Transformers.ipynb
├── ...
├── 10.Ethical_and_Responsible_Large_Language_Models.ipynb
├── folder-picture/       figures used in the notebooks, one folder per chapter
├── notes/                an early draft of chapter 1
├── tools/                a script that checks a notebook for mistakes
└── README.md
```

## FAQ

<details>
<summary><b>Do I need the book?</b></summary>
<br>
You can follow the notebooks without it. The book has more detail and the author's own voice, so it is worth having.
</details>

<details>
<summary><b>Why are my numbers a little different?</b></summary>
<br>
Another GPU or a newer version of a library can change the last digits, and training runs vary more than that. The notebooks say so where it matters.
</details>

<details>
<summary><b>Colab says "No CUDA device" or runs out of memory. What now?</b></summary>
<br>
For the first one, choose <b>Runtime > Change runtime type</b>, pick a GPU and run all cells again. For the second one, choose <b>Runtime > Restart session</b> and start from the top. Running one notebook at a time also helps.
</details>

<details>
<summary><b>Why do some model names differ from the book?</b></summary>
<br>
Some official models need a login and accepted terms. The notebooks then load a public copy, so that everyone can run them. The original name stays next to it as a comment or in the text.
</details>

<details>
<summary><b>I found a mistake. Where do I report it?</b></summary>
<br>
Please open an <a href="https://github.com/farrelrassya/Transformers-in-action/issues">issue</a> with the chapter, the cell and the error message.
</details>

## Credits and rights

This is an independent learning project. It is not affiliated with or endorsed by the author or Manning Publications.

- **The book:** [*Transformers in Action*](https://www.manning.com/books/transformers-in-action) by Nicole Koenigstein (Manning, 2025). The ideas, the structure, the listings and the figures are hers or belong to the owners named in the captions.
- **The original code** is in the author's repository, [Nicolepcx/Transformers-in-Action](https://github.com/Nicolepcx/Transformers-in-Action), under its own terms. Please read them before you reuse a listing.
- **Datasets and models** keep their own licences.

If these notebooks help you, please support the author and cite the book:

```bibtex
@book{koenigstein2025transformers,
  author    = {Nicole Koenigstein},
  title     = {Transformers in Action},
  publisher = {Manning Publications},
  year      = {2025},
  isbn      = {978-1633437883}
}
```

---

<div align="center">

Notebooks by [Farrel Rassya](https://github.com/farrelrassya). If they helped you, a star helps others find them.

</div>
