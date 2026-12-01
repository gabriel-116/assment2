/*
 * BIT235 Object Oriented Programming - Assessment 2, Part A (Admin Login)
 * Student Name: Yu Yilu
 * Student ID  : 1580508
 */
package com.bit235.wiki.controller;

import com.bit235.wiki.service.LoginService;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestParam;

/**
 * The "C" in MVC: it receives the browser request, calls the service for the
 * business logic and chooses which view (HTML page) is sent back.
 */
@Controller
public class LoginController {

    // The service that performs the username/password check.
    private final LoginService loginService;

    // Constructor injection of the service bean, as in LoginService.
    public LoginController(LoginService loginService) {
        this.loginService = loginService;
    }

    /**
     * GET / -> the site root. The user has not logged in yet, so we simply
     * redirect the browser to the login page instead of showing content.
     * "redirect:" tells Spring to send an HTTP 302 to that URL.
     */
    @GetMapping("/")
    public String home() {
        return "redirect:/login";
    }

    /**
     * GET /login -> shows the empty login form.
     * The returned string is the view name, so Thymeleaf renders
     * src/main/resources/templates/login.html.
     */
    @GetMapping("/login")
    public String showLoginForm() {
        return "login";
    }

    /**
     * POST /login -> handles the submitted form.
     *
     * @RequestParam reads the "username" and "password" inputs from the
     * submitted form (the name attributes in login.html) and passes them in as
     * method arguments.
     *
     * @param model the object used to pass data from the controller to the
     *              view, so the page can display it with ${...}
     */
    @PostMapping("/login")
    public String handleLogin(@RequestParam String username,
                              @RequestParam String password,
                              Model model) {

        // Ask the service whether the credentials are acceptable.
        if (loginService.authenticate(username, password)) {

            // Success: put the username in the model so welcome.html can greet
            // the user by name, then render the welcome page.
            model.addAttribute("username", username);
            return "welcome";
        }

        // Failure: send the error message and the typed username to the error
        // page, so the user can see what went wrong and try again.
        model.addAttribute("errorMessage", "Invalid username or password. Please try again.");
        return "error";
    }
}
