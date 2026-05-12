# Vulnerability Report

## Title:
User Input Reflection in Search Endpoint

## Summary:
The /search endpoint reflects user input directly in the HTTP response without proper sanitization.

## Endpoint:
/ search

## Steps to Reproduce:
1. Visit http://127.0.0.1:5000/search?q=test
2. Observe the response output
3. Input is displayed directly in response

## Expected Behavior:
User input should be safely encoded before rendering.

## Actual Behavior:
Raw input is returned in response without filtering.

## Impact:
Low severity in current environment, but could lead to security risks in real-world deployment such as injection or UI manipulation.

## Recommendation:
- Sanitize user input
- Encode output before rendering
- Implement input validation rules
