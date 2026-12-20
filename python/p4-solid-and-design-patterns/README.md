# P4 — SOLID Principles and Design Patterns

**Duration:** 2–3 hours | **Marks:** 100 | **Python:** 3.11+

## Scenario

An enterprise IT support application must use multiple AI model providers. Today it uses fast and quality mock models; tomorrow it may need a legacy client or a new provider. Build a service that can select, create and invoke a provider without coupling business logic to its implementation.

All providers in this assignment are deterministic simulations. No real model calls, framework, network, API keys or paid services.

## How to complete

- CONCEPTS.md: ten questions (20 marks).
- PREDICT_OUTPUT.md: five predictions with reasoning (20 marks).
- debugging.py: four independent exercises (20 marks).
- assessment.py **or** assessment.ipynb: seven practical tasks (40 marks). Leave the unused alternative unchanged.
- Use the standard library only. Jupyter is optional. Complete the TODOs instead of hardcoding the sample report. Keep the supplied data classes and legacy client unchanged.
- Open the notebook in this assignment directory, execute setup, then complete each task and its verification cells. For the script, implement the TODOs and add verification calls before running `python assessment.py` from this directory. The unfinished starter deliberately raises NotImplementedError.
- Run each debugging exercise independently after fixing it. Automated tests are not mandatory; demonstrate correctness, edge cases and explain design choices.

## Architecture and responsibilities

```text
ModelService
  |-- injected SelectionStrategy -> provider name
  |-- injected ProviderFactory    -> ModelProvider
                                         |-- FastProvider
                                         |-- QualityProvider
                                         |-- LegacyProviderAdapter -> LegacyTextClient
```

The request/response data classes and the mock legacy client are supplied. A factory registers constructors; a strategy decides the provider name; a service coordinates the operation; an adapter translates an incompatible interface. Keep these responsibilities separate.

## Practical tasks (40 marks)

### Task 1 — Provider abstraction (4 marks)

Define a minimal abstract ModelProvider class using ABC and @abstractmethod. Its generate(prompt: str) -> str method is the shared contract. An incomplete provider must not be instantiable. Provider implementations receive nonblank strings from the service. Do not add embedding, token counting or other unrelated methods.

### Task 2 — Concrete mock providers (6 marks)

Implement FastProvider and QualityProvider as interchangeable ModelProvider subclasses. FastProvider.generate returns 'FAST: ' followed by the supplied prompt; QualityProvider.generate returns 'QUALITY: ' followed by the supplied prompt. Preserve the prompt exactly; neither makes a network call. Do not add provider-specific branching to the base abstraction.

### Task 3 — Legacy adapter (5 marks)

LegacyTextClient is a supplied, simulated external client. It has complete(text) returning a dictionary with an answer key, rather than generate(prompt) returning a string. Implement LegacyProviderAdapter using composition: accept the client in the constructor and translate generate(prompt) into the client's complete call and extract its answer. Do not modify LegacyTextClient or duplicate its prefix logic.

### Task 4 — Registry-based provider factory (7 marks)

Give every ProviderFactory its own registry of names to zero-argument constructors (callables returning ModelProvider). Implement register and create. Names are nonempty strings and match exactly (case-sensitive). Reject blank names, duplicate names and non-callable creators with ValueError. create must raise KeyError for unknown names, invoke the stored creator on every call, and return the resulting provider. If a creator returns something other than a ModelProvider, raise TypeError. Do not hardcode provider names or make the registry a class variable.

### Task 5 — Selection strategies (6 marks)

Define an abstract SelectionStrategy.select(request: ModelRequest) -> str method. Implement PriorityStrategy: P1/P2 select 'quality', P3/P4 select 'fast'. Implement FixedProviderStrategy: always return the configured, nonblank provider name supplied in its constructor; blank names raise ValueError. Strategies receive valid ModelRequest instances and return provider names only. They do not create or call providers.

### Task 6 — Model service with dependency injection (7 marks)

Inject a ProviderFactory and SelectionStrategy through the ModelService constructor. In run, reject blank or non-string prompts and invalid priorities (only P1–P4) with ValueError before selecting a provider. Use the strategy to select a name, use the factory to create the provider, call generate with the original prompt, and return ModelResponse(request_id, provider, text). Preserve the request object; propagate unknown provider names and provider errors instead of silently swallowing them. Do not instantiate concrete providers or strategies inside ModelService, or add provider-specific conditions.

### Task 7 — End-to-end demonstration and extensibility (5 marks)

Load the supplied requests from data/requests.json using the standard library. Construct ModelRequest objects. Register fast, quality and legacy (the legacy creator must inject a LegacyTextClient into an adapter). Use PriorityStrategy to process all sample requests, preserving order. Run the first request again with a separate service using FixedProviderStrategy('legacy'). Create a fourth mock provider named 'local' in this demonstration: return 'LOCAL: ' followed by the prompt, register it, and run the first request via a fixed local strategy. Do not edit the earlier service, factory, or existing provider classes to support the new provider. Print the responses and demonstrate one controlled failure. Compare with README.md.

## Expected demonstration

For the priority-based strategy, the output fields should match this table. You may print the response objects, dictionaries or a readable table.

| Request ID | Provider | Response text |
|---|---|---|
| REQ001 | quality | QUALITY: Employees cannot connect to VPN. |
| REQ002 | fast | FAST: Explain the password reset process. |
| REQ003 | quality | QUALITY: A claim payment is blocked. |
| REQ004 | fast | FAST: Where can I find the device setup guide? |

Additional demonstrations:

| Request ID | Provider | Response text |
|---|---|---|
| REQ001 | legacy | LEGACY: Employees cannot connect to VPN. |
| REQ001 | local | LOCAL: Employees cannot connect to VPN. |

The prefix is a mock response contract, not an actual model output. Registering a new provider or swapping a strategy must not require changing ModelService.

## Edge cases to demonstrate

- Incomplete abstract provider or strategy cannot be instantiated.
- Factory rejects blank and duplicate names, non-callable creators and invalid provider objects. Unknown provider names raise KeyError. Each factory has its own registry.
- Service rejects whitespace-only/non-string prompts and invalid priorities.
- Adapter delegates to the injected client's interface instead of manufacturing its own answer.
- All four priorities route correctly. A fixed strategy ignores priority when the request is valid.
- Adding a new provider does not modify the service, factory or existing providers.

## Manual scoring

Each concept: 2 marks for accurate explanation. Each output prediction: 2 for output and 2 for reasoning. Each debugging exercise: 2 for identifying the problem and 3 for the fix. In the practical section, award up to the stated marks for correct behaviour, contracts, separation of responsibilities and meaningful verification. Partial credit is allowed; a correct output alone does not establish good design.

## Interview review

Be ready to explain why an interface alone does not guarantee Liskov substitution, why dependency injection is not the same as dependency inversion, and how factory, strategy and adapter solve different problems. Demonstrate adding a provider without modifying the service. Follow the repository contribution instructions.

## What's next?

We have kept this design synchronous and simple. P5 will explore decorators, generators and context managers, including how they can add reusable timing or resource-handling behaviour without spreading repetitive code across providers.
