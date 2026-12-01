/*
 * BIT235 Object Oriented Programming - Assessment 2, Part A (Admin Login)
 * Student Name: Yu Yilu
 * Student ID  : 1580508
 */
package com.bit235.wiki;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;

/**
 * Entry point of the application.
 *
 * @SpringBootApplication turns on auto-configuration (it creates the embedded
 * Tomcat web server and wires Spring MVC for us) and tells Spring to scan this
 * package and all sub-packages for classes annotated with @Controller,
 * @Service and @Repository.
 */
@SpringBootApplication
public class WikiApplication {

    /**
     * The JVM starts here. SpringApplication.run(...) boots the application
     * context and starts the web server on port 8080 so a browser can connect.
     */
    public static void main(String[] args) {
        SpringApplication.run(WikiApplication.class, args);
    }
}
