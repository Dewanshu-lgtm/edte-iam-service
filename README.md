# edte-iam-service
Identity & Entitlement Resolver (IAM)

1. Project Overview

The Identity & Entitlement Resolver is a software project designed to manage user identities, roles, groups, and permissions.

The system helps determine what resources a user can access based on assigned roles, inherited permissions, and access policies.

The project uses Python and Neo4j to represent and manage relationships between identities, roles, groups, and permissions.

2. Project Objectives

* Manage user identities, roles, groups, and permissions.
* Implement Role-Based Access Control (RBAC).
* Support role and permission inheritance.
* Calculate effective permissions for users.
* Detect circular role inheritance.
* Identify conflicting or toxic permission combinations.
* Explore Attribute-Based Access Control (ABAC).

3. Technologies Used

* Python – Main programming language.
* Neo4j Aura – Graph database.
* FastAPI – Backend API framework.
* Pydantic – Data validation.
* NetworkX – Graph analysis (optional).
* Streamlit – User interface (planned/optional).
* Visual Studio Code – Development environment.
* Git and GitHub – Version control and project hosting.

4. Main Features

1. Identity and role management.
2. Group and permission management.
3. Role inheritance.
4. Effective permission resolution.
5. Circular inheritance detection.
6. Toxic permission combination detection.
7. RBAC and ABAC policy support.

5. Project Structure

edte-iam-service/
│
├── main.py
├── database.py
├── test_connection.py
├── requirements.txt
├── README.md
└── .gitignore

6. Installation and Setup

Clone the repository:

git clone https://github.com/Dewanshu-lgtm/edte-iam-service.git

Open the project folder:

cd edte-iam-service

Create a virtual environment:

python -m venv venv

Activate it on Windows:

venv\Scripts\activate

Install dependencies:

pip install -r requirements.txt

7. Neo4j Database Connection

The project uses Neo4j Aura as its graph database.

Database credentials are configured through environment variables. Do not publish database passwords or secret credentials on GitHub.

8. Development Progress

The project development includes:

* Project research and requirement analysis.
* System design and technology selection.
* Python environment and project setup.
* Neo4j Aura database configuration.
* GitHub repository creation and version control.
* Backend development and testing.

9. Contributors

* Dewanshu – Software development, database integration, project setup, and GitHub management.

10. Repository

GitHub: https://github.com/Dewanshu-lgtm/edte-iam-service

⸻

Academic Project: Software Project 1B
Project: Identity & Entitlement Resolver
