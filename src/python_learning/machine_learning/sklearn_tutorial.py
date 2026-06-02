"""
Scikit-Learn: Machine Learning Algorithms
Classification, Regression, Clustering, and Model Evaluation.

Key Concepts:
- Training and testing data splits
- Classification algorithms (Logistic Regression, SVM, Random Forest)
- Regression algorithms
- Clustering (K-Means)
- Model evaluation metrics
"""

from sklearn.datasets import load_iris, make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.cluster import KMeans
import numpy as np


def demonstrate_classification():
    """
    Demonstrates classification with Scikit-Learn.
    
    Use Case: Iris flower classification - predicting flower species
    """
    print("=" * 70)
    print("MACHINE LEARNING: Classification with Scikit-Learn")
    print("=" * 70)
    
    # Load data
    print("\n1. LOADING DATA")
    iris = load_iris()
    X = iris.data
    y = iris.target
    print(f"   Iris dataset loaded")
    print(f"   Features shape: {X.shape}")
    print(f"   Classes: {iris.target_names}")
    
    # Train-test split
    print("\n2. TRAIN-TEST SPLIT")
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    print(f"   Training set: {X_train.shape}")
    print(f"   Testing set: {X_test.shape}")
    
    # Feature scaling
    print("\n3. FEATURE SCALING")
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    print(f"   Features scaled to zero mean and unit variance")
    
    # Logistic Regression
    print("\n4. LOGISTIC REGRESSION")
    lr = LogisticRegression(random_state=42)
    lr.fit(X_train_scaled, y_train)
    y_pred_lr = lr.predict(X_test_scaled)
    acc_lr = accuracy_score(y_test, y_pred_lr)
    print(f"   Model trained on training data")
    print(f"   Accuracy: {acc_lr:.4f}")
    
    # Random Forest
    print("\n5. RANDOM FOREST")
    rf = RandomForestClassifier(n_estimators=100, random_state=42)
    rf.fit(X_train, y_train)
    y_pred_rf = rf.predict(X_test)
    acc_rf = accuracy_score(y_test, y_pred_rf)
    print(f"   Random Forest with 100 trees")
    print(f"   Accuracy: {acc_rf:.4f}")
    
    # Confusion Matrix
    print("\n6. CONFUSION MATRIX AND CLASSIFICATION REPORT")
    print(f"   Confusion Matrix:")
    cm = confusion_matrix(y_test, y_pred_rf)
    print(f"{cm}\n")
    print(f"   Classification Report:")
    print(classification_report(y_test, y_pred_rf, target_names=iris.target_names))
    
    print("=" * 70)


def demonstrate_clustering():
    """
    Demonstrates unsupervised clustering.
    
    Use Case: Customer segmentation - grouping customers into clusters
    """
    print("\n" + "=" * 70)
    print("MACHINE LEARNING: Clustering with K-Means")
    print("=" * 70)
    
    # Generate sample data
    print("\n1. GENERATING DATA")
    np.random.seed(42)
    X = np.random.randn(300, 2) * 2
    X[:100] += [2, 2]
    X[100:200] += [-2, -2]
    print(f"   Generated 300 samples with 2 features")
    
    # K-Means clustering
    print("\n2. K-MEANS CLUSTERING")
    kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
    clusters = kmeans.fit_predict(X)
    print(f"   Number of clusters: 3")
    print(f"   Cluster centers:\n{kmeans.cluster_centers_}")
    print(f"   Inertia (within-cluster sum of squares): {kmeans.inertia_:.2f}")
    
    # Cluster assignment
    print("\n3. CLUSTER ASSIGNMENT")
    print(f"   Sample cluster assignments: {clusters[:10]}")
    print(f"   Unique clusters: {np.unique(clusters)}")
    
    print("\n" + "=" * 70)


def demonstrate_model_evaluation():
    """
    Demonstrates model evaluation techniques.
    """
    print("\n" + "=" * 70)
    print("MODEL EVALUATION TECHNIQUES")
    print("=" * 70)
    
    # Generate sample data
    X, y = make_classification(n_samples=200, n_features=10, n_classes=2, random_state=42)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # Train model
    model = LogisticRegression()
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    
    print("\n1. ACCURACY SCORE")
    from sklearn.metrics import precision_score, recall_score, f1_score
    acc = accuracy_score(y_test, y_pred)
    print(f"   Accuracy: {acc:.4f}")
    
    print("\n2. PRECISION, RECALL, F1-SCORE")
    precision = precision_score(y_test, y_pred)
    recall = recall_score(y_test, y_pred)
    f1 = f1_score(y_test, y_pred)
    print(f"   Precision: {precision:.4f}")
    print(f"   Recall: {recall:.4f}")
    print(f"   F1-Score: {f1:.4f}")
    
    print("\n" + "=" * 70)


if __name__ == "__main__":
    demonstrate_classification()
    demonstrate_clustering()
    demonstrate_model_evaluation()
