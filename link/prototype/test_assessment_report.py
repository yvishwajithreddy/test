#!/usr/bin/env python3
"""
Test script for Assessment Report System
This script creates sample data to test the assessment report functionality.
"""

import os
import sys
import django

# Add the project directory to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'employer_project.settings')
django.setup()

from employer_app.models import (
    Assessment, 
    CandidateInvite, 
    CandidateDetail, 
    CandidateAnswer,
    PythonQuestion
)
from django.utils import timezone
import uuid

def create_sample_assessment():
    """Create a sample assessment for testing"""
    assessment, created = Assessment.objects.get_or_create(
        name="Python Fundamentals Test",
        defaults={
            'language': 'python',
            'level': 'intermediate',
            'description': 'Test assessment for Python fundamentals',
            'time_limit': 30,  # minutes
            'total_time': timezone.timedelta(minutes=30),
            'total_points': 5
        }
    )
    return assessment

def create_sample_questions(assessment):
    """Create sample questions for the assessment"""
    questions = [
        {
            'question_id': 'PY001',
            'question_text_full': 'What is the output of print(2 + 3)?',
            'question_type': 'multiple_choice',
            'difficulty': 'Beginner',
            'depth_of_knowledge': 'Recall',
            'domain': 'Basic Operations',
            'points': '1',
            'time': '60',
            'topic': 'Arithmetic',
            'options': ['3', '5', '6', '7'],
            'correct_answers': [1]  # Index 1 = '5'
        },
        {
            'question_id': 'PY002',
            'question_text_full': 'Which of the following is a Python data type?',
            'question_type': 'multiple_choice',
            'difficulty': 'Beginner',
            'depth_of_knowledge': 'Recall',
            'domain': 'Data Types',
            'points': '1',
            'time': '60',
            'topic': 'Data Types',
            'options': ['int', 'string', 'list', 'All of the above'],
            'correct_answers': [3]  # Index 3 = 'All of the above'
        },
        {
            'question_id': 'PY003',
            'question_text_full': 'What is the correct way to create a function in Python?',
            'question_type': 'multiple_choice',
            'difficulty': 'Intermediate',
            'depth_of_knowledge': 'Application',
            'domain': 'Functions',
            'points': '2',
            'time': '90',
            'topic': 'Functions',
            'options': ['function myFunc():', 'def myFunc():', 'create myFunc():', 'func myFunc():'],
            'correct_answers': [1]  # Index 1 = 'def myFunc():'
        },
        {
            'question_id': 'PY004',
            'question_text_full': 'How do you start a comment in Python?',
            'question_type': 'multiple_choice',
            'difficulty': 'Beginner',
            'depth_of_knowledge': 'Recall',
            'domain': 'Syntax',
            'points': '1',
            'time': '60',
            'topic': 'Comments',
            'options': ['//', '#', '/*', '<!--'],
            'correct_answers': [1]  # Index 1 = '#'
        },
        {
            'question_id': 'PY005',
            'question_text_full': 'Which method is used to add an element to a list?',
            'question_type': 'multiple_choice',
            'difficulty': 'Intermediate',
            'depth_of_knowledge': 'Application',
            'domain': 'Data Structures',
            'points': '2',
            'time': '90',
            'topic': 'Lists',
            'options': ['add()', 'append()', 'insert()', 'push()'],
            'correct_answers': [1]  # Index 1 = 'append()'
        }
    ]
    
    created_questions = []
    for q_data in questions:
        question, created = PythonQuestion.objects.get_or_create(
            question_id=q_data['question_id'],
            defaults=q_data
        )
        created_questions.append(question)
    
    return created_questions

def create_sample_candidate():
    """Create a sample candidate"""
    pan_number = f"TEST{str(uuid.uuid4())[:8].upper()}"
    
    candidate_detail, created = CandidateDetail.objects.get_or_create(
        pan_number=pan_number,
        defaults={
            'name': 'Test Candidate',
            'email': 'test@example.com',
            'phone': '1234567890',
            'result': 'Pending',
            'interview_status': 'Not Selected'
        }
    )
    
    return candidate_detail

def create_sample_answers(candidate_invite, questions):
    """Create sample answers for the candidate"""
    # Simulate different answer scenarios
    answer_scenarios = [
        {'candidate_option': '1', 'is_correct': True},   # Correct answer (index 1 = '5')
        {'candidate_option': '0', 'is_correct': False},  # Wrong answer (index 0 = '3')
        {'candidate_option': '1', 'is_correct': True},   # Correct answer (index 1 = 'def myFunc():')
        {'candidate_option': '', 'is_correct': False},   # Not attempted
        {'candidate_option': '2', 'is_correct': False},  # Wrong answer (index 2 = 'insert()')
    ]
    
    # Correct answer indices for each question
    correct_answer_indices = [1, 3, 1, 1, 1]  # B, D, B, B, B
    
    answers = []
    for i, (question, scenario) in enumerate(zip(questions, answer_scenarios)):
        answer = CandidateAnswer.objects.create(
            candidate_invite=candidate_invite,
            question_id=question.question_id,
            question_order=i + 1,
            candidate_option=scenario['candidate_option'],
            correct_options=[correct_answer_indices[i]],  # Use the correct index for each question
            is_correct=scenario['is_correct']
        )
        answers.append(answer)
    
    return answers

def main():
    """Main function to set up test data"""
    print("Creating sample assessment data...")
    
    # Create assessment
    assessment = create_sample_assessment()
    print(f"✓ Created assessment: {assessment.name}")
    
    # Create questions
    questions = create_sample_questions(assessment)
    print(f"✓ Created {len(questions)} questions")
    
    # Create candidate detail first
    candidate_detail = create_sample_candidate()
    print(f"✓ Created candidate: {candidate_detail.name}")
    
    # Create candidate invite with the same PAN number
    candidate_invite = CandidateInvite.objects.create(
        pan_number=candidate_detail.pan_number,  # Use the same PAN number
        name=candidate_detail.name,
        email=candidate_detail.email,
        assessment=assessment,
        question_order=[q.question_id for q in questions],
        submitted=True
    )
    print(f"✓ Created candidate invite for: {candidate_invite.name}")
    
    # Create answers
    answers = create_sample_answers(candidate_invite, questions)
    print(f"✓ Created {len(answers)} answers")
    
    # Calculate and display results
    total_questions = len(answers)
    correct_answers = sum(1 for a in answers if a.is_correct)
    wrong_answers = sum(1 for a in answers if not a.is_correct and a.candidate_option.strip())
    not_attempted = sum(1 for a in answers if not a.candidate_option.strip())
    
    print("\n" + "="*50)
    print("SAMPLE ASSESSMENT RESULTS")
    print("="*50)
    print(f"Candidate: {candidate_detail.name}")
    print(f"Assessment: {assessment.name}")
    print(f"Total Questions: {total_questions}")
    print(f"Correct Answers: {correct_answers}")
    print(f"Wrong Answers: {wrong_answers}")
    print(f"Not Attempted: {not_attempted}")
    print(f"Percentage: {(correct_answers/total_questions)*100:.1f}%")
    print(f"Candidate ID: {candidate_invite.id}")
    print(f"PAN Number: {candidate_detail.pan_number}")
    print("="*50)
    
    print(f"\nTo view the assessment report, visit:")
    print(f"http://localhost:8000/assessment-report/{candidate_invite.id}/")
    print(f"\nTo view the result overview, visit:")
    print(f"http://localhost:8000/result-overview/{candidate_invite.id}/")
    
    return candidate_invite.id

if __name__ == "__main__":
    try:
        candidate_id = main()
        print(f"\n✓ Test data created successfully!")
        print(f"Use candidate ID: {candidate_id}")
    except Exception as e:
        print(f"Error creating test data: {e}")
        import traceback
        traceback.print_exc()
