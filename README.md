<img src="./Shehan.gif" width="100%" alt="Shehan Premathilaka • Software Engineer • Full-stack development, machine learning, distributed systems and automating tasks with AI" />

## 👋 Hi, I'm Shehan

I'm a **Software Engineer at GTN Technologies** in Sri Lanka. I build Java services and React applications, work with PostgreSQL and MongoDB, and use AI to automate tasks across my development workflow.

I’m curious about how models learn, what information they use when generating code, and how we can tell whether that code works. At the **University of Moratuwa**, I explored these questions through research on automated software repair.

[Email me](mailto:harshanashehan52@gmail.com) · [Browse my code](https://github.com/ShehanPremathilaka2000?tab=repositories)

## 💼 Engineering at GTN Technologies

I work on **trading and corporate actions**, from order management and FIX messaging to allocations and reversals. I build tools that automate repetitive tasks and help engineers test changes faster. One of them is a Model Context Protocol (MCP) server that lets AI agents run end-to-end tests on desktop trading applications.

### 🔍 Today's engineering question

Make a guess, then open the question to see the answer.

<!-- question -->
<details>
<summary><strong>Trading · Can an order be both filled and cancelled?</strong></summary>

Yes, in part. Suppose 40 of 100 shares trade before the exchange accepts a cancellation. The 40 stand. Only the remaining 60 are cancelled. A screen that shows just “Cancelled” can hide a real position.

</details>
<!-- /question -->

*Come back tomorrow for another challenge.*

## 🧠 Under the hood · AI for software engineering

**How do you teach a model to adapt a security fix to an older library release?**

A patch might call a function that didn't exist in the older version. My final-year team explored how to give a model enough context to generate a compatible fix for machine learning libraries.

- **Retrieval** · We used retrieval-augmented generation (RAG) to select relevant code from the target version. The tricky part was finding the definitions the model needed within a limited input window.
- **Model architecture** · With Fusion-in-Decoder (FiD), the encoder processes each retrieved passage separately. The decoder can then attend to all those representations as it generates the patch, token by token.
- **Evaluation** · We compared generated patches with developer fixes using exact matches and tree edit distance. Two patches can differ in structure and still behave the same way. That’s why I care about testing behaviour alongside measuring similarity.

<details>
<summary><strong>What’s the difference between fine-tuning and retrieval?</strong></summary>

Fine-tuning updates model weights during training. Retrieval supplies information at inference time without changing those weights. For patch backporting, the distinction matters. A model can learn common editing patterns, but it still needs to know which functions exist in a particular release.

</details>

## 🎓 Education

**University of Moratuwa**  
**BSc (Hons) in Computer Science and Engineering** · First Class Honours  
Specialization in Data Science · Minor in Mathematics

I'm also interested in computer vision, OCR and how we can evaluate AI-generated code.

## 🛠️ My toolkit

**Daily drivers** &nbsp; `Java` &nbsp; `PostgreSQL` &nbsp; `MongoDB` &nbsp; `React`

<details>
<summary><strong>Explore the stack by area</strong></summary>

| Area | Technologies |
| --- | --- |
| Backend | Spring Boot, Hibernate, Jakarta EE, REST, JMS, Node.js, C# / .NET |
| Frontend | TypeScript, React, Next.js, Vite, Material UI, TanStack Query, AG Grid |
| Data | SQL, PostgreSQL, MongoDB, Redis, stored procedures |
| AI and ML | Python, PyTorch, TensorFlow, Hugging Face Transformers, scikit-learn |
| Testing | JUnit, Mockito, xUnit, desktop UI automation, MCP |
| Infrastructure | Docker, AWS, Git, GitLab, Maven |

</details>

## ☕ While the tests run…

<!-- joke -->
<img src="./jokes/01.gif" width="100%" alt="My AI agent fixed every failing test. It deleted the test folder." />
<!-- /joke -->

## 🤝 Let's build something together

I love learning new things and exploring unfamiliar domains. Have a project in mind, a research question you're curious about, or an idea you'd like to bounce around? I'd love to hear from you, even if it's still a rough sketch.

[Email me about an idea, collaboration or research project](mailto:harshanashehan52@gmail.com)
