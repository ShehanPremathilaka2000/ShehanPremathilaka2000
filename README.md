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
<summary><strong>Corporate actions · When do two halves produce a different result from one whole?</strong></summary>

Imagine two sub-accounts with one share each in a 3-for-2 split. Each is entitled to 1.5 shares. If fractions are paid in cash per sub-account, the result is two shares plus cash for two halves. Aggregate first and you get three shares. The event rules determine which result is correct.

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

## 📊 GitHub Analytics

<div align="center">
  <img width="56%" src="https://github-readme-stats-eight-theta.vercel.app/api?username=ShehanPremathilaka2000&show_icons=true&theme=tokyonight&include_all_commits=true&count_private=true&hide_border=true&bg_color=0D1117&title_color=00D9FF&icon_color=00D9FF&text_color=FFFFFF" alt="GitHub statistics" />
  <img width="40%" src="https://github-readme-stats-eight-theta.vercel.app/api/top-langs/?username=ShehanPremathilaka2000&layout=compact&langs_count=8&theme=tokyonight&hide_border=true&bg_color=0D1117&title_color=00D9FF&text_color=FFFFFF" alt="Most used languages in public repositories" />
</div>

<div align="center">
  <img width="67%" src="https://github-readme-streak-stats.herokuapp.com/?user=ShehanPremathilaka2000&theme=tokyonight&hide_border=true&background=0D1117&stroke=00D9FF&ring=00D9FF&fire=FF6B6B&currStreakLabel=00D9FF&sideLabels=FFFFFF&currStreakNum=FFFFFF&sideNums=FFFFFF&dates=8B949E" alt="GitHub contribution streak" />
</div>

### 🤖 Meet Scout

Scout scans my GitHub activity, one week at a time. The brighter the square, the more contributions I made that day.

<img width="100%" src="./scout.svg" alt="Scout, a small robot with a mint scanner and a violet trail, follows the most active day of each week." />

## 🌃 My GitHub skyline

This skyline tracks my public GitHub activity.

<!-- skyline -->
<img width="100%" src="./skyline.svg" alt="GitHub skyline over 52 weeks through 2026-12-27. 19 contributions on 8 active days." />

<details>
<summary><strong>Explore the skyline · languages and daily activity</strong></summary>

Taller buildings mean more contributions. The newest week is on the right. Each window represents a day, from oldest to newest down the building.

**Primary languages of my public projects**

| Language | Repositories |
| --- | ---: |
| Java | 5 |
| Go | 2 |
| C++ | 1 |
| Jupyter Notebook | 1 |
| JavaScript | 1 |
| TypeScript | 1 |
| Roff | 1 |
| Python | 1 |

Forks and repositories without a detected language are excluded.

**Daily contributions over the last four weeks**

| Week ending | Mon | Tue | Wed | Thu | Fri | Sat | Sun |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2026-12-27 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-06 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

</details>
<!-- /skyline -->

## ☕ While the tests run…

<!-- joke -->
<img src="./jokes/02.gif" width="100%" alt="I asked for a small change in React. Now the whole family is re-rendering." />
<!-- /joke -->

## 🤝 Let's build something together

I love learning new things and exploring unfamiliar domains. Have a project in mind, a research question you're curious about, or an idea you'd like to bounce around? I'd love to hear from you, even if it's still a rough sketch.

[Email me about an idea, collaboration or research project](mailto:harshanashehan52@gmail.com)
