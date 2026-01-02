# Research Findings: Advanced Todo Features Implementation

## Decision: Natural Language Date Parsing Implementation

### Decision
Implement natural language date parsing using Python's standard library only, with a combination of datetime parsing and relative date calculations.

### Rationale
The requirement is to use only Python standard library, so we cannot use external libraries like `dateutil.parser`. Instead, we'll implement a simple parser that handles common expressions like "tomorrow", "next week", etc., and falls back to strict format parsing.

### Alternatives Considered
1. Using `dateutil.parser` (external library) - Rejected due to constraint of using only standard library
2. Strict format only (YYYY-MM-DD) - Rejected as it doesn't meet the requirement for natural language support
3. Simple keyword-based parser with datetime arithmetic - Chosen approach

### Implementation Approach
```python
from datetime import datetime, timedelta

def parse_date_string(date_str):
    date_str = date_str.lower().strip()
    today = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
    
    if date_str == "today":
        return today
    elif date_str == "tomorrow":
        return today + timedelta(days=1)
    elif date_str == "yesterday":
        return today - timedelta(days=1)
    # ... additional relative date handling
    else:
        # Try to parse strict format like "YYYY-MM-DD" or "YYYY-MM-DD HH:MM"
        try:
            if " " in date_str or "-" in date_str:
                # Handle "YYYY-MM-DD HH:MM" or "YYYY-MM-DD"
                formats = ["%Y-%m-%d", "%Y-%m-%d %H:%M", "%Y-%m-%d %H:%M:%S"]
                for fmt in formats:
                    try:
                        return datetime.strptime(date_str, fmt)
                    except ValueError:
                        continue
        except ValueError:
            pass
        
        # If no format matches, return None or raise exception
        return None
```

## Decision: Recurrence Pattern Implementation

### Decision
Implement recurrence using timedelta arithmetic for basic patterns (daily, weekly, monthly, yearly).

### Rationale
Using timedelta provides accurate date calculations for daily and weekly patterns. For monthly and yearly patterns, we'll add the appropriate number of days (approximately 30 for monthly, 365 for yearly) while handling edge cases.

### Alternatives Considered
1. Complex recurrence rules (e.g., "every 2nd Tuesday of the month") - Rejected as too complex for this implementation
2. Simple day/month/year addition - Chosen approach with basic edge case handling

### Implementation Approach
```python
def calculate_next_date(current_due, rule):
    if not current_due:
        return None
    
    if rule == "daily":
        return current_due + timedelta(days=1)
    elif rule == "weekly":
        return current_due + timedelta(weeks=1)
    elif rule == "monthly":
        # Approximate: add 30 days, but handle month boundaries properly
        try:
            # Try to add one month by adjusting the month
            if current_due.month == 12:
                next_date = current_due.replace(year=current_due.year + 1, month=1)
            else:
                next_date = current_due.replace(month=current_due.month + 1)
        except ValueError:
            # Handle case where day doesn't exist in next month (e.g., Jan 31 -> Feb 31)
            # Move to last day of next month
            if current_due.month == 12:
                next_month = 1
                next_year = current_due.year + 1
            else:
                next_month = current_due.month + 1
                next_year = current_due.year
            
            # Get the last day of the next month
            if next_month in [1, 3, 5, 7, 8, 10, 12]:
                last_day = 31
            elif next_month in [4, 6, 9, 11]:
                last_day = 30
            else:  # February
                if next_year % 4 == 0 and (next_year % 100 != 0 or next_year % 400 == 0):
                    last_day = 29  # Leap year
                else:
                    last_day = 28
            
            next_date = current_due.replace(year=next_year, month=next_month, day=last_day)
        
        return next_date
    elif rule == "yearly":
        try:
            # Try to add one year
            next_date = current_due.replace(year=current_due.year + 1)
        except ValueError:
            # Handle leap year case (Feb 29 -> Feb 28 in non-leap year)
            next_date = current_due.replace(year=current_due.year + 1, day=28)
        
        return next_date
    else:
        return None
```

## Decision: Overdue Task Detection

### Decision
Implement overdue detection by comparing task's due date with current datetime, marking tasks as overdue if their due date is in the past and they're not completed.

### Rationale
This is a straightforward approach that aligns with the common understanding of "overdue" - tasks that were due before now and are not yet completed.

### Implementation Approach
```python
def is_overdue(task):
    if not task.due_date or task.completed:
        return False
    return task.due_date < datetime.now()
```

## Decision: Due Today Detection

### Decision
Implement due-today detection by checking if a task's due date falls within the current day (from 00:00:00 to 23:59:59).

### Rationale
This allows for proper reminder functionality, identifying tasks that are due today specifically, separate from overdue tasks.

### Implementation Approach
```python
def is_due_today(task):
    if not task.due_date or task.completed:
        return False
    
    today_start = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
    today_end = today_start + timedelta(days=1) - timedelta(microseconds=1)
    
    return today_start <= task.due_date <= today_end
```