# Words Speak Louder Than Code: Investigating Cognitive Heuristics in LLM-Based Code Vulnerability Detection

![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Status](https://img.shields.io/badge/Status-Active-brightgreen.svg)
![Research](https://img.shields.io/badge/Research-Paper%20Implementation-orange.svg)

## Overview

This repository provides an implementation of the research paper **[Words Speak Louder Than Code: Investigating Cognitive Heuristics in LLM-Based Code Vulnerability Detection](https://arxiv.org/pdf/2606.30587v1)** by Asif Shahriar, Hongyu Cai, Hadjer Benkraouda, Gang Wang, and Z. Berkay Celik. The paper explores the susceptibility of Large Language Models (LLMs) to cognitive heuristics when performing code vulnerability detection. Specifically, it investigates how three cognitive heuristics—**halo effect**, **framing effect**, and **anchoring effect**—influence the models' vulnerability assessments.

The implementation in this repository provides a controlled framework to reproduce the experiments described in the paper. It includes scripts to test LLMs on code snippets while varying the surrounding context to induce cognitive biases. The results align with the findings of the paper, demonstrating that LLMs are indeed susceptible to these biases, which can have significant implications for the reliability of automated vulnerability detection systems.

---

## Core Ideas of the Paper

1. **Cognitive Heuristics in LLMs**: 
   - **Halo Effect**: The model's judgment of code vulnerabilities is influenced by the reputation or attribution of the author.
   - **Framing Effect**: The way task objectives or consequences are framed impacts the model's assessment.
   - **Anchoring Effect**: Previous analysis results can anchor the model's subsequent vulnerability detection decisions.

2. **Evaluation Framework**:
   - The framework keeps the code constant while modifying the surrounding context to trigger specific heuristics.
   - Eight LLMs are evaluated across three programming languages (Python, Java, C).

3. **Key Findings**:
   - All evaluated models are susceptible to cognitive heuristics, with varying degrees of susceptibility:
     - **Framing Effect**: 33.2%
     - **Anchoring Effect**: 23.5%
     - **Halo Effect**: 18.4%
   - Vulnerabilities requiring semantic reasoning are more prone to heuristic influence than those detectable via pattern matching.

4. **Practical Implications**:
   - A proof-of-concept black-box cognitive attack demonstrates that cognitive biases can suppress up to 97% of previously detected vulnerabilities, highlighting a critical security concern.

---

## How It Works

The implementation in this repository is structured into three main components:

1. **Dataset Preparation**:
   - A set of code snippets with known vulnerabilities is prepared.
   - Contextual information (e.g., author attribution, task framing, prior analysis results) is added to manipulate cognitive heuristics.

2. **LLM Evaluation**:
   - The script `implementation.py` queries a pre-configured LLM (e.g., OpenAI's GPT-4 or other supported models) with the prepared code snippets and their associated contexts.
   - The model's responses are analyzed to determine its susceptibility to the three cognitive heuristics.

3. **Result Analysis**:
   - The results are aggregated to compute heuristic susceptibility rates.
   - Additional code-level analysis is performed to understand the types of vulnerabilities most affected by heuristics.

---

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/your-username/LLM-Cognitive-Heuristics.git
   cd LLM-Cognitive-Heuristics
   ```

2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Set up your API keys for the LLMs you wish to evaluate (e.g., OpenAI GPT-4). Add your API key to an `.env` file:
   ```
   OPENAI_API_KEY=your_openai_api_key
   ```

---

## Usage

The main script for running the experiments is `implementation.py`. Below are the steps to use it:

### 1. Prepare the Dataset
Ensure you have a dataset of code snippets with known vulnerabilities. You can use the sample dataset provided in the `data/` directory or create your own.

### 2. Run the Script
Run the script to evaluate the LLM's susceptibility to cognitive heuristics:
```bash
python implementation.py --model gpt-4 --dataset data/sample_dataset.json --heuristic framing
```

#### Arguments:
- `--model`: The name of the LLM to evaluate (e.g., `gpt-4`, `gpt-3.5`, etc.).
- `--dataset`: Path to the dataset file (in JSON format).
- `--heuristic`: The cognitive heuristic to test (`halo`, `framing`, or `anchoring`).

### 3. Analyze Results
The script will output:
- The model's predictions for each code snippet under the specified heuristic condition.
- A summary of heuristic susceptibility rates.

Results will be saved in the `results/` directory as a JSON file for further analysis.

---

## Example

To evaluate GPT-4 on the sample dataset for the framing effect:
```bash
python implementation.py --model gpt-4 --dataset data/sample_dataset.json --heuristic framing
```

Sample output:
```
Evaluating model: gpt-4
Heuristic: framing
Processing dataset: data/sample_dataset.json
...
Analysis Complete.
Results saved to: results/framing_gpt-4_results.json
```

---

## Repository Structure

```
LLM-Cognitive-Heuristics/
│
├── data/
│   └── sample_dataset.json       # Sample dataset with code snippets and contexts
│
├── results/
│   └── ...                       # Directory for storing evaluation results
│
├── implementation.py             # Main script for running the experiments
│
├── requirements.txt              # Python dependencies
│
├── README.md                     # Project documentation
│
└── .env                          # API keys (not included in the repo)
```

---

## Contributing

Contributions are welcome! If you'd like to improve this implementation or add support for additional LLMs, feel free to submit a pull request. Please ensure your code adheres to the repository's style guidelines.

---

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

---

## Acknowledgments

This repository is an implementation of the paper **[Words Speak Louder Than Code: Investigating Cognitive Heuristics in LLM-Based Code Vulnerability Detection](https://arxiv.org/pdf/2606.30587v1)** by Asif Shahriar, Hongyu Cai, Hadjer Benkraouda, Gang Wang, and Z. Berkay Celik. If you use this code, please consider citing the original paper:

```
@article{shahriar2023words,
  title={Words Speak Louder Than Code: Investigating Cognitive Heuristics in LLM-Based Code Vulnerability Detection},
  author={Shahriar, Asif and Cai, Hongyu and Benkraouda, Hadjer and Wang, Gang and Celik, Z Berkay},
  journal={arXiv preprint arXiv:2606.30587v1},
  year={2023}
}
```

---

## Contact

For any questions or feedback, please feel free to contact us at [your-email@example.com](mailto:your-email@example.com).