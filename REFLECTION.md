# IS601 Module 13 — Assignment Reflection

**GitHub Repository:** https://github.com/alb641/IS601---MOD13

## Overview

Module 13 focused on extending the FastAPI Calculator application by adding JWT-based user registration and login functionality. Building on the database and authentication work from Module 12, I worked on connecting the registration and login process to PostgreSQL while ensuring passwords were securely hashed and user information was validated.

This assignment helped me better understand how the frontend, backend, database, and authentication process work together in an application.

## Implementation and Testing

I worked on adding browser-based registration and login pages using HTML and JavaScript. The registration page collects user information and performs client-side password validation before sending the information to the backend. The login page allows users to authenticate using their username or email and password.

On the backend, the existing registration and login API routes handle account creation and authentication. Passwords are hashed before being stored in PostgreSQL, and successful login returns a JWT access token. The login page stores that token in local storage.

I also added Playwright end-to-end tests to verify the registration and login process, including successful registration, incorrect login credentials, successful login, and rejection of a short password.

My final local test run resulted in **96 passing tests, 1 skipped test, and 0 failures**, with 83% overall code coverage.

## Challenges Encountered

One important part of this assignment was making sure the new registration and login pages worked with the existing backend routes and database functionality without breaking the calculator features from previous modules.

I also had to make sure the automated tests used the correct test database. My local development database and test database were separate, so I configured the environment variables before running the full test suite. This helped ensure that the tests were using the intended database rather than my regular development database.

Another part of the assignment involved configuring GitHub Actions to publish the Module 13 Docker image. Since this was a separate repository from Module 12, I had to add the Docker Hub username and access token as repository secrets so the workflow could authenticate when publishing the image.

## Reflection

This module helped me understand how the different parts of an application connect. I learned more about how information moves from a browser form to a backend API, how the backend validates and stores that information, and how JWT authentication allows users to log in securely.

I also became more comfortable using automated tests to check whether new changes affect existing functionality. Getting 96 tests to pass was a good way to verify that the new registration and login features worked alongside the previous calculator functionality.

Overall, Module 13 gave me more experience working with frontend forms, backend authentication, PostgreSQL, Playwright, and GitHub Actions. It also reinforced the importance of checking database configurations and testing changes before pushing them to GitHub.

**GitHub Repository:** https://github.com/alb641/IS601-MOD13
