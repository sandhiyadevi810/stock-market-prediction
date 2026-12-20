# PHASE 1: Problem Identification and Project Planning

**Project Title:** Stack Prediction Analysis System  
**Project Type:** College Final-Year Project (Web Application + Machine Learning)  
**Document Status:** Phase 1 Complete (Planning Only — No Code Yet)  
**Next Phase:** Phase 2 — Dataset Collection and Preparation

---

## Deliverable Checklist

| # | Required Deliverable | Section |
|---|---|---|
| 1 | Project Overview | [Section 1](#1-project-overview) |
| 2 | Problem Statement (with Problem Identification) | [Section 2](#2-problem-statement-and-problem-identification) |
| 3 | Abstract | [Section 3](#3-abstract) |
| 4 | Objectives | [Section 4](#4-project-objectives) |
| 5 | Existing System | [Section 5](#5-existing-system) |
| 6 | Proposed System | [Section 6](#6-proposed-system) |
| 7 | Target Users | [Section 7](#7-target-users) |
| 8 | Functional Requirements | [Section 8](#8-functional-requirements) |
| 9 | Non-Functional Requirements | [Section 9](#9-non-functional-requirements) |
| 10 | Technology Stack | [Section 10](#10-technology-stack) |
| 11 | Project Scope | [Section 11](#11-project-scope) |
| 12 | Initial Project Workflow & Phase Roadmap | [Section 12](#12-initial-project-workflow-and-phase-roadmap) |

---

## 1. Project Overview

The **Stack Prediction Analysis System** is an intelligent, beginner-friendly web application that helps users choose the right **technology stack** (frontend, backend, database, and deployment/hosting tier) for a software project.

Instead of spending hours reading blogs or guessing which tools to use, a user enters simple details about their project—such as project type, expected number of users, budget, performance needs, scalability needs, security needs, and development complexity. The system analyzes these inputs using a **Scikit-learn** machine learning model, predicts the most suitable technology stacks, compares the top options, estimates costs and ratings, and displays clear results with interactive **Chart.js** charts. All structured data and saved prediction records are stored in **Supabase (PostgreSQL)**.

---

## 2. Problem Statement and Problem Identification

### 2.1 Difficulties Developers Face When Selecting a Technology Stack

Choosing a technology stack is one of the first and most important steps in any software project. However, developers—especially students, beginners, and small teams—face several common difficulties:

- **Too many options:** There are dozens of frontend frameworks, backend languages, and databases (React, Angular, Vue, Flask, Django, Node.js, PostgreSQL, MongoDB, Firebase, etc.), making decision-making overwhelming.
- **Following hype instead of needs:** Developers often pick a popular or trending tool even when a simpler tool fits the project better.
- **Limited experience:** Beginners and students do not always know which technologies work well together or handle high traffic and strict security.
- **Unclear cost impact:** Hosting fees, cloud resources, and developer hiring costs vary greatly between stacks and are hard to estimate early.
- **Conflicting advice:** Online forums, blogs, and teammates often give different opinions based on personal preference rather than project requirements.
- **Time wasted on research:** Teams spend days or weeks comparing tools manually before starting actual development.

### 2.2 Why Choosing the Wrong Technology Stack Hurts a Project

A poor technology stack choice affects almost every part of a software project:

| Impact Area | How the Wrong Stack Hurts the Project |
|---|---|
| **Performance** | The application may load slowly, struggle with large amounts of data, or crash when many users visit at the same time. |
| **Cost** | The team may pay too much for cloud servers, software licenses, or specialized developers—or waste money rewriting the project later. |
| **Scalability** | As the number of users grows, the system becomes hard to expand. Fixing database or backend limits may require major changes or a full rebuild. |
| **Maintenance** | Outdated, unpopular, or overly complex tools make code harder to fix, update, and hand over to new developers, leading to more bugs and slower progress. |

### 2.3 Main Problem Statement

> **Problem Statement:** Developers, students, startups, and project managers struggle to select a reliable and cost-effective technology stack because there are too many options and no simple, data-driven way to match project requirements with suitable stacks. Choosing the wrong stack leads to poor performance, higher costs, limited scalability, and difficult long-term maintenance. This project solves that problem by providing a simple, AI-assisted web platform that predicts and compares suitable technology stacks based on clear project requirements.

---

## 3. Abstract

Selecting the right technology stack is a critical decision in software engineering that directly impacts performance, cost, scalability, and maintainability. Currently, most developers rely on manual research, personal experience, or online discussions, which can be time-consuming and biased. The **Stack Prediction Analysis System** is a web-based intelligent decision-support application designed to simplify this process. Users provide seven key project parameters: project type, expected number of users, budget, performance requirements, scalability requirements, security requirements, and development complexity. The backend, built with **Python Flask**, processes these inputs using **Pandas** and **NumPy** and runs a trained **Scikit-learn** machine learning model to predict stack suitability. The **React.js** frontend presents the best-matching technology stacks along with side-by-side comparisons, estimated costs, performance and scalability ratings, and visual charts powered by **Chart.js**. **Supabase (PostgreSQL)** stores the technology stack records, user data, and prediction history. The result is an easy-to-use, accurate, and practical tool suitable for students, developers, startups, software companies, and project managers.

---

## 4. Project Objectives

The main objectives of the **Stack Prediction Analysis System** are:

1. **Technology Stack Comparison:** Allow users to compare the top recommended technology stacks side by side across key factors like frontend, backend, database, cost, performance, scalability, and complexity.
2. **Stack Suitability Prediction:** Predict a suitability score (percentage match) for each candidate stack based on the user's project requirements using a machine learning model.
3. **Performance Analysis:** Evaluate and display expected performance levels (e.g., Low, Medium, High, Very High) for each recommended stack so users know how well it fits their speed needs.
4. **Cost Estimation:** Provide an estimated development and hosting cost range (e.g., Free/Low, Medium, High monthly tier) to help users plan within their budget.
5. **Scalability Evaluation:** Assess how well each recommended stack can handle future growth in users and data volume.
6. **AI-Based Recommendations:** Use **Scikit-learn** classification/ranking models to generate unbiased, data-driven stack recommendations with simple, plain-English explanations of *why* each stack was chosen.
7. **Visual Reporting & History:** Present results through easy-to-read **Chart.js** graphs and save past predictions in **Supabase (PostgreSQL)** so users can review or revisit them anytime.

---

## 5. Existing System

In the **existing system**, selecting a technology stack is mostly a manual and informal process. Developers and project managers typically:

- Search Google, YouTube, Reddit, or Stack Overflow for opinions.
- Copy the stack used in a previous project or a popular tutorial.
- Ask senior developers or consultants for advice.
- Use simple spreadsheets to list pros and cons.

### Limitations of the Existing System

- **Time-consuming:** Manual comparison across many websites takes hours or days.
- **Subjective and biased:** Advice depends on personal likes/dislikes rather than measurable requirements.
- **No prediction score:** Users cannot easily see a clear suitability percentage comparing multiple stacks.
- **Hard to balance all factors together:** Considering budget, users, security, performance, and scalability at the same time is difficult manually.
- **Poor cost and scalability visibility:** Beginners often miss hidden hosting costs or scaling limits until after development starts.
- **No centralized record:** Previous evaluations and reasons for choosing a stack are rarely saved in one structured place.

---

## 6. Proposed System

The **proposed system** is an intelligent web application—the **Stack Prediction Analysis System**—that automates the early-stage evaluation of technology stacks in a few simple steps.

### Input Parameters Collected from the User

The user fills out a straightforward, beginner-friendly form with these **7 core requirements**:

| # | Input Factor | Example Options |
|---|---|---|
| 1 | **Project Type** | E-commerce, Blog/CMS, Portfolio, SaaS Dashboard, Social Media, Education/LMS, Healthcare, FinTech, Booking System |
| 2 | **Expected Number of Users** | Small (< 1,000), Medium (1,000 – 50,000), Large (50,000 – 500,000), Enterprise (500,000+) |
| 3 | **Budget** | Low (Free/Student tier), Medium, High |
| 4 | **Performance Requirements** | Standard, High, Very High / Real-time |
| 5 | **Scalability Requirements** | Low, Moderate, High |
| 6 | **Security Requirements** | Basic, Moderate, High |
| 7 | **Development Complexity** | Low (Simple CRUD), Medium (APIs + Dashboards), High (Real-time / Multi-role / Complex logic) |

### What the System Outputs

1. **Top Recommended Stack:** The best-matching combination (Frontend + Backend + Database + Hosting Suggestion) with a suitability percentage score.
2. **Alternative Recommendations:** 2–3 runner-up stacks so users have choices.
3. **Side-by-Side Comparison Table:** Easy comparison of cost, performance, scalability, security, and learning difficulty.
4. **Simple Explanation:** Short, plain-English bullet points explaining why the recommended stack fits the entered requirements.
5. **Visual Charts (Chart.js):** Bar and radar charts showing suitability scores, performance vs. scalability ratings, and estimated cost comparison.
6. **Saved History (Supabase):** Option to save and view past predictions later.

### Advantages of the Proposed System

- **Fast and simple:** Gives clear recommendations in seconds through one clean web form.
- **Data-driven and unbiased:** Decisions come from a structured dataset and ML model rather than guesswork or hype.
- **Multi-factor balance:** Evaluates all 7 project factors together.
- **Beginner-friendly visuals:** Charts and plain-English reasons make technical decisions easy to understand.
- **Reusable history:** Past predictions are stored safely in **Supabase (PostgreSQL)** for future reference.
- **Realistic for a college project:** Uses clean, proven, free-tier technologies with no unnecessary complexity.

---

## 7. Target Users

| User Group | How They Benefit from the System |
|---|---|
| **Students** | Pick realistic, beginner-friendly stacks for final-year projects, mini-projects, and hackathons without getting stuck on wrong tools. |
| **Software Developers** | Quickly compare unfamiliar stack options and double-check whether their preferred stack matches a new project's needs. |
| **Startups** | Choose affordable, scalable MVP stacks that fit tight budgets and launch timelines. |
| **Software Development Companies** | Standardize early technical planning and show clear, visual stack comparisons during client proposals. |
| **Project Managers** | Understand cost ranges, complexity, scalability, and trade-offs in simple language without needing deep coding knowledge. |

---

## 8. Functional Requirements

Functional requirements describe **what the system must do**:

| ID | Requirement | Description |
|---|---|---|
| **FR-01** | **Requirement Input Form** | Users can select or enter values for all 7 project requirement parameters (project type, users, budget, performance, scalability, security, complexity). |
| **FR-02** | **Input Validation** | The system checks that all required fields are filled with valid options before sending data to the backend and shows clear error messages if something is missing. |
| **FR-03** | **ML-Based Stack Prediction** | The Flask backend preprocesses inputs using Pandas/NumPy and uses a trained Scikit-learn model to predict the most suitable technology stacks. |
| **FR-04** | **Top Stack Recommendations** | The system displays the top 1 best match along with 2–3 alternative stacks, each with a suitability score (%). |
| **FR-05** | **Stack Comparison View** | Users can compare recommended stacks side by side (frontend, backend, database, cost range, performance, scalability, security, complexity). |
| **FR-06** | **Performance & Scalability Analysis** | Each recommendation displays clear ratings (e.g., 1–5 or Low/Medium/High/Very High) for performance and scalability. |
| **FR-07** | **Cost Estimation** | The system shows an estimated cost tier and approximate monthly hosting/infrastructure range for each recommended stack. |
| **FR-08** | **Interactive Charts** | The frontend renders Chart.js charts (e.g., bar chart for suitability scores and cost, radar chart for stack strengths). |
| **FR-09** | **Plain-English Explanation** | Each recommendation includes brief reasons explaining why it matches the user's requirements. |
| **FR-10** | **Save Prediction History** | Each completed prediction can be stored in **Supabase (PostgreSQL)** with a timestamp and project name/label. |
| **FR-11** | **View Prediction History** | Users can browse previously saved predictions, view details again, or delete old entries. |
| **FR-12** | **Browse Stack Catalog** | Users can view a list of all supported technology stacks in the database with simple summaries and search/filter options. |

*(Optional beginner-friendly addition if time permits during Phase 4: simple Login/Signup using Supabase Auth so each user sees only their own prediction history.)*

---

## 9. Non-Functional Requirements

Non-functional requirements describe **how well the system should perform**:

| ID | Quality Attribute | Requirement Description |
|---|---|---|
| **NFR-01** | **Usability** | The interface must be clean, simple, and intuitive so beginners and non-technical users can complete a prediction in under 2 minutes. |
| **NFR-02** | **Performance** | Normal page navigation should feel instant, and stack prediction API responses should typically return within 1–2 seconds. |
| **NFR-03** | **Reliability** | The system should handle invalid inputs, empty database results, or temporary connection errors gracefully with friendly error messages instead of crashing. |
| **NFR-04** | **Security** | Database credentials and API keys must be stored in environment variables (never hardcoded). User inputs must be validated on both frontend and backend. HTTPS and Supabase Row Level Security (RLS) will be used when deployed. |
| **NFR-05** | **Maintainability** | Frontend, backend, ML logic, and database configuration should be organized into separate, clearly named folders with readable code and documentation. |
| **NFR-06** | **Scalability** | Using a cloud-hosted **Supabase (PostgreSQL)** database and stateless Flask REST APIs allows the app to grow easily if more users or stacks are added later. |
| **NFR-07** | **Compatibility** | The web app must work smoothly on modern browsers (Chrome, Edge, Firefox) and adjust cleanly to desktop, laptop, and tablet screens. |
| **NFR-08** | **Explainability & Fairness** | Predictions should be understandable—users must see clear scores and reasons, not just a hidden "black box" answer. |

---

## 10. Technology Stack

All technologies below are **free/open-source or offer generous free tiers**, **beginner-friendly**, and well suited for a college final-year project. **Supabase (PostgreSQL)** is used as the database instead of MySQL.

| Layer | Selected Technology | Role in This Project | Why It Fits This Project |
|---|---|---|---|
| **Frontend** | **React.js** | User interface: input form, comparison tables, history page, catalog view | Popular, component-based, easy to build clean responsive pages and connect to REST APIs. |
| **Backend** | **Python Flask** | REST API server connecting React, the ML model, and Supabase | Lightweight, minimal boilerplate, very easy for beginners to learn alongside Python ML libraries. |
| **Database** | **Supabase (PostgreSQL)** | Stores technology stack catalog, requirement records, and saved prediction history | Cloud-hosted PostgreSQL with a friendly web dashboard, free tier, easy setup (no local MySQL server needed), and strong relational data support. |
| **Machine Learning** | **Scikit-learn** | Trains and runs stack suitability prediction models (e.g., Decision Tree / Random Forest Classifier) | Standard beginner-friendly Python ML library with simple APIs and clear evaluation metrics. |
| **Data Processing** | **Pandas & NumPy** | Cleans dataset, handles categorical encoding, prepares input arrays, computes summary metrics | Essential, easy-to-read tools for working with tabular datasets in Python. |
| **Visualization** | **Chart.js** | Draws interactive bar, radar, and comparison charts in the browser | Lightweight, clean visuals, easy to integrate with React. |
| **IDE / Tools** | **VS Code** | Code editor, terminal, debugging, and project management | Free, fast, great extensions for both React (JavaScript) and Python. |

### High-Level Architecture Diagram

```mermaid
flowchart LR
    U["User (Browser)"] --> FE["React.js Frontend + Chart.js"]
    FE -- "HTTP / JSON API" --> BE["Python Flask Backend"]
    BE --> DP["Pandas & NumPy (Preprocessing)"]
    DP --> ML["Scikit-learn Model (Prediction)"]
    ML --> BE
    BE <--> DB["Supabase (PostgreSQL Database)"]
```

*Note: Supabase (PostgreSQL) replaces MySQL completely for all persistent storage in this project.*

---

## 11. Project Scope

Keeping the scope clear prevents the project from becoming too large or overwhelming for a final-year college submission.

### 11.1 In-Scope (Version 1.0 — College Final-Year Project)

- Clean, responsive **React.js** web interface with:
  - Home / Project Overview page
  - Requirement Input Form (all 7 factors)
  - Prediction Results page (top stack + alternatives + plain-English reasons)
  - Side-by-Side Comparison table
  - **Chart.js** visualizations (suitability score chart, ratings radar chart, cost comparison chart)
  - Saved Prediction History page (view and delete)
  - Technology Stack Catalog page (browse/filter supported stacks)
- **Python Flask** backend exposing clean REST API endpoints.
- Curated, structured **tabular dataset** (prepared in Phase 2) covering common web/software project scenarios and ~12–20 well-known technology stacks.
- **Scikit-learn** ML model (comparing 2–3 beginner-friendly models such as Decision Tree, Random Forest, and Logistic Regression/KNN in Phase 3 to pick the best performer).
- **Supabase (PostgreSQL)** database storing stack catalog data and saved predictions (optional basic Supabase Auth if desired later).
- Clear documentation and evaluation metrics (accuracy, precision, recall, confusion matrix).

### 11.2 Out-of-Scope (Future Enhancements — Post Version 1.0)

These features are intentionally excluded from Version 1.0 so the project stays beginner-friendly and finishes on time, and can be listed as **Future Scope** in the final project report/viva:

- Live integration with real-time cloud pricing APIs (AWS/GCP/Azure calculators).
- Automatic scraping of GitHub trends, Stack Overflow surveys, or job postings.
- AI chatbot / LLM assistant for free-text conversations about architecture.
- Auto-generating starter code repositories or CI/CD pipeline files.
- Multi-user team workspaces, comments, and role-based enterprise approvals.
- Native mobile applications (Android/iOS).
- Multi-language UI translation.

---

## 12. Initial Project Workflow and Phase Roadmap

### 12.1 Application Workflow (End-to-End User Flow)

```mermaid
flowchart TD
    A["1. User Opens Web App"] --> B["2. Fills 7 Project Requirements"]
    B --> C{"3. Valid Inputs?"}
    C -- "No" --> D["Show Simple Validation Message"]
    D --> B
    C -- "Yes" --> E["4. React Sends Data to Flask API"]
    E --> F["5. Pandas & NumPy Clean and Encode Inputs"]
    F --> G["6. Scikit-learn Model Predicts Suitable Stacks"]
    G --> H["7. Combine Predictions with Stack Ratings & Cost from Supabase"]
    H --> I["8. Save Prediction History in Supabase (PostgreSQL)"]
    I --> J["9. Return Top Recommendations + Scores as JSON"]
    J --> K["10. React Displays Comparison Table, Reasons & Chart.js Graphs"]
```

### Step-by-Step Plain-English Walkthrough

1. **Open the App:** The user visits the React.js web application in their browser.
2. **Enter Requirements:** The user selects values for the 7 project factors (project type, expected users, budget, performance, scalability, security, and complexity) and submits the form.
3. **Validate Inputs:** The app checks that every required field has a valid choice.
4. **Send Request:** React sends the form data to the Python Flask backend as JSON.
5. **Preprocess Data:** Flask passes the data to Pandas and NumPy to convert text categories into numbers the machine learning model understands.
6. **Run Prediction:** The trained Scikit-learn model calculates suitability scores and identifies the best-matching technology stacks.
7. **Enrich Results:** Flask fetches full details (stack layers, estimated cost tier, performance/scalability/security ratings, pros/cons) from **Supabase (PostgreSQL)**.
8. **Save Record:** Optionally/automatically saves the input and result into the prediction history table in Supabase.
9. **Display Output:** React renders the top recommendation, alternative stacks, a side-by-side comparison table, plain-English explanations, and interactive **Chart.js** charts.

### 12.2 Overall Project Roadmap (Semester-Friendly Phases)

```mermaid
flowchart LR
    P1["Phase 1: Problem & Planning (Done)"] --> P2["Phase 2: Dataset Collection & Prep"]
    P2 --> P3["Phase 3: ML Model Building (Scikit-learn)"]
    P3 --> P4["Phase 4: Supabase DB & Flask API"]
    P4 --> P5["Phase 5: React UI & Chart.js"]
    P5 --> P6["Phase 6: Testing, Deployment & Report"]
```

| Phase | Focus Area | Main Output |
|---|---|---|
| **Phase 1** *(Current — Complete)* | Problem Identification & Project Planning | Complete Phase 1 planning documentation |
| **Phase 2** *(Next)* | Dataset Collection & Preparation | Clean CSV dataset mapping project requirements to suitable stacks, EDA summary |
| **Phase 3** | ML Model Training & Evaluation | Trained & tested Scikit-learn model saved for Flask backend use |
| **Phase 4** | Database & Backend Setup | Supabase (PostgreSQL) tables + Python Flask REST API endpoints |
| **Phase 5** | Frontend & Visualization | React.js pages connected to Flask API with Chart.js graphs |
| **Phase 6** | Testing, Documentation & Final Viva | End-to-end testing, user guide, project report, and presentation slides |

---

## Phase 1 Completion Status

- [x] Problem identified and explained in simple English
- [x] Proposed solution designed around all 7 requirement factors
- [x] Project objectives defined across comparison, prediction, performance, cost, scalability, and AI recommendations
- [x] Target users identified (students, developers, startups, companies, project managers)
- [x] Functional and non-functional requirements documented
- [x] Exact technology stack locked in (with **Supabase / PostgreSQL** instead of MySQL)
- [x] Beginner-friendly project scope separated into Version 1.0 vs. Future Scope
- [x] All required Phase 1 deliverables compiled (overview, problem statement, abstract, objectives, existing system, proposed system, FR, NFR, tech stack, scope, initial workflow)
- [x] Ready to proceed to **Phase 2: Dataset Collection and Preparation** (zero coding done in Phase 1)
