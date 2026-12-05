# tests/e2e/test_e2e.py
from uuid import uuid4
import pytest  # Import the pytest framework for writing and running tests
from playwright.sync_api import expect

# The following decorators and functions define E2E tests for the FastAPI calculator application.

@pytest.mark.e2e
def test_hello_world(page, fastapi_server):
    """
    Test that the homepage displays "Hello World".

    This test verifies that when a user navigates to the homepage of the application,
    the main header (`<h1>`) correctly displays the text "Hello World". This ensures
    that the server is running and serving the correct template.
    """
    # Navigate the browser to the homepage URL of the FastAPI application.
    page.goto('http://localhost:8000')
    
    # Use an assertion to check that the text within the first <h1> tag is exactly "Hello World".
    # If the text does not match, the test will fail.
    assert page.inner_text('h1') == 'Hello World'

@pytest.mark.e2e
def test_calculator_add(page, fastapi_server):
    """
    Test the addition functionality of the calculator.

    This test simulates a user performing an addition operation using the calculator
    on the frontend. It fills in two numbers, clicks the "Add" button, and verifies
    that the result displayed is correct.
    """
    # Navigate the browser to the homepage URL of the FastAPI application.
    page.goto('http://localhost:8000')
    
    # Fill in the first number input field (with id 'a') with the value '10'.
    page.fill('#a', '10')
    
    # Fill in the second number input field (with id 'b') with the value '5'.
    page.fill('#b', '5')
    
    # Click the button that has the exact text "Add". This triggers the addition operation.
    page.click('button:text("Add")')
    
    # Use an assertion to check that the text within the result div (with id 'result') is exactly "Result: 15".
    # This verifies that the addition operation was performed correctly and the result is displayed as expected.
    expect(page.locator('#result')).to_have_text('Result: 15', timeout=10000)

@pytest.mark.e2e
def test_calculator_divide_by_zero(page, fastapi_server):
    """
    Test the divide by zero functionality of the calculator.

    This test simulates a user attempting to divide a number by zero using the calculator.
    It fills in the numbers, clicks the "Divide" button, and verifies that the appropriate
    error message is displayed. This ensures that the application correctly handles invalid
    operations and provides meaningful feedback to the user.
    """
    # Navigate the browser to the homepage URL of the FastAPI application.
    page.goto('http://localhost:8000')
    
    # Fill in the first number input field (with id 'a') with the value '10'.
    page.fill('#a', '10')
    
    # Fill in the second number input field (with id 'b') with the value '0', attempting to divide by zero.
    page.fill('#b', '0')
    
    # Click the button that has the exact text "Divide". This triggers the division operation.
    page.click('button:text("Divide")')
    
    # Use an assertion to check that the text within the result div (with id 'result') is exactly
    # "Error: Cannot divide by zero!". This verifies that the application handles division by zero
    # gracefully and displays the correct error message to the user.
    expect(page.locator('#result')).to_have_text(
        'Error: Cannot divide by zero!',
        timeout=10000
    )

@pytest.mark.e2e
def test_register_and_login_flow(page, fastapi_server, setup_test_database):
    """Test registration, incorrect login, and successful login."""

    user_id = uuid4().hex[:10]
    username = f"testuser{user_id}"
    email = f"{username}@example.com"
    password = "SecurePass123"

    # Open registration page
    page.goto("http://127.0.0.1:8000/register")
    expect(page.locator("h1")).to_have_text("Create Account")

    # Complete registration form
    page.fill("#first_name", "Test")
    page.fill("#last_name", "User")
    page.fill("#email", email)
    page.fill("#username", username)
    page.fill("#password", password)
    page.click('button[type="submit"]')

    # Confirm registration
    expect(page.locator("#message")).to_contain_text(
        "Registration successful",
        timeout=10000
    )

    # Open login page
    page.goto("http://127.0.0.1:8000/login")

    # Incorrect password should be rejected
    page.fill("#username", username)
    page.fill("#password", "WrongPass123")
    page.click('button[type="submit"]')

    expect(page.locator("#message")).to_contain_text(
        "Invalid username or password",
        timeout=10000
    )

    # Correct password should work
    page.fill("#password", password)
    page.click('button[type="submit"]')

    expect(page.locator("#message")).to_have_text(
        "Login successful!",
        timeout=10000
    )

    # Confirm JWT was saved in browser storage
    token = page.evaluate("localStorage.getItem('access_token')")
    assert token is not None
    assert len(token) > 0


@pytest.mark.e2e
def test_registration_rejects_short_password(
    page, fastapi_server, setup_test_database
):
    """Test that the registration page rejects a short password."""

    page.goto("http://127.0.0.1:8000/register")

    page.fill("#first_name", "Test")
    page.fill("#last_name", "User")
    page.fill("#email", "shortpassword@example.com")
    page.fill("#username", "shortpassworduser")
    page.fill("#password", "Ab1")

    page.click('button[type="submit"]')

    expect(page.locator("#message")).to_contain_text(
        "Password must be at least 6 characters",
        timeout=5000
    )