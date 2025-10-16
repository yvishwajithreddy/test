#!/usr/bin/env python
import os
import sys
import django

# Setup Django - fix the settings path
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'prototype.settings')
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
django.setup()

from employer_app.models import Assessment, CandidateInvite, Question, Option, CybersecurityQuestion

def debug_assessments():
    print("=== DEBUGGING ASSESSMENT DATA ===")
    
    # Check all assessments
    assessments = Assessment.objects.all()
    print(f"\nTotal assessments: {assessments.count()}")
    
    for assessment in assessments:
        print(f"\nAssessment ID: {assessment.id}")
        print(f"Name: {assessment.name}")
        print(f"Language: {assessment.language} (type: {type(assessment.language)})")
        print(f"Level: {assessment.level}")
        print(f"Questions count: {assessment.questions.count()}")
        
        # Check if language is None
        if assessment.language is None:
            print("⚠️  WARNING: Language is None!")
        
        # Check related questions
        questions = assessment.questions.all()
        print(f"Manual questions: {questions.count()}")
        
        # Check candidate invites
        invites = CandidateInvite.objects.filter(assessment=assessment)
        print(f"Candidate invites: {invites.count()}")
        
        for invite in invites:
            print(f"  - Invite {invite.id}: {invite.name} ({invite.email})")
            print(f"    Token: {invite.token}")
            print(f"    Submitted: {invite.submitted}")
            print(f"    Question order: {invite.question_order}")

def debug_model_mappings():
    print("\n=== DEBUGGING MODEL MAPPINGS ===")
    
    # Check what models are available
    from employer_app.views import MODEL_MAP, LEVEL_MAP
    
    print("MODEL_MAP:")
    for key, value in MODEL_MAP.items():
        print(f"  '{key}': {value}")
    
    print("\nLEVEL_MAP:")
    for key, value in LEVEL_MAP.items():
        print(f"  '{key}': {value}")

def test_language_handling():
    print("\n=== TESTING LANGUAGE HANDLING ===")
    
    # Test with None language
    language = None
    print(f"Original language: {language}")
    
    try:
        language_lower = language.lower() if language else None
        print(f"After null check: {language_lower}")
    except Exception as e:
        print(f"Error: {e}")
    
    # Test with string language
    language = "Python"
    print(f"Original language: {language}")
    
    try:
        language_lower = language.lower() if language else None
        print(f"After null check: {language_lower}")
    except Exception as e:
        print(f"Error: {e}")

def check_specific_assessment(assessment_id):
    print(f"\n=== CHECKING ASSESSMENT {assessment_id} ===")
    
    try:
        assessment = Assessment.objects.get(id=assessment_id)
        print(f"Assessment found: {assessment.name}")
        print(f"Language: {assessment.language}")
        print(f"Level: {assessment.level}")
        
        # Test the exact code that might be failing
        language = assessment.language
        print(f"Language variable: {language}")
        
        if language is None:
            print("Language is None - this would cause the error!")
            language_lower = None
        else:
            language_lower = language.lower()
        
        print(f"Language lower: {language_lower}")
        
        from employer_app.views import MODEL_MAP
        model = MODEL_MAP.get(language_lower)
        print(f"Model: {model}")
        
    except Assessment.DoesNotExist:
        print(f"Assessment {assessment_id} not found")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    debug_assessments()
    debug_model_mappings()
    test_language_handling()
    check_specific_assessment(2)  # Check assessment ID 2 specifically
