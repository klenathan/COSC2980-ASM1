# Task 3 Architecture

## Goal

Write at least 100 words describing a preliminary plan for Assessment 3.

The quality is not strictly assessed, but the response should be clear enough to show early planning.

## Required Content

The response should mention:

- Motivation
- Objective
- Possible system components
- Proposed functions
- Possible AWS services and/or external APIs for each component
- References in IEEE style where needed

## Suggested Topic

A practical topic for Assessment 3 is a cloud-based study planner and reminder system for university students.

Possible motivation:

- Students manage assignments, tutorials, exams, group work, and deadlines across many tools.
- A cloud application can centralize schedules, reminders, and task status.

Possible objective:

- Build a web app that lets students create study tasks, track deadlines, receive reminders, and view upcoming workload.

Possible components:

- Web frontend
- User/task API
- Database
- Notification worker
- Authentication
- External calendar integration

Possible AWS services:

- AWS Elastic Beanstalk or AWS App Runner for the web application
- Amazon API Gateway and AWS Lambda for API endpoints
- Amazon DynamoDB or Amazon RDS for task storage
- Amazon S3 for uploaded files
- Amazon SNS or Amazon SES for notifications
- Amazon Cognito for user accounts
- Amazon EventBridge for scheduled reminders

Possible external APIs:

- Google Calendar API
- Microsoft Graph Calendar API

## Draft Response Template

Replace bracketed placeholders before submission.

```text
For Assessment 3, my preliminary plan is to design a cloud-based study planner for university students. The motivation is that students often manage assignment deadlines, tutorials, exams, and group meetings across different systems, which can make it difficult to identify urgent work and plan study time effectively. The objective is to build a web application that allows users to create study tasks, record deadlines, attach useful files, and receive reminders before important due dates.

The possible system components include a web frontend, an application API, a database, a file storage component, and a notification component. The frontend could allow students to add, edit, and complete tasks. The API could process user requests and apply validation rules. Amazon DynamoDB or Amazon RDS could store task and user data, while Amazon S3 could store uploaded notes or assignment files. Amazon EventBridge and AWS Lambda could run scheduled reminder checks, and Amazon SNS or Amazon SES could send reminder notifications. Amazon Cognito could be used for user registration and login. A possible external API is the Google Calendar API, which could synchronize important deadlines with a student calendar.
```

## References

Add IEEE references if external APIs, AWS documentation, or third-party sources are cited. Example placeholders:

```text
[1] Amazon Web Services, "Amazon DynamoDB Documentation," AWS. [Online]. Available: https://docs.aws.amazon.com/dynamodb/
[2] Google, "Google Calendar API Overview," Google for Developers. [Online]. Available: https://developers.google.com/calendar/api
```

## Completion Checklist

- Response is at least 100 words.
- Motivation is included.
- Objective is included.
- Components are included.
- Functions are included.
- AWS services and/or external APIs are included.
- References are included if needed.
- Final response is placed in `student.txt` with student name and student number.
