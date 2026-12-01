/*
 * BIT235 Object Oriented Programming - Assessment 2, Part A (Admin Login)
 * Student Name: Yu Yilu
 * Student ID  : 1580508
 */
package com.bit235.wiki.model;

/**
 * A simple model class that holds the one admin account accepted by the wiki.
 *
 * A record is a short way to write an immutable class: Java generates the
 * constructor, the getters (username() and password()) and equals/hashCode
 * automatically, so we only declare the two fields here.
 */
public record Admin(String username, String password) {
}
