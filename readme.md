# AI & ML Engineering Learning Journey

A practical roadmap for moving from full-stack development toward production-oriented AI engineering. The focus is on understanding data and machine learning foundations, building AI-powered applications, and learning how to evaluate, operate, and deploy them responsibly.

> The goal is not simply to connect an application to an LLM API. I want to understand the components behind AI systems, build them incrementally, evaluate their behaviour, and learn how they fit into real software products.

---

## Why This Learning Track

My existing development experience provides a foundation in full-stack and backend engineering. I want to build on that foundation by learning how data, machine learning models, retrieval systems, language models, agents, and production infrastructure work together.

This repository documents that transition through practical implementation. Each stage should produce something tangible, even if the project scope needs to change as my understanding improves.

The focus is **AI engineering with a working understanding of ML fundamentals**. I do not want to treat AI as only prompt writing or API integration. I want to understand the data pipeline, model behaviour, retrieval quality, tool execution, evaluation, and operational trade-offs behind an AI-powered feature.

## Learning Objectives

- Build practical Python skills for data and AI workloads.
- Understand data preparation, exploration, and statistical foundations.
- Train, evaluate, and serve classical machine learning models.
- Learn the fundamentals of neural networks, deep learning, and transformers.
- Build retrieval-augmented generation (RAG) systems with grounded answers.
- Evaluate AI features with repeatable test cases and quality checks.
- Understand tool calling, MCP servers, and bounded agent workflows.
- Add tracing, observability, cost tracking, and deployment workflows.
- Integrate AI capabilities into applications using my existing full-stack skills.

---

# Execution Principles

## Build First, Study What You Need

Avoid spending the entire learning process watching courses or reading tutorials. Start with a small, concrete implementation, identify what is not understood, and study the relevant concepts before continuing.

## Raw Implementation Before Framework Abstraction

Understand the underlying mechanism before adopting a higher-level framework.

Examples:
- Implement a basic RAG pipeline before relying on a RAG framework.
- Understand model tool/function calling before adding an agent framework.
- Understand the state and transitions of an agent workflow before abstracting it.

Frameworks are useful, but they should not hide the concepts I am trying to learn.

## Evaluation Is Part of Implementation

A feature is not complete merely because it runs successfully.

For each AI feature, define a small set of expected behaviours and build an evaluation process to check them. This may include:
- Correctness and relevance
- Grounding in supplied context
- Appropriate refusal when evidence is missing
- Structured-output validity
- Tool selection and tool-call arguments
- Regression checks after code or prompt changes
- Latency and cost

## Reuse Existing Engineering Skills

Do not create separate learning tracks for tools and concepts that can be practised inside the AI projects.

Use existing experience with:
- Git and GitHub
- SQL and relational databases
- Redis caching
- Authentication and authorization
- Rate limiting
- Docker and containerized services
- REST APIs and backend architecture

These should be integrated into the relevant implementations rather than treated as unrelated prerequisites.

## Use Hardware Realistically

Local hardware is suitable for development, data preparation, API integration, and smaller experiments. Heavy model training and fine-tuning should use a hosted GPU environment such as Google Colab or Kaggle when a suitable free accelerator is available.

**Local GPU training is not part of this plan.** Do not make the learning path dependent on training large models on a local machine.

Hosted notebook environments have usage limits and availability constraints, so experiments should be small, reproducible, and saved with their required configuration and outputs.

## Keep the Frontend in Scope, but Prioritize the AI Core

Use AI-assisted development to accelerate routine Next.js UI work when appropriate. Keep the main hands-on learning effort focused on:
- Data and ML logic
- Model training and evaluation
- RAG pipelines
- Tool calling and MCP
- Agent workflow design
- Evals and production operations

Generated frontend code still needs to be reviewed, integrated, and tested.

## Build Small Projects Before a Large Capstone

Each stage should produce a small practical project or a meaningful extension to an existing one. Project ideas are starting points and can be adjusted to match the concepts being learned.

A larger capstone should come after the foundational components have been explored and evaluated. It should combine concepts for a clear product purpose rather than combine technologies just to make the project look complex.

---

# AI & ML Engineering Roadmap

The roadmap progresses from data literacy to machine learning, deep learning, AI application engineering, agentic workflows, and production operations.

## Stage 1 — Python for AI and Data Literacy

**Core focus:** Python foundations, data manipulation, and understanding datasets.

### Concepts to Learn

**Python for AI**
- Python project environments using `uv` or `venv`
- Type hints
- Async/await fundamentals
- Pydantic models and data validation
- Structuring small Python applications

**Data foundations**
- NumPy arrays and core operations
- Pandas Series and DataFrames
- Loading, inspecting, filtering, transforming, and cleaning data
- Missing values, duplicates, inconsistent types, and outliers
- Exploratory Data Analysis (EDA)
- Producing useful data summaries

**SQL**
- Aggregations and grouping
- Joins and subqueries
- Window functions
- Preparing data for analysis and model workflows

Statistics and linear algebra should develop alongside this track through a separate mathematics learning routine.

### Practical project

**Dataset Cleaning and Automated EDA**

Build a Python script that:
- Loads an untidy CSV dataset.
- Inspects columns, data types, missing values, and duplicates.
- Cleans common data-quality issues.
- Produces descriptive summaries.
- Generates useful exploratory analysis outputs.
- Saves a clean dataset and a reproducible summary.

### Completion evidence

- A reproducible environment and clear run instructions
- A sample input dataset or a documented source for obtaining it
- A cleaning script
- An EDA summary
- Notes explaining the important data-quality decisions

---

## Stage 2 — Classical Machine Learning, FastAPI, and Docker

**Core focus:** Understand the classical ML workflow and expose a trained model through a backend service.

### Concepts to Learn

**Machine learning foundations**
- Supervised learning
- Classification and regression
- Feature engineering
- Train, validation, and test splits
- Cross-validation
- Data leakage
- Overfitting and underfitting
- Baselines and model comparison

**Evaluation metrics**
- Precision
- Recall
- F1 score
- ROC-AUC
- Confusion matrix
- Choosing metrics based on the problem and the cost of different errors

**Model lifecycle**
- Scikit-learn pipelines and estimators
- Saving and loading models with `joblib`
- Reproducible preprocessing and inference
- Separating training code from serving code

**Model serving**
- FastAPI endpoints
- Request and response validation
- Prediction error handling
- Dockerizing the ML service

### Practical project

**Churn or Price Predictor**

Build a small prediction service that:
- Prepares a dataset and trains a baseline model.
- Compares relevant model options.
- Evaluates the selected model on held-out data.
- Saves the preprocessing pipeline and model.
- Exposes a validated FastAPI `/predict` endpoint.
- Runs inside Docker.
- Uses an AI-assisted Next.js interface as a client for the API.

### Completion evidence

- Documented dataset and target variable
- Reproducible training and evaluation scripts
- Model metrics with an explanation of their meaning
- Saved model artefact
- FastAPI endpoint and example request/response
- Docker run instructions
- Basic API tests

---

## Stage 3 — Deep Learning and Transformer Fundamentals

**Core focus:** Understand neural networks and experiment with pretrained models using hosted GPU resources.

### Concepts to Learn

**PyTorch foundations**
- Tensors and tensor operations
- Datasets and data loaders
- Model modules
- Loss functions
- Optimizers
- Training and validation loops
- Autograd and backpropagation

**Neural network fundamentals**
- Layers and activations
- Forward propagation
- Loss calculation
- Gradient-based optimization
- Overfitting and regularization

**Transfer learning**
- Pretrained models
- Feature extraction
- Fine-tuning
- Training and validation comparisons
- Saving and loading model weights

**Computer vision and language models**
- CNN fundamentals
- Hugging Face model and dataset workflows
- Tokenization
- Transformer architecture
- Attention and self-attention at a conceptual level

### Hardware strategy

Use Google Colab or Kaggle notebooks for GPU-based training and fine-tuning when available. Keep local work focused on code preparation, smaller tests, inference integration, and understanding results.

### Practical project

**Image or Text Classifier**

Build a small classification application that:
- Uses a suitable public dataset.
- Starts from a pretrained model where appropriate.
- Runs an experiment in a hosted GPU notebook.
- Evaluates the model on held-out examples.
- Saves the trained artefact.
- Exposes inference through a FastAPI endpoint.

### Completion evidence

- Notebook with reproducible setup and experiment steps
- Explanation of the model and dataset choice
- Training and validation results
- Saved model artefact or a documented model reference
- Inference API with example requests
- Notes on limitations and observed errors

---

## Stage 4 — Core AI Engineering: Hybrid RAG and Evaluations

**Core focus:** Build a grounded question-answering application and measure its quality.

### Concepts to Learn

**LLM integration**
- Calling an LLM API
- Prompt structure and context management
- Structured JSON output
- Schema validation
- Handling provider errors and timeouts

**Embeddings and retrieval**
- Embedding models
- Vector representations
- Chunking strategies
- Metadata and document identifiers
- PostgreSQL with `pgvector`
- Vector similarity search
- Keyword search
- Hybrid retrieval
- Reranking
- Retrieval quality and context selection

**RAG pipeline**
- Document ingestion
- Parsing and normalization
- Chunking and metadata extraction
- Embedding and indexing
- Query processing
- Retrieval and reranking
- Context construction
- Grounded answer generation
- Source attribution

**Application infrastructure**
- Redis caching
- Authentication and authorization
- Rate limiting
- PostgreSQL data management
- Dockerized services where appropriate

**Evaluation and guardrails**
- Building a representative question set
- Checking whether retrieved sources support the answer
- Citation and grounding checks
- Refusal when the available evidence is insufficient
- Automated regression tests
- LLM-as-a-judge as one evaluation signal, not an unquestioned source of truth

### Practical project

**Grounded Documentation Q&A**

Build an application that:
- Ingests a controlled set of documentation.
- Stores document metadata and embeddings.
- Supports hybrid retrieval and reranking.
- Answers questions using retrieved context.
- Includes source citations.
- Refuses or clearly reports when the available sources do not support an answer.
- Uses Redis caching where it provides a measurable benefit.
- Includes an automated evaluation script with a small set of representative questions.

### Completion evidence

- Document ingestion and retrieval pipeline
- Database schema and setup instructions
- Example questions with retrieved sources
- Answers with source citations
- Tests for unsupported questions and refusal behaviour
- Evaluation dataset and repeatable evaluation script
- A short report of observed quality issues

---

## Stage 5 — Agents, Tool Calling, and MCP

**Core focus:** Build bounded workflows that can use tools safely and predictably.

### Concepts to Learn

**Tool and function calling**
- Tool schemas
- Function arguments and validation
- Tool selection
- Tool execution boundaries
- Handling invalid or failed tool calls

**Model Context Protocol (MCP)**
- MCP concepts and architecture
- MCP server fundamentals
- Exposing tools through an MCP server
- Connecting an MCP client to available tools
- Tool descriptions and input schemas

**Agent workflow design**
- Stateful workflows
- Explicit states and transitions
- Planning and execution boundaries
- Memory and context management
- Raw implementations before adopting a framework
- LangGraph or another workflow framework when it adds value

**Reliability and safety**
- Timeouts
- Retries and error recovery
- Input validation
- Bounded tool access
- Human approval for risky or irreversible actions
- Logging and auditability
- Guardrails against unintended actions

### Practical project

**MCP Developer / Productivity Agent**

Build a bounded agent that:
- Connects to two or three useful tools, such as database lookup or file search.
- Uses clearly defined tool schemas.
- Validates tool arguments before execution.
- Handles unavailable tools and execution failures.
- Applies timeouts and sensible limits.
- Requires human approval before risky or irreversible actions.
- Records what tool was requested and what result was returned.

### Completion evidence

- MCP server setup and tool definitions
- Client connection instructions
- Example tool interactions
- Defined permission and execution boundaries
- Human-approval flow for risky actions
- Tests for invalid input, timeouts, and tool failures
- Clear documentation of what the agent can and cannot do

---

## Stage 6 — LLMOps, Tracing, and Production Readiness

**Core focus:** Make an AI application observable, measurable, testable, and deployable.

### Concepts to Learn

**Tracing and observability**
- Request-level tracing
- Model and tool-call spans
- Prompt and response metadata
- Error and failure tracking
- Langfuse and/or OpenTelemetry fundamentals

**Cost and latency**
- Token usage
- Model/provider cost estimation
- Latency measurement
- Cache hit rates
- Identifying expensive or slow workflow steps

**CI/CD and quality gates**
- Automated tests
- Automated evaluation runs
- GitHub Actions workflows
- Blocking deployment when required checks or evaluation thresholds fail
- Managing environment variables and secrets safely

**Deployment**
- Cloud deployment fundamentals
- Basic AWS or GCP concepts
- Application configuration
- Database and service connectivity
- Logs, health checks, and operational troubleshooting

### Practical project

**Productionize an Earlier AI Project**

Choose the RAG application or bounded agent and:
- Add automated tests and evaluation checks.
- Add tracing and an observability dashboard.
- Track cost and latency.
- Configure a CI/CD workflow.
- Prevent deployment when required quality checks fail.
- Deploy the application to a suitable cloud environment.
- Document operational limitations and known issues.

### Completion evidence

- Working deployment and setup documentation
- Traces for representative requests
- Cost and latency measurements
- CI/CD workflow
- Evaluation gate with documented pass/fail criteria
- Environment and secret-management instructions
- Known issues and operational notes

---

# Quality Gates

A project should meet the relevant quality expectations before it is considered complete.

## Project Quality Checklist

- [ ] The problem and intended user are clearly described.
- [ ] The architecture and major components are documented.
- [ ] Setup and run instructions are reproducible.
- [ ] Inputs are validated.
- [ ] Expected errors and failure cases are handled.
- [ ] Relevant tests are included.
- [ ] AI outputs are evaluated against representative examples.
- [ ] Known limitations are documented.
- [ ] A README explains what was built and how to try it.
- [ ] Architecture diagrams, screenshots, or sample outputs are included where useful.

## AI Feature Evaluation Checklist

For each AI feature, consider:
- [ ] Does it produce the expected output format?
- [ ] Is the answer relevant to the user's request?
- [ ] Is the answer supported by the supplied context when grounding is required?
- [ ] Does it avoid inventing sources or unsupported facts?
- [ ] Does it handle missing information appropriately?
- [ ] Does it behave safely when a tool fails?
- [ ] Are latency and cost within an acceptable range?
- [ ] Can the same evaluation be repeated after a change?

An LLM-as-a-judge score can help with evaluation, but it should not be the only quality signal. Use deterministic checks and human review where appropriate.

---

# How I Will Approach Learning

My intended workflow for a new concept or implementation is:

1. **Define the problem:** Understand what needs to be built and why.
2. **Explore the fundamentals:** Identify the minimum concepts needed to make progress.
3. **Build a small version:** Implement the core mechanism before adding unnecessary complexity.
4. **Test with real examples:** Include normal cases, edge cases, and failure scenarios.
5. **Evaluate the result:** Check correctness, quality, reliability, and trade-offs.
6. **Explain the implementation:** Write down how it works and why key decisions were made.
7. **Improve incrementally:** Add frameworks, infrastructure, or optimizations only when their value is clear.

I will use AI tools to help explain concepts, review ideas, and accelerate repetitive work. I still want to understand the generated code, verify its behaviour, and be able to explain the system without relying on the tool that produced it.

---

# Progress and Project Notes

This roadmap is a learning direction, not a promise that every topic or project will be completed exactly as written. Scope can change when experiments reveal a better learning path or when a topic needs more time.

For each project or significant learning milestone, useful notes include:

- **Objective:** What problem was I trying to solve?
- **Concepts explored:** Which ideas did I learn or apply?
- **Implementation:** What did I build?
- **Evaluation:** How did I test whether it worked?
- **What I understood:** Which parts can I now explain independently?
- **What remains unclear:** Which assumptions or behaviours need more investigation?
- **Limitations:** What does the current implementation not handle?
- **Next improvement:** What is the most useful next step?

The purpose is to keep an honest record of the engineering process, including experiments that did not work as expected.

---

# Future Capstone Direction

After exploring the individual stages, I plan to design a larger AI engineering project that combines selected concepts into one coherent product.

Potential components include:
- A full-stack application
- A data ingestion and processing pipeline
- A classical ML model or pretrained model integration where appropriate
- Hybrid RAG with source-grounded responses
- Tool calling through an MCP server
- A bounded agent workflow with human approval for sensitive actions
- Automated evaluations and regression checks
- Tracing, cost tracking, and deployment automation

The capstone scope should be chosen based on what I have actually learned and a real problem worth solving. It should not be a collection of technologies without a clear purpose.

---

## Guiding Principle

**Build to understand. Evaluate before trusting. Automate without giving up control.**

I want to become capable of designing, implementing, evaluating, and operating AI-powered software systems—not just connecting APIs and calling the result an AI application.
