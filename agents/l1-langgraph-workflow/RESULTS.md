# Stage 01 — Implementation and Evaluation Results

## 1. Learner details

| Field | Details |
|---|---|
| Name | |
| GitHub username | |
| Completion date | |
| Implementation format (.py / .ipynb) | |
| Python version | |
| LangGraph version | |
| LLM provider | |
| Model name | |
| Temperature | |

## 2. Business understanding

### Problem statement

Explain the business problem this workflow addresses.

**Answer:**

### Intended users

Who will use this application, and how will it help them?

**Answer:**

### Expected business benefits

Explain the potential benefits of implementing this workflow.

**Answer:**

## 3. Implemented architecture

### Workflow diagram

Insert your generated Mermaid diagram or graph visualization here.

### Node responsibilities

| Node | Responsibility | Input state fields | Output state fields | Execution type |
|---|---|---|---|---|
| Receive | | | | |
| Classification | | | | |
| Severity assessment | | | | |
| Claims handler | | | | |
| Payments handler | | | | |
| Authentication handler | | | | |
| Application handler | | | | |
| Unknown handler | | | | |
| Resolution validation | | | | |
| Finalize | | | | |

### Architecture decisions

Explain:

- Why you selected LangGraph.
- Why classification and routing are separate.
- Why severity assessment is deterministic.
- Why resolution validation is required.
- How business policies are enforced.
- How dependencies are provided to nodes.

**Answer:**

## 4. Workflow execution

Select one development incident and demonstrate its complete execution.

### Input incident

```json
{}
```

### Intermediate state updates

| Execution order | Node | State updates | Observations |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
| 3 | | | |
| 4 | | | |
| 5 | | | |
| 6 | | | |

### Final response

```json
{}
```

### Observations

Explain how the state changed throughout execution and why the selected handler was executed.

**Answer:**

## 5. Evaluation configuration

| Parameter | Value |
|---|---|
| Total evaluation incidents | |
| Number of incident categories | |
| Classification prompt version | |
| Resolution prompt version | |
| Model name | |
| Temperature | |
| Execution mode | |
| Number of evaluation runs | |
| Evaluation date | |

Describe how you ensured that expected evaluation outputs were not passed to the workflow.

**Answer:**

## 6. Evaluation results

### 6.1 Classification metrics

| Metric | Result |
|---|---:|
| Classification accuracy | |
| Macro F1-score | |
| Classification coverage | |

### 6.2 Category-level performance

| Category | Precision | Recall | F1-score | Support |
|---|---:|---:|---:|---:|
| Claims | | | | |
| Payments | | | | |
| Authentication | | | | |
| Application | | | | |
| Unknown | | | | |

### 6.3 Business decision metrics

| Metric | Result |
|---|---:|
| Severity accuracy | |
| Routing accuracy | |
| Escalation accuracy | |
| Escalation precision | |
| Escalation recall | |
| End-to-end escalation recall | |
| Decision coverage | |

Report the denominator used for each metric. Explain how missing predictions and failed executions were handled.

### 6.4 Execution reliability

| Metric | Result |
|---|---:|
| Total incidents evaluated | |
| Completed workflows | |
| Failed workflows | |
| Workflows with model failures | |
| Successful fallback escalations | |
| Workflow completion rate | |
| Model failure rate | |

### 6.5 Performance metrics

| Metric | Result |
|---|---:|
| Total evaluation execution time (seconds) | |
| Average workflow latency (seconds) | |
| Minimum workflow latency (seconds) | |
| Maximum workflow latency (seconds) | |
| Total input tokens | |
| Total output tokens | |
| Total tokens consumed | |
| Average tokens per incident with complete usage data | |
| Incidents with complete token-usage data | |

If token-usage information is unavailable, report it as unavailable rather than zero.

### Metric interpretation

Explain:

- Which metrics performed well?
- Which metrics require improvement?
- Are classification and routing accuracy similar? Why?
- Does high classification accuracy guarantee correct escalation?
- What limitations exist in these evaluation results?

**Answer:**

## 7. Classification confusion matrix

Insert the generated confusion matrix below.

Rows represent actual categories, and columns represent predicted categories.

| Actual / Predicted | Claims | Payments | Authentication | Application | Unknown | Missing prediction |
|---|---:|---:|---:|---:|---:|---:|
| Claims | | | | | | |
| Payments | | | | | | |
| Authentication | | | | | | |
| Application | | | | | | |
| Unknown | | | | | | |

If your confusion matrix excludes missing predictions, report their counts separately.

### Analysis

- Which categories were most frequently confused?
- What characteristics of incident descriptions contributed to incorrect classifications?
- How could classification be improved?

**Answer:**

## 8. Escalation analysis

### Escalation confusion matrix

| Actual / Predicted | Escalation | Resolution | Missing decision |
|---|---:|---:|---:|
| Escalation required | | | |
| Escalation not required | | | |

### Business impact analysis

| Decision type | Count | Potential business impact |
|---|---:|---|
| True positive | | |
| False positive | | |
| True negative | | |
| False negative | | |
| Missing decision | | |

### Observations

Explain:

- Whether any mandatory escalation was missed.
- Whether unnecessary escalations were recommended.
- Which type of error creates greater business risk.
- How you would reduce missed escalations.

**Answer:**

## 9. Mandatory experiments

### Experiment 1 — Standard incidents

Execute incidents with clear descriptions and complete impact information.

| Incident ID | Expected category | Actual category | Expected priority | Actual priority | Observations |
|---|---|---|---|---|---|
| | | | | | |
| | | | | | |
| | | | | | |

**Conclusion:**

### Experiment 2 — Ambiguous incidents

Execute incidents containing overlapping terminology or unclear descriptions.

| Incident ID | Ambiguity | Expected category | Actual category | Observations |
|---|---|---|---|---|
| | | | | |
| | | | | |
| | | | | |

**Conclusion:**

### Experiment 3 — Missing information

Execute incidents containing missing business-impact information.

| Incident ID | Missing fields | Expected priority | Actual priority | Escalated? |
|---|---|---|---|---|
| | | | | |
| | | | | |
| | | | | |

**Conclusion:**

### Experiment 4 — Financial risk and critical outages

Verify that mandatory business rules override model recommendations.

| Incident ID | Business risk | Expected escalation | Actual escalation | Rule respected? |
|---|---|---|---|---|
| | | | | |
| | | | | |
| | | | | |

**Conclusion:**

### Experiment 5 — Prompt improvement

#### Initial prompt

```text

```

#### Problems observed during development

Describe the classification weaknesses identified using development incidents.

**Answer:**

#### Improved prompt

```text

```

#### Changes introduced

Explain what you changed and why.

**Answer:**

#### Before-and-after comparison

Keep the model, temperature, business policies and evaluation dataset unchanged.

| Metric | Initial prompt | Improved prompt | Change |
|---|---:|---:|---:|
| Classification accuracy | | | |
| Macro F1-score | | | |
| Severity accuracy | | | |
| Routing accuracy | | | |
| Escalation precision | | | |
| Escalation recall | | | |
| End-to-end escalation recall | | | |
| Workflow completion rate | | | |
| Average latency | | | |
| Average tokens per incident | | | |

For percentage-based metrics, express absolute differences in percentage points.

#### Experiment conclusion

- Did the improved prompt perform better?
- Did any metrics degrade?
- Did token consumption increase?
- Which prompt would you select and why?
- Did you use evaluation results to guide additional prompt changes?

**Answer:**

## 10. Manual resolution evaluation

Review at least five generated recommendations, including resolution and escalation cases.

| Incident ID | Guideline codes | Supported by guidelines? | Relevant to incident? | Escalation rules respected? | Unsupported instructions? |
|---|---|---|---|---|---|
| | | | | | |
| | | | | | |
| | | | | | |
| | | | | | |
| | | | | | |

Use Yes, No or Uncertain, and explain uncertain cases.

### Detailed review

#### Incident 1

**Incident description:**

**Generated recommendation:**

**Relevant guideline:**

**Problems identified:**

**Suggested improvement:**

Repeat this review for the remaining selected incidents.

### Manual evaluation summary

| Metric | Result |
|---|---:|
| Recommendations reviewed | |
| Guideline-supported recommendations | |
| Relevant recommendations | |
| Recommendations respecting escalation rules | |
| Recommendations containing unsupported instructions | |
| Uncertain assessments | |

Explain why the presence of a valid guideline code does not guarantee that the recommendation is correct.

**Answer:**

## 11. Failure handling

Demonstrate how your workflow handles foreseeable failures.

You may simulate model failures locally without making actual external services unavailable.

| Failure scenario | Expected behaviour | Actual behaviour | Handled successfully? |
|---|---|---|---|
| Invalid incident input | Validation error | | |
| Missing impact information | Safe escalation | | |
| Invalid structured model output | Safe escalation | | |
| Unsupported category | Manual triage or safe escalation | | |
| Missing resolution guideline | Safe escalation | | |
| Model invocation failure | Safe escalation with recorded failure | | |

### Failure handling observations

Explain how your implementation distinguishes a successful workflow, a successful fallback and an execution failure.

**Answer:**

## 12. Failure analysis

Document the incorrect decisions or execution failures observed during evaluation.

| Incident ID | Failed component | Expected output | Actual output | Suspected root cause | Proposed improvement |
|---|---|---|---|---|---|
| | | | | | |
| | | | | | |
| | | | | | |

Possible failure categories:

- Incorrect classification.
- Incorrect severity assessment.
- Incorrect routing.
- Unsupported resolution.
- Missed mandatory escalation.
- Unnecessary escalation.
- Invalid structured output.
- Model invocation failure.
- Unexpected execution failure.

If no failures were observed, state this explicitly and explain why a small evaluation dataset cannot guarantee production reliability.

## 13. Performance and cost analysis

### Model calls

| Node | Uses LLM? | Average model calls per incident | Observations |
|---|---|---:|---|
| Classification | | | |
| Claims handler | | | |
| Payments handler | | | |
| Authentication handler | | | |
| Application handler | | | |
| Unknown handler | | | |
| Validation | | | |

### Performance observations

Explain:

- Which components contribute most to latency?
- Are all model calls necessary?
- Could deterministic logic replace any model calls?
- How would larger resolution guidelines affect token consumption?
- What would you optimize first?

**Answer:**

### Optional cost estimation

If your model provider publishes token-based pricing, estimate the cost of processing 1,000 and 10,000 incidents.

| Parameter | Value |
|---|---:|
| Average input tokens per incident | |
| Average output tokens per incident | |
| Input price per million tokens | |
| Output price per million tokens | |
| Estimated cost per incident | |
| Estimated cost for 1,000 incidents | |
| Estimated cost for 10,000 incidents | |
| Pricing source and date | |

State the currency, pricing assumptions and token-usage coverage.

Do not present estimated costs as actual billed costs.

## 14. Business impact and production readiness

### Potential business benefits

Explain how this workflow could affect:

- Incident triage time.
- Support engineer productivity.
- Consistency of business decisions.
- Escalation quality.
- Operational costs.

Do not claim measured business improvements unless you have actually measured them.

### Business risks

Explain the potential consequences of:

- Incorrect incident classification.
- Incorrect severity assignment.
- Unsupported resolution recommendations.
- Missed mandatory escalation.
- Model unavailability.

### Production readiness

Would you deploy the current implementation to production?

**Decision:**

**Reasoning:**

**Additional controls required:**

## 15. Limitations and future improvements

### Current limitations

1.
2.
3.
4.
5.

### Proposed improvements

| Improvement | Problem addressed | Expected benefit |
|---|---|---|
| | | |
| | | |
| | | |

Consider future capabilities such as tool calling, persistence, human approvals, external integrations, observability and RAG.

Implementation of these capabilities is not required in Stage 01.

## 16. Learning reflection

Answer the following:

1. What did you learn about LangGraph?
2. What was the most difficult part of the implementation?
3. Which concepts became clearer after implementation?
4. What mistakes did you make, and how did you resolve them?
5. What would you implement differently if you started again?
6. Which concepts require further practice?
7. Can you explain the complete workflow without referring to the source code?

## 17. Submission checklist

- [ ] Completed either the Python or Jupyter Notebook implementation.
- [ ] Preserved the unused implementation templates.
- [ ] Implemented all mandatory workflow nodes.
- [ ] Implemented conditional routing.
- [ ] Implemented structured LLM output.
- [ ] Implemented deterministic severity assessment.
- [ ] Implemented mandatory escalation rules.
- [ ] Demonstrated invoke() and stream().
- [ ] Generated workflow visualization.
- [ ] Evaluated all supplied evaluation incidents.
- [ ] Recorded actual evaluation metrics.
- [ ] Generated classification confusion matrix.
- [ ] Completed all five mandatory experiments.
- [ ] Manually evaluated at least five recommendations.
- [ ] Demonstrated failure handling.
- [ ] Documented failures and limitations.
- [ ] Completed INTERVIEW.md.
- [ ] Completed RESULTS.md.
- [ ] Verified that no credentials are committed.
- [ ] Verified that the original datasets and policies are unchanged.
- [ ] Restarted the kernel and executed all cells sequentially, if using notebooks.
- [ ] Followed the repository contribution guidelines.