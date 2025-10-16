#!/usr/bin/env python
import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'prototype.settings')
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
django.setup()

from employer_app.models import Assessment

def test_assessment_language():
    print("Testing assessment language handling...")
    
    # Get all assessments
    assessments = Assessment.objects.all()
    
    for assessment in assessments:
        print(f"\nAssessment: {assessment.name}")
        print(f"Language: {assessment.language}")
        print(f"Language type: {type(assessment.language)}")
        
        # Test the exact code that might be failing
        try:
            language = assessment.language
            print(f"Language variable: {language}")
            
            # This is the line that might be causing the error
            language_lower = language.lower() if language else None
            print(f"Language lower: {language_lower}")
            
        except Exception as e:
            print(f"ERROR: {e}")
            print(f"Error type: {type(e)}")

if __name__ == "__main__":
    test_assessment_language()
