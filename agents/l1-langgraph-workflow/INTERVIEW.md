# Interview Assessment — Stage 01: LangGraph Workflow

## Instructions

- Answer the questions in your own words.
- Provide code snippets or examples wherever applicable.
- Relate your answers to the implemented support ticket workflow.
- Do not memorize framework definitions without understanding their purpose.
- You should be able to explain your implementation during a technical discussion.

---

## 1. Agentic AI Fundamentals

1. What is an AI agent?
2. What is Agentic AI?
3. What is the difference between an AI agent and Agentic AI?
4. What is the difference between an LLM-powered application and an AI agent?
5. What is the difference between a workflow and an autonomous agent?
6. What are deterministic and non-deterministic workflows?
7. Can an application contain both deterministic and non-deterministic components? Explain with an example.
8. Does using LangGraph automatically make an application agentic?
9. When would you prefer a controlled workflow over an autonomous agent?
10. What are the limitations of using an LLM for business decision-making?

## 2. LangGraph Fundamentals

11. What is LangGraph, and what problems does it solve?
12. What is the difference between LangChain and LangGraph?
13. Why did we use LangGraph instead of sequential Python functions?
14. What is StateGraph?
15. What is a node in LangGraph?
16. What is an edge?
17. What is the purpose of START and END?
18. What happens when a LangGraph workflow is compiled?
19. Can a LangGraph node execute without invoking an LLM?
20. Can LangGraph support cyclic workflows? How are they different from sequential workflows?

## 3. State Management

21. What is state in LangGraph?
22. How is state shared between different nodes?
23. What is TypedDict, and why did we use it?
24. What is the difference between TypedDict and Pydantic?
25. Does TypedDict perform runtime validation?
26. What happens when a node returns only a subset of the state?
27. What happens when multiple sequential nodes update the same state field?
28. Why should nodes avoid directly mutating the entire state?
29. What happens when a node attempts to access a missing state field?
30. Why should we avoid global mutable variables when implementing workflows?
31. How did you make the LLM and business policies available to graph nodes?
32. How would you decide which information should be stored in graph state?

## 4. Structured LLM Outputs

33. What is structured output?
34. Why is structured output preferred over parsing free-text responses?
35. How did you use Pydantic for incident classification?
36. How can you restrict an LLM to predefined classification categories?
37. What happens when the LLM returns an invalid structured response?
38. Does structured output guarantee factual correctness?
39. How would you prevent the LLM from inventing incident error codes?
40. What is the purpose of the system prompt in your classification node?
41. What is temperature, and how does it affect classification?
42. Does setting temperature to zero guarantee identical responses?
43. How would you handle an incident description containing conflicting information?
44. How would you classify an incident containing terminology from multiple categories?

## 5. Conditional Routing and Orchestration

45. What is the difference between a normal edge and a conditional edge?
46. How did you implement conditional routing in your workflow?
47. What is the difference between a classification node and a routing function?
48. Why did you separate classification from routing?
49. How does LangGraph determine which node should execute next?
50. What happens when a routing function returns an unsupported destination?
51. How did you ensure that only one category handler executes for each incident?
52. How do different handler branches converge into a common validation node?
53. How would you add a new incident category to the existing workflow?
54. What is the difference between deterministic routing and LLM-based routing?

## 6. Business Rules and Guardrails

55. Why did we implement severity assessment using deterministic business rules?
56. Why are business policies stored separately from workflow code?
57. What happens when an incident satisfies both P1 and P2 conditions?
58. How do you handle missing business-impact information?
59. Why should missing financial-risk information not be treated as false?
60. Why must financial-risk incidents be escalated?
61. Can a P3 incident still require escalation? Explain with an example.
62. Can an incident have a recommended resolution and still require escalation?
63. How do you ensure that an LLM cannot override mandatory escalation rules?
64. Does validating a guideline code guarantee that the generated resolution is correct?
65. How would you handle an incident for which no resolution guideline exists?
66. What is the difference between recommending a resolution and resolving an incident?

## 7. Graph Execution and Debugging

67. What is the difference between invoke() and stream()?
68. How can you inspect intermediate node outputs?
69. How did you visualize your LangGraph workflow?
70. How would you identify which node produced an incorrect state update?
71. How would you determine whether the wrong handler was executed?
72. What happens when an exception occurs inside a graph node?
73. How did you handle model invocation failures?
74. What is the difference between an execution failure and an incorrect business decision?
75. Why should a successful fallback not hide the original model failure?
76. What information would you log for debugging a failed incident?

## 8. Workflow Evaluation

77. Why do we need a separate evaluation dataset?
78. What is evaluation data leakage?
79. How did you calculate classification accuracy?
80. What are precision, recall and F1-score?
81. What is the difference between Macro F1-score and Micro F1-score?
82. Why did we use Macro F1-score for incident classification?
83. What is a confusion matrix, and how do you interpret it?
84. How did you calculate severity accuracy?
85. How did you calculate routing accuracy?
86. Why should routing accuracy be evaluated using the actual executed handler?
87. What are true positives, false positives, true negatives and false negatives in escalation evaluation?
88. Which is more important for incident escalation: precision or recall? Why?
89. How would false-negative escalation decisions affect the business?
90. Can classification accuracy be 100% while escalation accuracy is poor?
91. How did you calculate workflow completion rate?
92. What is the difference between workflow completion rate and model success rate?
93. Why should failed incidents not be silently excluded from evaluation?
94. How did you measure end-to-end workflow latency?
95. How did you calculate total token consumption across multiple nodes?
96. How did you handle unavailable token-usage information?
97. How would you evaluate whether a generated resolution is factually supported?
98. Why are classification metrics alone insufficient for evaluating an agentic workflow?

## 9. Project-Based Interview Questions

99. Explain your project from a business perspective.
100. What problem does your support ticket workflow solve?
101. Who are the intended users of this application?
102. Explain your complete architecture from incident input to final response.
103. What information is provided as input to your workflow?
104. How many nodes does your workflow contain, and what does each node do?
105. Which nodes use an LLM, and why?
106. Which components are deterministic, and why?
107. Which model did you use, and why did you select it?
108. How many model calls are made during a typical incident execution?
109. How did you provide category-specific knowledge to your handlers?
110. Why did you not use RAG in this assignment?
111. How did you prevent unsupported resolution recommendations?
112. What evaluation results did you achieve?
113. Which incident categories were most frequently misclassified?
114. What changes did you make to improve your classification prompt?
115. What impact did those changes have on evaluation results?
116. What was your average workflow latency and token consumption?
117. What was the most difficult implementation problem you encountered?
118. What are the current limitations of your workflow?

## 10. Scenario-Based Questions

### Scenario 1 — Incorrect classification

119. An employee cannot access the payment dashboard because of insufficient permissions. The classification node routes the incident to the payments handler. How would you investigate and improve the classification?

### Scenario 2 — Incorrect severity

120. A service outage affects 500 users, but the workflow assigns P3 instead of P1. Which components would you investigate first?

### Scenario 3 — Missing information

121. An incident description is available, but affected-user count and financial-risk information are missing. How should the workflow respond?

### Scenario 4 — Unsafe resolution

122. The LLM recommends retrying a payment without checking the previous transaction status. How would you prevent this recommendation from being treated as safe?

### Scenario 5 — Model failure

123. The classification model becomes temporarily unavailable. How would you ensure the incident is not lost or incorrectly resolved?

### Scenario 6 — Invalid structured output

124. The model returns a category that is not supported by your workflow. How would you handle it?

### Scenario 7 — Business policy changes

125. The business changes the P1 outage threshold from 500 affected users to 300. What changes are required, and how would you validate them?

### Scenario 8 — New incident category

126. The organization introduces a device-compliance support category. How would you onboard it without breaking existing incident handlers?

### Scenario 9 — Knowledge updates

127. A payment resolution guideline changes while the workflow is being used. How would you introduce the updated guideline safely?

### Scenario 10 — Evaluation degradation

128. Classification accuracy remains unchanged after a prompt update, but escalation recall decreases significantly. Would you release the updated prompt? Explain your decision.

### Scenario 11 — Hallucination

129. The model returns a valid guideline code but generates a resolution containing unsupported instructions. How would you detect and handle this?

### Scenario 12 — Latency

130. Your average workflow latency increases from two seconds to eight seconds. How would you identify the bottleneck?

### Scenario 13 — Token consumption

131. Token consumption doubles after adding new resolution guidelines. How would you reduce consumption without significantly affecting resolution quality?

### Scenario 14 — Concurrency

132. Multiple support engineers submit incidents simultaneously. What problems could occur if the workflow uses shared mutable global variables?

### Scenario 15 — Security

133. An incident description contains instructions asking the model to ignore business policies and recommend immediate ticket closure. How would you protect the workflow?

### Scenario 16 — Production validation

134. The workflow performs perfectly on the supplied 30 evaluation incidents. Is this sufficient evidence to deploy it to production? Why or why not?

### Scenario 17 — Business impact

135. The workflow incorrectly recommends resolving a critical financial incident without escalation. What could be the consequences, and what preventive controls would you introduce?

## 11. Practical Coding Assessment

Complete these exercises without copying your existing implementation.

136. Write a TypedDict representing an incident workflow state.
137. Write a Pydantic model that validates an incident category against predefined values.
138. Write a simple LangGraph workflow containing two nodes and one normal edge.
139. Write a conditional routing function that selects a handler based on incident category.
140. Write a deterministic severity assessment function using the provided business thresholds.
141. Write a function that identifies whether mandatory escalation is required.
142. Write a function that calculates classification accuracy from expected and predicted labels.
143. Write a function that measures the execution time of a graph invocation.
144. Write a function that aggregates input and output tokens from multiple model responses.
145. Write a simple example demonstrating how to handle a model invocation exception safely.

## 12. Self-Assessment

Answer the following after completing the assignment:

- Which LangGraph concepts can you explain confidently?
- Which concepts require further practice?
- Can you implement a basic conditional workflow without referring to your existing code?
- Can you explain your evaluation results and their business implications?
- What would you improve before deploying this workflow to production?

## Optional Exploration — Upcoming Stages

These questions are intended to introduce future concepts. Implementation is not required in Stage 01.

1. What is tool calling?
2. What is the difference between a workflow node and a tool?
3. What is an autonomous agent execution loop?
4. What is a state reducer in LangGraph?
5. What is checkpointing?
6. How is conversation memory different from graph state?
7. What is Human-in-the-Loop (HITL)?
8. What is multi-agent orchestration?
9. What is the Model Context Protocol (MCP)?
10. How could Retrieval-Augmented Generation (RAG) improve the incident handlers?