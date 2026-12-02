<div align="center">

# 🏦 NovaTrust Bank
### End-to-End DevOps Implementation on AWS

**Transforming a Java Full Stack Banking Application into an Automated, Containerized and Monitored Cloud Deployment.**

<br>

<img src="https://img.shields.io/badge/AWS-EC2-orange?logo=amazonaws&logoColor=white" />
<img src="https://img.shields.io/badge/CI%2FCD-Jenkins-red?logo=jenkins&logoColor=white" />
<img src="https://img.shields.io/badge/Container-Docker-blue?logo=docker&logoColor=white" />
<img src="https://img.shields.io/badge/Orchestration-Docker_Compose-2496ED?logo=docker&logoColor=white" />
<img src="https://img.shields.io/badge/Monitoring-Prometheus-E6522C?logo=prometheus&logoColor=white" />
<img src="https://img.shields.io/badge/Visualization-Grafana-F46800?logo=grafana&logoColor=white" />

<br><br>

**Automated Deployment • Infrastructure Monitoring • Cloud Engineering**

<br>

[Application Repository](https://github.com/NiketanSarode/NovaTrust-Bank)  
[DevOps Repository](https://github.com/NiketanSarode/NovaTrust-Bank-DevOps)

</div>

---

## 📌 Overview

NovaTrust Bank is a Java Full Stack Banking Application that I extended with a practical DevOps implementation.

The objective was to move beyond application development and understand how an application is deployed, automated, and monitored in a cloud environment.

I implemented a deployment workflow using **Jenkins, Docker, Docker Compose and AWS EC2**, along with an infrastructure monitoring stack using **Prometheus, Node Exporter and Grafana**.

This project demonstrates the integration of application deployment and infrastructure monitoring into a single DevOps workflow.

### What I Implemented

- Automated application deployment using Jenkins CI/CD
- GitHub Webhook integration for pipeline triggering
- Docker-based application containerization
- Application and MySQL deployment using Docker Compose
- Cloud hosting on AWS EC2
- Infrastructure metrics collection using Prometheus
- Linux system monitoring using Node Exporter
- Grafana dashboard for infrastructure visualization
- CPU alert rule configuration in Grafana

---

## 🎯 Project Objectives

The project addresses common challenges encountered when deploying applications manually.

| Challenge | DevOps Implementation |
|---|---|
| Repeated manual deployment | Jenkins CI/CD pipeline |
| Application environment consistency | Docker |
| Managing application and database services | Docker Compose |
| Cloud application hosting | AWS EC2 |
| Infrastructure visibility | Prometheus and Node Exporter |
| Metrics visualization | Grafana |
| Identifying sustained high CPU usage | Grafana CPU alert rule |

The goal was to understand the complete deployment workflow rather than only running an application on a server.

---

## 🏗️ Architecture

### End-to-End DevOps Architecture

```text
                    DEVELOPER
                        |
                        | Push Code
                        v
                  GITHUB REPOSITORY
                        |
                        | Webhook
                        v
                    JENKINS
                 CI/CD PIPELINE
                        |
                +-------+-------+
                |               |
                v               v
          Checkout Code    Build Image
                |               |
                +-------+-------+
                        |
                        v
                 DOCKER COMPOSE
                        |
             +----------+----------+
             |                     |
             v                     v
      NOVATRUST APP             MYSQL
       CONTAINER              CONTAINER
             |                     |
             +----------+----------+
                        |
                        v
                   AWS EC2
                        |
                        |
              INFRASTRUCTURE MONITORING
                        |
                        v
                 NODE EXPORTER
                        |
                        v
                  PROMETHEUS
                        |
                        v
                   GRAFANA
              Dashboard & Alert Rule
```
<div align="center">

<img src="./architecture/architecture.png" alt="NovaTrust Bank DevOps Architecture" width="100%"/>

</div>

### Architecture Components

| Component | Responsibility |
|---|---|
| GitHub | Stores application source code |
| GitHub Webhook | Sends repository events to Jenkins |
| Jenkins | Executes the deployment pipeline |
| Docker | Packages the application into a container image |
| Docker Compose | Manages application and database services |
| AWS EC2 | Hosts the application and DevOps services |
| MySQL | Stores application data |
| Node Exporter | Exposes Linux system metrics |
| Prometheus | Scrapes and stores metrics |
| Grafana | Visualizes metrics and evaluates alert rules |

### Application Architecture

The application deployment consists of two primary services:

```text
             Docker Compose
                   |
          +--------+--------+
          |                 |
          v                 v
    Java Application      MySQL
       Container         Container
          |                 |
          +--------+--------+
                   |
             Docker Network
```

The application communicates with MySQL through the Docker Compose network.

A Docker named volume is used for MySQL data persistence so that database data can survive container recreation, provided the volume is retained.

---

## 🔄 CI/CD Pipeline

### Pipeline Workflow

```text
Developer Pushes Code
          |
          v
GitHub Repository
          |
          v
GitHub Webhook
          |
          v
Jenkins Pipeline
          |
          v
Checkout Application Source
          |
          v
Build Docker Image
          |
          v
Docker Compose Deployment
          |
          v
Application + MySQL
          |
          v
Deployment Verification
```

### Pipeline Execution

| Stage | Description |
|---|---|
| Source Code | Jenkins retrieves the application source from GitHub |
| Webhook Trigger | GitHub notifies Jenkins about repository changes |
| Checkout | Jenkins checks out the application repository |
| Build | Docker builds the application image |
| Deployment | Docker Compose deploys the application and database |
| Verification | Running containers and application logs are checked |

### Why Jenkins?

Jenkins was used to automate the deployment workflow and reduce repetitive manual operations.

The pipeline is defined as code using a `Jenkinsfile`, making the deployment process easier to understand, maintain and reproduce.

**Pipeline Configuration:** [`Jenkinsfile`](./Jenkinsfile)

---

## 🐳 Containerization with Docker

Docker is used to package the Java application into a container image.

The image contains the application and its required runtime environment, providing a consistent deployment approach.

### Docker Compose

Docker Compose manages the application and database services together.

```text
Docker Compose
     |
     +---- Application Service
     |
     +---- MySQL Service
```

### Why Docker Compose?

- Defines multiple services in one configuration
- Simplifies application and database deployment
- Provides service-to-service communication
- Makes container lifecycle management easier
- Reduces the need to start services individually

### Useful Commands

Build and start services:

```bash
docker compose up -d --build
```

Check running services:

```bash
docker compose ps
```

View logs:

```bash
docker compose logs -f
```

View a specific service:

```bash
docker compose logs -f <service-name>
```

Stop services:

```bash
docker compose down
```

**Configuration Files:**

- [`Dockerfile`](./Dockerfile)
- [`docker-compose.yml`](./docker-compose.yml)

---

## ☁️ AWS EC2 Deployment

AWS EC2 provides the cloud infrastructure for hosting the application and DevOps services.

The Ubuntu EC2 instance was configured with the required tools for:

- Application deployment
- Jenkins pipeline execution
- Docker container management
- Infrastructure monitoring

### Deployment Environment

| Component | Implementation |
|---|---|
| Cloud Provider | AWS |
| Compute | Amazon EC2 |
| Operating System | Ubuntu |
| Application Runtime | Docker Containers |
| Deployment Tool | Docker Compose |
| CI/CD Server | Jenkins |

The required network access was configured through EC2 security group rules.

Administrative and monitoring ports should be restricted to trusted IP addresses wherever possible.

---

## 📊 Infrastructure Monitoring

A successful deployment does not guarantee that the infrastructure will remain healthy.

Monitoring helps understand resource utilization and identify potential infrastructure issues.

This project uses the following monitoring stack:

```text
        AWS EC2
           |
           v
      NODE EXPORTER
           |
           | Exposes Linux Metrics
           v
       PROMETHEUS
           |
           | Scrapes & Stores Metrics
           v
        GRAFANA
           |
           +---- Infrastructure Dashboard
           |
           +---- CPU Alert Rule
```

### 1. Node Exporter

Node Exporter exposes Linux system metrics from the EC2 instance.

Metrics include:

- CPU utilization
- Memory usage
- Disk utilization
- Network activity
- System uptime

These metrics are made available to Prometheus for collection.

### 2. Prometheus

Prometheus collects and stores metrics as time-series data.

The configured monitoring targets include:

| Target | Purpose |
|---|---|
| Node Exporter | EC2 Linux infrastructure metrics |
| Prometheus | Prometheus server metrics |

The monitoring targets were verified through the Prometheus Targets page.

### 3. Grafana Dashboard

Grafana uses Prometheus as its data source.

The infrastructure dashboard provides visibility into the EC2 instance's resource utilization.

| Dashboard Panel | Purpose |
|---|---|
| CPU Usage | Monitor CPU utilization |
| Memory Usage | Observe memory consumption |
| Disk Usage | Track disk space utilization |
| Network | Visualize network activity |
| Uptime | Monitor system uptime |

### 4. CPU Alert Rule

A CPU alert rule was configured in Grafana to identify sustained high CPU utilization.

| Configuration | Value |
|---|---|
| CPU Threshold | 80% |
| Evaluation Interval | 1 minute |
| Pending Period | 2 minutes |
| Keep Firing For | 1 minute |

The alert rule was configured and visualized in Grafana.

A notification contact point was not configured in this implementation.

---

## 📸 Project Screenshots


The following screenshots showcase the deployment, CI/CD pipeline,
containerized application and infrastructure monitoring setup.

<!-- SCREENSHOTS:START -->

### Dashboard

<div align="center">

<img src="./screenshots/dashboard.png" alt="Dashboard" width="100%"/>

</div>

### Database Tables

<div align="center">

<img src="./screenshots/database-tables.png" alt="Database Tables" width="100%"/>

</div>

### Docker Compose,Yml

<div align="center">

<img src="./screenshots/docker-compose,yml.png" alt="Docker Compose,Yml" width="100%"/>

</div>

### Docker Images

<div align="center">

<img src="./screenshots/docker-images.png" alt="Docker Images" width="100%"/>

</div>

### Docker Volume

<div align="center">

<img src="./screenshots/docker-volume.png" alt="Docker Volume" width="100%"/>

</div>

### Grafana Alert Rules

<div align="center">

<img src="./screenshots/grafana-alert-rules.png" alt="Grafana Alert Rules" width="100%"/>

</div>

### Grafana Alert

<div align="center">

<img src="./screenshots/grafana-alert.png" alt="Grafana Alert" width="100%"/>

</div>

### Grafana Monitoring Dashboard (2)

<div align="center">

<img src="./screenshots/grafana-monitoring-dashboard (2).png" alt="Grafana Monitoring Dashboard (2)" width="100%"/>

</div>

### Grafana Monitoring Dashboard

<div align="center">

<img src="./screenshots/grafana-monitoring-dashboard.png" alt="Grafana Monitoring Dashboard" width="100%"/>

</div>

### Jenkins Stages

<div align="center">

<img src="./screenshots/jenkins-stages.png" alt="Jenkins Stages" width="100%"/>

</div>

### Landing Page

<div align="center">

<img src="./screenshots/landing-page.png" alt="Landing Page" width="100%"/>

</div>

### Login

<div align="center">

<img src="./screenshots/login.png" alt="Login" width="100%"/>

</div>

### Node Exporter Running

<div align="center">

<img src="./screenshots/node-exporter-running.png" alt="Node Exporter Running" width="100%"/>

</div>

### Profile

<div align="center">

<img src="./screenshots/profile.png" alt="Profile" width="100%"/>

</div>

### Prometheus Connection

<div align="center">

<img src="./screenshots/prometheus-connection.png" alt="Prometheus Connection" width="100%"/>

</div>

### Prometheus Running

<div align="center">

<img src="./screenshots/prometheus-running.png" alt="Prometheus Running" width="100%"/>

</div>

### Running Containers

<div align="center">

<img src="./screenshots/running-containers.png" alt="Running Containers" width="100%"/>

</div>

### Running Ec2 Instance

<div align="center">

<img src="./screenshots/running-ec2-instance.png" alt="Running Ec2 Instance" width="100%"/>

</div>

### Security Groups

<div align="center">

<img src="./screenshots/security-groups.png" alt="Security Groups" width="100%"/>

</div>

### Transaction

<div align="center">

<img src="./screenshots/transaction.png" alt="Transaction" width="100%"/>

</div>

### Webhook

<div align="center">

<img src="./screenshots/webhook.png" alt="Webhook" width="100%"/>

</div>

<!-- SCREENSHOTS:END -->
---

## 🛠️ Implementation Workflow

The project was implemented through the following steps.

### Step 1 — Prepare the AWS Environment

- Launch an Ubuntu EC2 instance
- Configure the required security group rules
- Connect to the instance through SSH
- Prepare the server environment

### Step 2 — Install Required Tools

Install and configure the required tools:

- Java
- Jenkins
- Docker
- Docker Compose
- Git
- Prometheus
- Node Exporter
- Grafana

### Step 3 — Configure Jenkins

- Access the Jenkins dashboard
- Install the required plugins
- Configure required credentials securely
- Create a pipeline job
- Connect the DevOps repository
- Configure the pipeline to use the Jenkinsfile

### Step 4 — Integrate GitHub Webhook

- Configure the webhook in GitHub
- Connect GitHub events with Jenkins
- Verify webhook delivery
- Confirm that the pipeline is triggered

### Step 5 — Build and Deploy Containers

- Retrieve the application source code
- Build the Docker image
- Deploy the application and MySQL using Docker Compose
- Verify the running containers
- Check application logs

### Step 6 — Configure Monitoring

- Configure Node Exporter
- Configure Prometheus scraping
- Verify monitoring targets
- Configure Prometheus as the Grafana data source
- Create infrastructure dashboard panels
- Configure the CPU alert rule

---

## 🧠 Challenges and Key Learnings

This project helped me understand how application development connects with deployment automation and infrastructure monitoring.

### Technical Learnings

| Area | Learning |
|---|---|
| AWS EC2 | Preparing a cloud server for application deployment |
| Jenkins | Building and executing a CI/CD pipeline |
| GitHub Webhook | Automating pipeline triggers |
| Docker | Containerizing a Java application |
| Docker Compose | Managing application and database services |
| MySQL Persistence | Understanding database storage and container lifecycle |
| Prometheus | Configuring metrics collection |
| Node Exporter | Exposing Linux infrastructure metrics |
| Grafana | Building dashboards and configuring alert rules |
| Troubleshooting | Analyzing logs and resolving deployment issues |

### Key Takeaways

- Application deployment can be automated through CI/CD.
- Docker provides a consistent application packaging approach.
- Docker Compose simplifies multi-container deployment.
- Database persistence must be handled separately from container lifecycle.
- Infrastructure monitoring provides visibility into server health.
- Metrics become more useful when presented through dashboards.
- Deployment and monitoring are complementary parts of a DevOps workflow.

---

## 🔧 Troubleshooting

| Issue | What to Check |
|---|---|
| Jenkins pipeline does not trigger | Webhook delivery and Jenkins job configuration |
| Repository cloning fails | Repository URL and configured credentials |
| Docker image build fails | Dockerfile and build logs |
| Application container exits | Application startup logs |
| Application cannot connect to MySQL | Database configuration and service connectivity |
| Docker Compose services fail | Compose configuration and container logs |
| Prometheus target is DOWN | Exporter status and scrape configuration |
| Grafana dashboard shows no data | Prometheus data source and queries |
| CPU alert does not fire | Query, threshold and evaluation conditions |

### Useful Debugging Commands

```bash
docker ps
```

```bash
docker compose ps
```

```bash
docker compose logs -f
```

```bash
docker compose logs <service-name>
```

---

## 🔮 Future Improvements

The following enhancements can extend the project further:

- [ ] Configure Grafana notification contact points
- [ ] Implement HTTPS using Nginx and SSL certificates
- [ ] Push application images to Amazon ECR
- [ ] Add automated application testing to the CI/CD pipeline
- [ ] Implement automated rollback for failed deployments
- [ ] Add application-level monitoring
- [ ] Improve IAM permissions and network security
- [ ] Explore deployment using Amazon ECS or Kubernetes

These are planned improvements and are not part of the current implementation.

---

## 📁 Repository Structure

```text
NovaTrust-Bank-DevOps/
│
├── architecture/
│   └── architecture.png
│
├── documentation/
│   └── Project implementation documentation
│
├── screenshots/
│   ├── jenkins-pipeline.png
│   ├── github-webhook.png
│   ├── docker-deployment.png
│   ├── prometheus-targets.png
│   ├── grafana-dashboard.png
│   └── grafana-alert-rule.png
│
├── Dockerfile
├── Jenkinsfile
├── docker-compose.yml
└── README.md
```

---

## 👨‍💻 Author

<div align="center">

### Niketan Sarode

DevOps | Cloud Computing | CI/CD | Infrastructure Monitoring

[GitHub Profile](https://github.com/NiketanSarode)

<br>

### Project Repositories

[🏦 NovaTrust Bank — Full Stack Application](https://github.com/NiketanSarode/NovaTrust-Bank)

[⚙️ NovaTrust Bank — DevOps Implementation](https://github.com/NiketanSarode/NovaTrust-Bank-DevOps)

</div>

---

<div align="center">

**Building applications is one part of engineering.  
Automating, deploying and monitoring them is another.**

⭐ If you find this project useful, consider giving the repository a star.

</div>
