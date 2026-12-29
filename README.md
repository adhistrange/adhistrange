<p>
<picture>
  <source media="(max-width: 600px)" srcset="assets/hero-mobile.svg">
  <img src="assets/hero.svg" width="100%" alt="adhistrange. Cybersecurity enthusiast and developer. Interested in the one input a program can't handle.">
</picture>
</p>

I write Java and Python, and I'm working my way into security from the developer's side: build the thing, then work out how it breaks. What holds my attention is algorithmic complexity bugs, where an input is small, valid and still enough to stall a program.

## Current focus

- **Building:** [java-micro-fuzzer](https://github.com/adhistrange/java-micro-fuzzer), which breeds test inputs to look for worst-case behaviour in Java methods.
- **Learning:** network reconnaissance with Nmap and its scripting engine.
- **Researching:** how the shape of an input, not only its size, drives run time in library code.

## Projects

### [java-micro-fuzzer](https://github.com/adhistrange/java-micro-fuzzer)

A genetic algorithm that evolves method inputs towards slow, memory-hungry executions. It keeps the fittest inputs, breeds the rest, and injects new ones when the population gets too similar.

<p>
<picture>
  <source media="(max-width: 600px)" srcset="assets/fuzzer-pipeline-mobile.svg">
  <img src="assets/fuzzer-pipeline.svg" width="100%" alt="Pipeline: generate inputs, run target, score, breed, report. Running the target and reporting are still stubs; the other stages and an ASM bytecode agent are written.">
</picture>
</p>

**Stack:** Java 17, Spring Boot, ASM, Vaadin, JUnit 5<br>
**Status:** prototype. The evolution engine and bytecode agent are written; the execution harness and detector are next.

### [task-habit-manager](https://github.com/adhistrange/task-habit-manager)

A task and habit tracker in two parts: a REST API and a desktop client that talks to it over HTTP.

**Stack:** Java 17, Spring Boot, JPA, SQLite, JavaFX<br>
**Status:** scaffold. The API covers create, read, update and delete for tasks and habits.

### [Ai-planner](https://github.com/adhistrange/Ai-planner)

Turns a city, budget and list of interests into a day-by-day travel plan using an open-weight language model.

**Stack:** Python, Flask, Streamlit, OpenRouter

## Security interests

- **Vulnerability research:** inefficient algorithmic complexity ([CWE-407](https://cwe.mitre.org/data/definitions/407.html)) and finding it with fuzzing.
- **Application security:** untrusted input, from REST endpoints to model output rendered as HTML.
- **Penetration testing and red teaming:** learning the workflow from reconnaissance upwards.
- **AI and security automation:** where search and language models can take over repetitive testing.

## Toolbox

Everything here appears in my own work.

<table>
  <tr>
    <td><b>Languages</b></td>
    <td>
      <kbd><img src="assets/icons/openjdk.svg" width="14" height="14" align="center" alt=""> Java</kbd>
      <kbd><img src="assets/icons/python.svg" width="14" height="14" align="center" alt=""> Python</kbd>
      <kbd><img src="assets/icons/html5.svg" width="14" height="14" align="center" alt=""> HTML and CSS</kbd>
    </td>
  </tr>
  <tr>
    <td><b>Security</b></td>
    <td>
      <kbd><img src="assets/icons/nmap.svg" width="14" height="14" align="center" alt=""> Nmap and NSE</kbd>
      <kbd><img src="assets/icons/asm.svg" width="14" height="14" align="center" alt=""> ASM bytecode</kbd>
    </td>
  </tr>
  <tr>
    <td><b>Frameworks</b></td>
    <td>
      <kbd><img src="assets/icons/springboot.svg" width="14" height="14" align="center" alt=""> Spring Boot</kbd>
      <kbd><img src="assets/icons/vaadin.svg" width="14" height="14" align="center" alt=""> Vaadin</kbd>
      <kbd><img src="assets/icons/javafx.svg" width="14" height="14" align="center" alt=""> JavaFX</kbd>
      <kbd><img src="assets/icons/flask.svg" width="14" height="14" align="center" alt=""> Flask</kbd>
    </td>
  </tr>
  <tr>
    <td><b>AI</b></td>
    <td>
      <kbd><img src="assets/icons/llm.svg" width="14" height="14" align="center" alt=""> LLM APIs via OpenRouter</kbd>
      <kbd><img src="assets/icons/streamlit.svg" width="14" height="14" align="center" alt=""> Streamlit</kbd>
    </td>
  </tr>
  <tr>
    <td><b>Tooling</b></td>
    <td>
      <kbd><img src="assets/icons/apachemaven.svg" width="14" height="14" align="center" alt=""> Maven</kbd>
      <kbd><img src="assets/icons/junit5.svg" width="14" height="14" align="center" alt=""> JUnit 5</kbd>
      <kbd><img src="assets/icons/swagger.svg" width="14" height="14" align="center" alt=""> OpenAPI</kbd>
      <kbd><img src="assets/icons/git.svg" width="14" height="14" align="center" alt=""> Git</kbd>
    </td>
  </tr>
  <tr>
    <td><b>Data</b></td>
    <td>
      <kbd><img src="assets/icons/sqlite.svg" width="14" height="14" align="center" alt=""> SQLite</kbd>
      <kbd><img src="assets/icons/hibernate.svg" width="14" height="14" align="center" alt=""> JPA and Hibernate</kbd>
    </td>
  </tr>
</table>

<p>
<picture>
  <source media="(max-width: 600px)" srcset="assets/languages-mobile.svg">
  <img src="assets/languages.svg" width="100%" alt="Share of code by language across my public repositories">
</picture>
</p>

## Connect

Questions, ideas or a bug in something I wrote: [open an issue](https://github.com/adhistrange/adhistrange/issues) or [browse my repositories](https://github.com/adhistrange?tab=repositories).

<p>
<picture>
  <source media="(max-width: 600px)" srcset="assets/footer-mobile.svg">
  <img src="assets/footer.svg" width="100%" alt="If it takes longer than it should, that's the interesting part.">
</picture>
</p>
