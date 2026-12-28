from train import train_model  
def test_train_model():
    accuracy = train_model()
    assert accuracy > 1.01, f"model Accuracy is too low: {accuracy:.2f}"