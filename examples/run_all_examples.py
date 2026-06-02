"""
Complete Learning Journey Example
Run this to execute all examples across modules.
"""

import sys
sys.path.insert(0, '/Users/sukriti/Developer/projects/python-ds-ai-ml/src')

def run_all_examples():
    """Run all learning examples."""
    
    print("\n")
    print("=" * 80)
    print("PYTHON DATA SCIENCE & AI/ML LEARNING PROJECT")
    print("=" * 80)
    
    # Python Fundamentals
    print("\n" + "▸ " * 20)
    print("\nPART 1: PYTHON FUNDAMENTALS")
    print("▸ " * 20)
    
    try:
        from python_learning.fundamentals.variables_and_types import (
            demonstrate_variables_and_types,
            demonstrate_string_operations
        )
        demonstrate_variables_and_types()
        demonstrate_string_operations()
    except ImportError as e:
        print(f"Warning: Could not import fundamentals: {e}")
    
    try:
        from python_learning.fundamentals.control_flow import (
            demonstrate_if_else,
            demonstrate_loops,
            demonstrate_exception_handling
        )
        demonstrate_if_else()
        demonstrate_loops()
        demonstrate_exception_handling()
    except ImportError as e:
        print(f"Warning: Could not import control flow: {e}")
    
    try:
        from python_learning.fundamentals.functions import (
            demonstrate_functions,
            demonstrate_decorators
        )
        demonstrate_functions()
        demonstrate_decorators()
    except ImportError as e:
        print(f"Warning: Could not import functions: {e}")
    
    # Data Structures
    print("\n" + "▸ " * 20)
    print("\nPART 2: DATA STRUCTURES & ALGORITHMS")
    print("▸ " * 20)
    
    try:
        from python_learning.data_structures.structures import (
            demonstrate_lists_and_tuples,
            demonstrate_dictionaries,
            demonstrate_sets
        )
        demonstrate_lists_and_tuples()
        demonstrate_dictionaries()
        demonstrate_sets()
    except ImportError as e:
        print(f"Warning: Could not import data structures: {e}")
    
    # OOP
    print("\n" + "▸ " * 20)
    print("\nPART 3: OBJECT-ORIENTED PROGRAMMING")
    print("▸ " * 20)
    
    try:
        from python_learning.oop.oop_concepts import (
            demonstrate_classes,
            demonstrate_inheritance,
            demonstrate_polymorphism
        )
        demonstrate_classes()
        demonstrate_inheritance()
        demonstrate_polymorphism()
    except ImportError as e:
        print(f"Warning: Could not import OOP: {e}")
    
    # Functional Programming
    print("\n" + "▸ " * 20)
    print("\nPART 4: FUNCTIONAL PROGRAMMING")
    print("▸ " * 20)
    
    try:
        from python_learning.functional_programming.functional_concepts import (
            demonstrate_map_filter_reduce,
            demonstrate_generators
        )
        demonstrate_map_filter_reduce()
        demonstrate_generators()
    except ImportError as e:
        print(f"Warning: Could not import functional programming: {e}")
    
    # Data Science
    print("\n" + "▸ " * 20)
    print("\nPART 5: DATA SCIENCE LIBRARIES")
    print("▸ " * 20)
    
    try:
        from python_learning.data_science.pandas_tutorial import (
            demonstrate_pandas,
            demonstrate_data_cleaning
        )
        demonstrate_pandas()
        demonstrate_data_cleaning()
    except ImportError as e:
        print(f"Warning: Could not import data science: {e}")
    
    # Machine Learning
    print("\n" + "▸ " * 20)
    print("\nPART 6: MACHINE LEARNING")
    print("▸ " * 20)
    
    try:
        from python_learning.machine_learning.sklearn_tutorial import (
            demonstrate_classification,
            demonstrate_clustering,
            demonstrate_model_evaluation
        )
        demonstrate_classification()
        demonstrate_clustering()
        demonstrate_model_evaluation()
    except ImportError as e:
        print(f"Warning: Could not import machine learning: {e}")
    
    # Deep Learning
    print("\n" + "▸ " * 20)
    print("\nPART 7: DEEP LEARNING")
    print("▸ " * 20)
    
    try:
        from python_learning.deep_learning.tensorflow_tutorial import (
            demonstrate_tensorflow_basics,
            demonstrate_neural_networks
        )
        demonstrate_tensorflow_basics()
        demonstrate_neural_networks()
    except ImportError as e:
        print(f"Warning: Could not import deep learning: {e}")
    
    # NLP
    print("\n" + "▸ " * 20)
    print("\nPART 8: NATURAL LANGUAGE PROCESSING")
    print("▸ " * 20)
    
    try:
        from python_learning.nlp.nlp_tutorial import (
            demonstrate_text_preprocessing,
            demonstrate_sentiment_analysis,
            demonstrate_word_embeddings
        )
        demonstrate_text_preprocessing()
        demonstrate_sentiment_analysis()
        demonstrate_word_embeddings()
    except ImportError as e:
        print(f"Warning: Could not import NLP: {e}")
    
    print("\n" + "=" * 80)
    print("✓ COMPLETE LEARNING JOURNEY EXECUTED")
    print("=" * 80)
    print("\nNext Steps:")
    print("  1. Review concepts you want to deepen")
    print("  2. Modify examples and experiment")
    print("  3. Build your own projects")
    print("  4. Explore advanced topics")
    print("\n")


if __name__ == "__main__":
    run_all_examples()
