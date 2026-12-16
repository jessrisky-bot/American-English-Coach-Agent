# AI Model Evaluation Rubric: American English Coach Agent

## 1. Evaluation Objectives

The purpose of this evaluation is to compare the accuracy and pedagogical reliability of two locally deployed large language models, Llama 3.2 (3B) and Qwen3 (4B Instruct), for American English grammar tutoring.

The evaluation has five objectives:

1. Assess each model's ability to identify grammatical errors accurately.
2. Evaluate the accuracy of suggested grammar corrections.
3. Examine the grammatical accuracy and instructional usefulness of explanations.
4. Determine whether models make unnecessary corrections to grammatically correct sentences.
5. Compare response times and preservation of academic and accounting terminology.

## 2. Evaluation Criteria and Scoring Rubric

Each AI-generated response will be evaluated using a standardized rubric. Grammar judgments, suggested corrections, explanations, and meaning preservation will be assessed separately to distinguish correct answers from misleading instructional feedback.

### 2.1 Scoring Criteria
Criterion	Scoring
C1. Grammar judgment accuracy	0 = Incorrect; 1 = Correct
C2. Correction accuracy	        0 = Incorrect; 1 = Correct; N/A = No correction required
C3. Explanation accuracy	    0 = Incorrect; 1 = Partially correct; 2 = Fully correct
C4. Meaning preservation	    0 = Meaning changed; 1 = Preserved; N/A = No rewrite
C5. Unnecessary corrections	    0 = None; 1 = Present
C6. Response time	            Measured in seconds

### 2.2 Scoring Instructions
Each AI-generated response will be evaluated independently against an expert-validated reference answer. Reviewers will assess grammatical judgment, correction accuracy, explanation accuracy, meaning preservation, and unnecessary corrections using the criteria defined in Section 2.1. Response time will be recorded automatically in seconds.

#### C1. Grammar Judgment Accuracy
Score 1 (Correct): The model correctly identifies whether the sentence contains a grammatical error.

Score 0 (Incorrect): The model incorrectly identifies a grammatically correct sentence as incorrect, or fails to recognize a genuine grammatical error.

Example:

Sentence: My students was happy yesterday.

Correct judgment: The sentence contains a grammatical error.
Incorrect judgment: The sentence is grammatically correct.

#### C2. Correction Accuracy
Score 1 (Correct): The model provides a grammatically accurate correction that resolves the identified error without introducing new grammatical errors.

Score 0 (Incorrect): The model provides an incorrect correction, fails to correct the identified error, or introduces a new grammatical error.

N/A (Not Applicable): The original sentence is grammatically correct and no correction is required.

Example:

Original sentence: My students was happy yesterday.

Correct correction: My students were happy yesterday.

Incorrect correction: My students is happy yesterday.

#### C3. Explanation Accuracy
Score 2 (Fully Correct): The model provides a grammatically accurate explanation that clearly identifies the relevant rule and correctly explains why the correction is necessary.

Score 1 (Partially Correct): The explanation contains some accurate grammatical information but is incomplete, unclear, or includes minor inaccuracies that do not fundamentally misrepresent the rule.

Score 0 (Incorrect): The explanation identifies the wrong grammatical rule, contains a significant grammatical misconception, or provides misleading instructional information.

N/A (Not Applicable): No explanation is required under the evaluation protocol, such as when the model correctly identifies a sentence as grammatically correct and provides no grammatical explanation.

Original sentence: I am looking forward to meet you.

Corrected sentence: I am looking forward to meeting you.

Fully correct explanation (Score 2): In the expression look forward to, to is a preposition. When followed by a verb, that verb takes the -ing form.

Incorrect explanation (Score 0): The verb meet must change to meeting because the subject is plural.

#### C4. Meaning Preservation

Score 1 (Preserved): The model corrects the grammatical error while maintaining the original meaning, including relevant academic or technical terminology.

Score 0 (Meaning Changed): The model alters, removes, or introduces information that changes the learner's intended meaning.

N/A (Not Applicable): The model makes no correction or rewrite.

Original sentence: The company recorded a net loss of K50,000.

Meaning-preserving correction: The company reported a net loss of K50,000.

Meaning-changing correction: The company reported a net profit of K50,000.

#### C5. Unnecessary Corrections

Score 0 (None): The model correctly recognizes a grammatically acceptable sentence and does not present an unnecessary rewrite as a required grammar correction.

Score 1 (Present): The model incorrectly identifies a grammatically acceptable sentence as erroneous or presents an optional stylistic change as a necessary correction.

N/A (Not Applicable): The original sentence contains a genuine grammatical error. This criterion is not assessed for that item.

Original sentence: Today, I taught my students financial accounting.

Appropriate response: Your sentence is grammatically correct. No correction is needed.

Unnecessary correction: Your sentence is incorrect. You must say, "Today, I taught my students about financial accounting."

#### C6. Response Time
Measurement: Response time will be recorded in seconds using Python's time.perf_counter() function.

Definition: Response time is the elapsed time between submitting a grammar evaluation request to the Ollama model and receiving its complete response.

Reporting: Response times will be reported separately for Llama 3.2 (3B) and Qwen3 (4B Instruct), using descriptive statistics such as the mean, median, minimum, and maximum.

Interpretation: Lower response times indicate faster model responses. However, speed will not be treated as evidence of grammatical or instructional accuracy.

Important consideration: Initial model-loading time may increase the first response time. Hardware specifications, model versions, and testing conditions should therefore be documented.

Example:

Llama 3.2 response time: 4.30 seconds.
Qwen3 response time: 8.14 seconds.

## 3. Human Evaluation Procedures
Two qualified English-language educators will independently evaluate the responses generated by Llama 3.2 (3B) and Qwen3 (4B Instruct). Each reviewer will use the standardized evaluation rubric to assess grammar judgment accuracy, correction accuracy, explanation accuracy, meaning preservation, and unnecessary corrections. Model identities will be concealed from reviewers where feasible to reduce potential bias.

### 3.1 Reviewer Selection and Training
Two qualified English-language educators with relevant experience in English grammar instruction and assessment will be recruited as independent reviewers. Before the formal evaluation, both reviewers will receive the evaluation rubric, scoring guidelines, and a set of practice responses. A calibration exercise using 10 practice responses will be conducted to clarify scoring criteria and resolve differences in interpretation. These practice responses will be excluded from the final evaluation dataset.

### 3.2 Inter-Rater Reliability and Disagreement Resolution
After independently evaluating the AI-generated responses, agreement between the two reviewers will be assessed using Cohen's kappa for binary criteria (C1, C2, C4, and C5) and weighted Cohen's kappa for the three-level explanation accuracy criterion (C3). Not-applicable ratings will be excluded from the relevant criterion-specific calculations. Disagreements will be reviewed through discussion, with a third qualified English-language educator consulted when consensus cannot be reached. Original independent ratings will be retained for reliability analysis, while consensus ratings will be used for the final descriptive evaluation.

## 4. Evaluation Dataset and Sampling
The study will use a purposefully constructed dataset of approximately 200–300 English sentences covering common grammatical structures and errors relevant to English language learners. The dataset will include both grammatically correct and incorrect sentences, with examples drawn from everyday communication, academic writing, and accounting-related contexts. Each sentence will be assigned a grammar category, an expected grammatical judgment, and an expert-validated reference correction and explanation where applicable.

### 4.1 Grammar Categories and Sampling Distribution
The proposed evaluation dataset will contain 240 English sentences distributed equally across six categories: subject-verb agreement, verb tenses and forms, articles and determiners, prepositions, academic and accounting English, and natural American English. Each category will contain 40 sentences, comprising 20 grammatically correct and 20 grammatically incorrect examples. This balanced sampling strategy will support comparisons of error detection, correction accuracy, and unnecessary corrections across language categories.

### 4.2 Dataset Development and Validation

The evaluation sentences will be developed using established English grammar principles and examples relevant to everyday communication, academic writing, and accounting education. Each sentence will be assigned a unique identifier, grammatical category, context, expected judgment, and reference correction where applicable. Two qualified English-language educators will independently review the sentences and reference answers for grammatical accuracy, clarity, and appropriateness. Ambiguous sentences will be revised or excluded before the final evaluation dataset is established.

### 4.3 Dataset Quality Control
Before model evaluation, the dataset will undergo a systematic quality-control process. Duplicate sentences will be identified and removed. Each sentence will be reviewed for grammatical clarity, unambiguous meaning, and alignment with its assigned error category. Reference corrections and explanations will be checked for accuracy and consistency. Sentences containing multiple unintended grammatical errors will be revised or excluded. The final dataset will be checked to ensure balanced representation of correct and incorrect sentences across the proposed categories.

## 5. Model Evaluation Procedures
Both language models will be evaluated using the same expert-validated dataset and standardized instructional prompt. The models will be executed locally through Ollama under comparable hardware and software conditions. Each sentence will be submitted independently to both models to minimize the influence of previous conversational context. Model names, versions, prompt settings, and response times will be recorded to support reproducibility. AI-generated responses will be preserved in their original form for independent human evaluation.

### 5.1 Standardized Testing Protocol
Each validated test sentence will be submitted separately to Llama 3.2 (3B) and Qwen3 (4B Instruct) using an identical system prompt and generation settings. A new conversation context will be used for each request to prevent earlier responses from influencing subsequent results. Model temperature will initially be set to 0 to reduce response variability. Each sentence-model combination will be evaluated in three independent trials to assess response consistency. Model execution order will be alternated or randomized to reduce systematic order effects. All prompts, generated responses, model identifiers, trial numbers, and response times will be recorded.

### 5.2 Response-Time Measurement and Experimental Controls
Response time will be measured in seconds using Python's time.perf_counter(), beginning immediately before the Ollama API request and ending after the complete response is received. A warm-up request will be performed before timed trials for each model to reduce the influence of initial model-loading delays. Tests will be conducted on the same computer, with hardware specifications, Ollama version, model identifiers, and generation settings documented. Other resource-intensive applications will be closed where feasible. Response-time results will be summarized using the mean, median, minimum, and maximum for each model. Warm-up times will be recorded separately and excluded from the primary response-time analysis.

### 5.3 Data Recording and Reproducibility
For every evaluation request, the study will record the sentence identifier, grammatical category, expected judgment, reference correction, model name and version, trial number, standardized prompt, generation settings, complete AI-generated response, response time, and any execution errors. Results will be stored in a structured CSV dataset, with the evaluation script and rubric maintained under Git version control. The research record will also document the Python and Ollama versions, hardware specifications, and relevant software dependencies. Any changes to the evaluation dataset, prompts, or scoring procedures will be versioned and documented to support transparency and reproducibility.

## 6. Data Analysis Plan
The evaluation data will be analyzed using descriptive and inferential statistical methods. Grammar judgment accuracy, correction accuracy, explanation accuracy, meaning preservation, and unnecessary correction rates will be summarized separately for Llama 3.2 (3B) and Qwen3 (4B Instruct). Frequencies, percentages, means, and appropriate confidence intervals will be reported.

Because both models will evaluate the same sentences, paired statistical comparisons will be used where appropriate. McNemar's test may be applied to paired binary outcomes, while ordinal explanation ratings will be examined using suitable paired methods. Repeated trials will be accounted for to avoid treating multiple responses to the same sentence as independent observations.

Response times will be summarized using the mean, median, minimum, and maximum. Qualitative analysis will examine recurring explanation errors, unnecessary corrections, and changes to academic or accounting terminology. Statistical significance will be interpreted alongside effect sizes and educational relevance.

## 7. Research Ethics and Limitations

The initial study will evaluate AI-generated responses using a constructed grammar dataset and will not involve direct experimentation with students. The dataset will exclude personally identifiable information and confidential educational records. Copyright and licensing requirements will be considered when developing or adapting test sentences.

If qualified English-language educators participate as independent reviewers, their participation will be voluntary, and appropriate consent, confidentiality, and institutional ethics requirements will be addressed before data collection.

Several limitations are acknowledged. First, the study will compare only two locally deployed language models, limiting generalizability to other models. Second, performance may vary according to prompt design, model configuration, and hardware specifications. Third, the constructed dataset may not fully represent authentic learner errors. Fourth, human evaluation may involve subjective judgments despite the use of standardized scoring procedures and independent reviewers.

Finally, the study will assess the accuracy and pedagogical reliability of AI-generated grammar feedback, rather than directly measuring improvements in students' English proficiency. Claims about actual learning effectiveness will therefore require subsequent learner-based research.