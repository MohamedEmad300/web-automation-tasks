# Task 4: System Architecture Diagram

## Description
Design a comprehensive system architecture diagram for a distributed web crawling/automation platform. The diagram must cover message queuing, horizontally-scalable worker nodes, a SQL database, a monitoring stack across multiple microservices, and failover/recovery mechanisms.

## To Do
- [ ] Choose a diagramming tool (e.g. draw.io, Lucidchart, Mermaid, Excalidraw)
- [ ] Design and include the following components:
  - [ ] **RabbitMQ** message queue for task distribution (exchanges, queues, bindings)
  - [ ] **Worker node architecture** with horizontal scaling (multiple worker instances)
  - [ ] **SQL Database** (define schema or at least role in the system)
  - [ ] **Monitoring stack** with integration points for:
    - [ ] System Health service
    - [ ] System Current Load service
    - [ ] System Error Logging service
  - [ ] **Failover and recovery mechanisms** (e.g. dead-letter queues, worker restart policies, DB replication)
- [ ] Export the diagram as an image (PNG/SVG) or embed it as a Mermaid diagram
- [ ] Write a brief explanation of design decisions
- [ ] Place the diagram and explanation in a `/task-4` directory in the repo
