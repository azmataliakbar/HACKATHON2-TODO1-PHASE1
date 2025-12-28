# Manual Test Plan for Todo App

## Overview
This document outlines the manual test plan for the Todo application.

## Test Cases

### 1. Adding Tasks
- **Test ID**: TC001
- **Objective**: Verify that users can add new tasks
- **Steps**:
  1. Run the application
  2. Enter "add" command
  3. Provide a task title
  4. Optionally provide a task description
- **Expected Result**: Task is added to the list with a unique ID and "pending" status

### 2. Listing Tasks
- **Test ID**: TC002
- **Objective**: Verify that users can view all tasks
- **Steps**:
  1. Run the application
  2. Enter "list" command
- **Expected Result**: All tasks are displayed with their ID, title, and status

### 3. Completing Tasks
- **Test ID**: TC003
- **Objective**: Verify that users can mark tasks as completed
- **Steps**:
  1. Run the application
  2. Add at least one task
  3. Enter "complete <task_id>" command
- **Expected Result**: Task status changes to "completed"

### 4. Marking Tasks as In Progress
- **Test ID**: TC004
- **Objective**: Verify that users can mark tasks as in progress
- **Steps**:
  1. Run the application
  2. Add at least one task
  3. Enter "in-progress <task_id>" command
- **Expected Result**: Task status changes to "in_progress"

### 5. Deleting Tasks
- **Test ID**: TC005
- **Objective**: Verify that users can delete tasks
- **Steps**:
  1. Run the application
  2. Add at least one task
  3. Enter "delete <task_id>" command
- **Expected Result**: Task is removed from the list

### 6. Invalid Commands
- **Test ID**: TC006
- **Objective**: Verify that the application handles invalid commands
- **Steps**:
  1. Run the application
  2. Enter an invalid command
- **Expected Result**: Application shows available commands

### 7. Non-existent Task Operations
- **Test ID**: TC007
- **Objective**: Verify that the application handles operations on non-existent tasks
- **Steps**:
  1. Run the application
  2. Enter "complete 999" (or any ID that doesn't exist)
- **Expected Result**: Application shows appropriate error message

## Test Environment
- Python 3.11.9+
- UV package manager
- Windows/Linux/MacOS

## Test Data
- Task titles: "Buy groceries", "Complete project", "Call mom"
- Descriptions: Optional, can be empty or contain text

## Pass/Fail Criteria
- All test cases pass without application crashes
- Expected results match actual results
- Error handling works as designed