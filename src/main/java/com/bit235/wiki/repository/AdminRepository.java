/*
 * BIT235 Object Oriented Programming - Assessment 2, Part A (Admin Login)
 * Student Name: Yu Yilu
 * Student ID  : 1580508
 */
package com.bit235.wiki.repository;

import com.bit235.wiki.model.Admin;
import org.springframework.stereotype.Repository;

/**
 * The "data" layer of the application.
 *
 * There is no database in this submission, so the only admin account is hard
 * coded here. Putting it in a repository means the service layer does not care
 * where the account comes from: if a database is added in Assessment 3, only
 * this class has to change.
 */
@Repository
public class AdminRepository {

    // The one acceptable username: your first name in lower case.
    private static final String ADMIN_USERNAME = "yilu";

    // The one acceptable password, as required by the assessment (always "123").
    private static final String ADMIN_PASSWORD = "123";

    /**
     * Returns the stored admin account.
     * A new Admin object is built from the two constants above, so the rest of
     * the application never sees the hard coded strings directly.
     */
    public Admin findAdmin() {
        return new Admin(ADMIN_USERNAME, ADMIN_PASSWORD);
    }
}
