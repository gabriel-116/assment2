# BIT235 Assessment 2 – Part A: Wiki Administrator Login

Student Name: `Yu Yilu`
Student ID: `1580508`

A Spring Boot application that shows a login page, checks a hard coded username
and password, and then shows either a welcome page or an error page.

## Requirements

- JDK 17 or newer
- Maven (IntelliJ IDEA and Eclipse both include one)

## How to run

1. Open the `bit235` folder as a Maven project in your IDE.
2. Run `WikiApplication.java`, **or** from a terminal in this folder run:

   ```bash
   mvn spring-boot:run
   ```

3. Open <http://localhost:8080> in a browser. You are redirected to the login page.

## Test data

| Username | Password |
|----------|----------|
| `yilu`   | `123`    |

Any other combination shows the error page.

## Project structure (MVC)

```
src/main/java/com/bit235/wiki/
├── WikiApplication.java          starts the application
├── controller/LoginController.java   handles GET / and GET|POST /login
├── service/LoginService.java         validates the submitted credentials
├── repository/AdminRepository.java   stores the hard coded admin account
└── model/Admin.java                  holds the username and password

src/main/resources/
├── templates/login.html          the login form
├── templates/welcome.html        shown after a successful login
├── templates/error.html          shown after a failed login
├── static/css/style.css          shared styling
└── application.properties        server port and Thymeleaf settings
```

## Before submitting

The hard coded account is `yilu` / `123` (set in `AdminRepository.java`) and the
student name and ID are already filled in at the top of every source file.

1. Zip the `bit235` folder and upload it to the "Assessment 2 – Part #1" box.
2. Push the project to GitHub and put the link in the assessment document,
   if you are using the GitHub option.
