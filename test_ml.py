# TODO: add necessary import
from ml.data import apply_label
from sklearn.ensemble import RandomForestClassifier
from ml.model import train_model
from ml.model import compute_model_metrics


# TODO: implement the first test. Change the function name and input as needed
def test_apply_labels():
    """
    The purpose of this test is to assess whether the apply_label function assigns labels correctly
    """
    assert apply_label([1]) == ">50K"
    assert apply_label([0]) == "<=50K"


# TODO: implement the second test. Change the function name and input as needed
def test_train_model():
    """
    The purpose of this test is to assess whether the model uses the correct classification algorithm
    """
    X_train = [[1, 2], [3, 4]]
    y_train = [0, 1]

    model = train_model(X_train, y_train)

    assert isinstance(model, RandomForestClassifier)


# TODO: implement the third test. Change the function name and input as needed
def test_compute_model_metrics():
    """
    The purpose of this test is to assess whether the compute_model_metrics function returns the expected performance metrics.
    """
    y = [0, 0, 1, 1]
    preds = [0, 0, 1, 1]

    precision, recall, fbeta = compute_model_metrics(y, preds)

    assert precision == 1.0
    assert recall == 1.0
    assert fbeta == 1.0
    