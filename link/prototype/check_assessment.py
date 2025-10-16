#!/usr/bin/env python
import os
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'employer_project.settings')
django.setup()

from employer_app.models import Assessment, Question, Option

# Check assessment ID 2
assessment = Assessment.objects.get(pk=2)
print(f"Assessment ID: {assessment.id}")
print(f"Assessment name: {assessment.name}")
print(f"Assessment language: {assessment.language}")
print(f"Assessment level: {assessment.level}")

# Check questions
questions = assessment.questions.all()
print(f"Number of questions: {questions.count()}")

if questions.exists():
    print("This is a MANUAL assessment")
    for i, q in enumerate(questions):
        print(f"\nQuestion {i+1}:")
        print(f"  ID: {q.id}")
        print(f"  Text: {q.question_text[:50]}...")
        print(f"  Type: {q.question_type}")
        
        # Check options
        options = q.options.all()
        print(f"  Number of options: {options.count()}")
        for j, opt in enumerate(options):
            print(f"    Option {j+1}: {opt.text} (correct: {opt.is_correct})")
        
        # Check if q.options is a RelatedManager
        print(f"  q.options type: {type(q.options)}")
        print(f"  q.options.all() type: {type(q.options.all())}")
else:
    print("This is an AUTOMATIC assessment")
    print(f"Language: {assessment.language}")
    print(f"Level: {assessment.level}")
