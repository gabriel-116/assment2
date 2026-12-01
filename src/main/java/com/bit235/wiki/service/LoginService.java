/*
 * BIT235 Object Oriented Programming - Assessment 2, Part A (Admin Login)
 * Student Name: Yu Yilu
 * Student ID  : 1580508
 */
package com.bit235.wiki.service;

import com.bit235.wiki.model.Admin;
import com.bit235.wiki.repository.AdminRepository;
import org.springframework.stereotype.Service;

/**
 * The business logic of the application: deciding whether the submitted
 * username and password are acceptable.
 *
 * The controller only asks a yes/no question, so all the checking rules live
 * in one place here, which keeps the controller small and makes the logic easy
 * to test.
 */
@Service
public class LoginService {

    // The repository that supplies the acceptable account.
    private final AdminRepository adminRepository;

    /**
     * Constructor injection: Spring creates the repository bean, passes it in
     * here and stores it in the field above. No "new AdminRepository()" is
     * needed, which keeps the classes loosely coupled.
     */
    public LoginService(AdminRepository adminRepository) {
        this.adminRepository = adminRepository;
    }

    /**
     * Validates the form input and compares it with the stored admin account.
     *
     * @param username the value typed into the username box (may be null)
     * @param password the value typed into the password box (may be null)
     * @return true only when both fields were filled in AND both match
     */
    public boolean authenticate(String username, String password) {

        // Step 1: reject an empty form so the comparison below is never
        // done with missing values. isBlank() also catches spaces only.
        if (username == null || username.isBlank() || password == null || password.isBlank()) {
            return false;
        }

        // Step 2: get the one acceptable account from the repository.
        Admin admin = adminRepository.findAdmin();

        // Step 3: both values must match, so the two checks are joined with &&.
        // equals() compares the text itself, not the object references.
        return admin.username().equals(username) && admin.password().equals(password);
    }
}
