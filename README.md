# Chatbot Project

This project implements a chatbot using Python for Q&A and SpringBoot for backend services with PostgreSQL database integration.

## Prerequisites

- Java 17
- Maven
- Python 3
- PostgreSQL

## Setup

1. Set up PostgreSQL database named 'chatbot' with user 'postgres' and password 'password'. Update `java/src/main/resources/application.properties` if needed.

2. Insert some sample data into request_status table, e.g., `INSERT INTO request_status (request_id, status) VALUES ('123', 'In Progress');`

3. For Java: `cd java; mvn clean install`

4. For Python: `cd python; pip install -r requirements.txt`

## Running

1. Start SpringBoot: `cd java; mvn spring-boot:run`

2. Run Python chatbot: `cd python; python chatbot.py`

## Usage

Interact with the chatbot in the terminal. For status-related queries, it will ask for the request ID and query the database via the SpringBoot API.