# Assessment Report System

This system provides a complete assessment reporting functionality that displays candidate performance and detailed question-by-question results.

## Features

### 1. Assessment Report Page
- **Candidate Information**: Name, email, and PAN number
- **Performance Metrics**: 
  - Total questions
  - Correct answers (green)
  - Wrong answers (red)
  - Not attempted (yellow)
- **Selection Status**: Automatically calculated based on performance
- **Performance Breakdown**: Visual pie chart showing answer distribution
- **Candidate Feedback**: Shows feedback if submitted by candidate
- **Result Overview Button**: Links to detailed question view

### 2. Result Overview Page
- **Question-by-Question Analysis**: Shows each question with:
  - Full question text
  - All answer options
  - Candidate's selected answer
  - Correct answer
  - Result status (Correct/Wrong/Not Attempted)
- **Color-coded Results**: 
  - Green for correct answers
  - Red for wrong answers
  - Yellow for not attempted
- **Back Navigation**: Easy return to assessment report

## How It Works

### Data Flow
1. **Candidate takes assessment** → Answers stored in `CandidateAnswer` model
2. **Assessment Report View** → Calculates performance metrics
3. **Result Overview View** → Fetches detailed question data
4. **Templates** → Display formatted results

### Performance Calculation
```python
total_questions = answers.count()
correct_answers = answers.filter(is_correct=True).count()
wrong_answers = answers.filter(is_correct=False, candidate_option__isnull=False).exclude(candidate_option="").count()
not_attempted = answers.filter(Q(candidate_option__isnull=True) | Q(candidate_option="")).count()
percentage = (correct_answers / total_questions * 100) if total_questions > 0 else 0
```

### Selection Criteria
- **Fresher Level**: 50% cutoff
- **Intermediate Level**: 60% cutoff  
- **Experience Level**: 70% cutoff

## Files Modified/Created

### Backend (Django Views)
- `employer_app/views.py`:
  - `assessment_report_view()` - Enhanced performance calculation
  - `result_overview_view()` - Improved question data processing

### Frontend (Templates)
- `templates/automatic_pages/assessment_report.html` - Main report page
- `templates/automatic_pages/result_overview.html` - Detailed question view

### Test Script
- `test_assessment_report.py` - Creates sample data for testing

## Usage Instructions

### 1. Run the Test Script
```bash
python test_assessment_report.py
```

This will create:
- Sample assessment (Python Fundamentals)
- 5 sample questions
- Test candidate with mixed performance
- Sample answers (2 correct, 2 wrong, 1 not attempted)

### 2. View the Reports
After running the test script, you'll get URLs like:
```
Assessment Report: http://localhost:8000/assessment-report/{candidate_id}/
Result Overview: http://localhost:8000/result-overview/{candidate_id}/
```

### 3. Navigate Between Pages
- From Assessment Report → Click "Result Overview" button
- From Result Overview → Click "Back to Assessment Report" button

## Sample Output

### Assessment Report
```
Assessment Report
Candidate Name: Test Candidate
Email: test@example.com
ID/PAN: TEST12345678

Assessment Overview
Total Questions: 5
Correct Answers: 2 (green)
Wrong Answers: 2 (red)
Not Attempted: 1 (yellow)
Selection Status: Not Selected (red)

Performance Breakdown: [Pie Chart]
- Green slice: 40% (2 correct)
- Red slice: 40% (2 wrong)
- Yellow slice: 20% (1 not attempted)
```

### Result Overview
```
Q1: What is the output of print(2 + 3)?
Options: A) 3, B) 5, C) 6, D) 7
Candidate Answer: B: 5
Correct Answer: B: 5
Result: Correct ✓

Q2: Which of the following is a Python data type?
Options: A) int, B) string, C) list, D) All of the above
Candidate Answer: A: int
Correct Answer: D: All of the above
Result: Wrong ✗

Q3: What is the correct way to create a function in Python?
Options: A) function myFunc():, B) def myFunc():, C) create myFunc():, D) func myFunc():
Candidate Answer: B: def myFunc():
Correct Answer: B: def myFunc():
Result: Correct ✓

Q4: How do you start a comment in Python?
Options: A) //, B) #, C) /*, D) <!--
Candidate Answer: Not Attempted: Question was not answered
Correct Answer: B: #
Result: Not Attempted ⚠

Q5: Which method is used to add an element to a list?
Options: A) add(), B) append(), C) insert(), D) push()
Candidate Answer: C: insert()
Correct Answer: B: append()
Result: Wrong ✗
```

## Technical Details

### Models Used
- `CandidateInvite`: Candidate assessment session
- `CandidateDetail`: Candidate information
- `CandidateAnswer`: Individual question answers
- `Assessment`: Assessment configuration
- `PythonQuestion` (or other question models): Question data

### Key Functions
- `get_assessment_level_safe()`: Safe level retrieval
- `safe_lower()`: Safe string conversion
- `MODEL_MAP`: Maps assessment languages to question models

### Error Handling
- Null-safe operations for missing data
- Graceful handling of invalid answer formats
- Fallback values for missing assessment levels

## Customization

### Adding New Question Types
1. Add model to `MODEL_MAP` in `views.py`
2. Ensure model has required fields (`question_text_full`, `options`, etc.)
3. Update question creation logic if needed

### Modifying Selection Criteria
Edit the `cutoff_map` in `assessment_report_view()`:
```python
cutoff_map = {
    "fresher": 50,      # Change these values
    "intermediate": 60,  # as needed
    "experience": 70,
}
```

### Styling Changes
- Modify CSS in template files
- Update color schemes for different result types
- Adjust layout and spacing as needed

## Troubleshooting

### Common Issues
1. **No questions displayed**: Check if `CandidateAnswer` records exist
2. **Wrong answer counts**: Verify `is_correct` field is properly set
3. **Missing candidate data**: Ensure `CandidateDetail` exists for the PAN number
4. **Template errors**: Check if all required context variables are passed

### Debug Steps
1. Run test script to create sample data
2. Check database for created records
3. Verify URL patterns in `urls.py`
4. Check browser console for JavaScript errors

## Future Enhancements
- Export reports to PDF
- Email results to candidates
- Detailed analytics and trends
- Question difficulty analysis
- Time-based performance metrics
