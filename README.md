Project Title:-
Gamers Quiz Web Application

Video Demo:  <URL HERE>

Description:

Project Description: Gamers Quiz Web Application

This project is a Gamers Quiz Web Application designed to test users' knowledge of video games. It is built using Flask, HTML, CSS, and JavaScript, with a SQLite database to store user scores. The application is structured into several files, each serving a specific purpose. Here's a breakdown of the project:


app.py (Main Flask Application)
The core of the application, handling routing, database interactions, and quiz logic. It initializes a SQLite database to store user scores and defines routes for the homepage, name input, quiz, and results. The quiz questions are hardcoded, and the application uses session management to track the user's name. Scores are calculated and stored in the database, with a leaderboard displaying the top 10 scores.

layout.html (Base Template)
The base template provides a consistent structure for all pages. It includes a header with the application title and a main content area that child templates fill dynamically. The template links to the styles.css file and ensures responsiveness with a meta viewport tag.

index.html (Homepage)
The landing page features a hero section with a welcoming message and a button to start the quiz. Below, a features section highlights the quiz's key aspects, such as a wide range of questions and instant results. The design is clean and modern, with gradient backgrounds and hover effects.

name.html (Name Input Page)
This page collects the user's name through a simple form. The input field and button are styled with a futuristic design, including semi-transparent backgrounds, glowing effects, and smooth transitions. The name is stored in the session and used throughout the quiz.

quiz.html (Quiz Page)
The quiz page dynamically displays shuffled questions and multiple-choice options. Each question is presented in a card format, with radio buttons for selecting answers. The design is user-friendly, with hover effects on options and a submit button at the bottom to calculate the score.

result.html (Results Page)
After completing the quiz, users see their score as a fraction and percentage, with an animated progress bar. A leaderboard shows the top 10 scores from the database, ranked in a table. The page includes a button to return to the homepage for another attempt.

styles.css (Styling File)
This file contains all CSS styles, using gradients, shadows, and animations for a modern look. It includes responsive design with media queries, glassmorphism effects for forms and cards, and dark mode support based on system preferences. Hover and focus effects enhance interactivity.

SQLite Database (database.db)
The database stores user scores, with a table named scores tracking names and quiz results. It is initialized when the application starts and used to display the leaderboard.

Special Features

Session management to track the user's name.

Randomized questions and options for a unique experience.

Animated progress bar and leaderboard on the results page.

Futuristic design with gradients, shadows, and glassmorphism.

Responsive design for all screen sizes.

A username can not be duplicated.
