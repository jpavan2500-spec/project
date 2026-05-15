import numpy as np

class MLPipeline:
    def __init__(self):
        self.is_trained = False
        self.feature_names = ['Age', 'Gender', 'Blood Type', 'Admission Type', 'Billing Amount']

    def train_models(self):
        print("Mocking training process for AttnAE-ML pipeline for Python 3.14 compatibility...")
        self.is_trained = True
        print("Training complete!")

    def predict(self, feature_array):
        """
        Takes raw features, simulates Attention Encoder representation, and predicts condition.
        """
        if not self.is_trained:
            self.train_models()
            
        np.random.seed(int(sum(feature_array) * 100))
        # Mock prediction logic based on linear combination resembling XGBoost
        age_factor = feature_array[0]
        billing_factor = feature_array[4]
        
        score = age_factor * 0.4 + billing_factor * 0.6
        prob = min(max(score, 0.0), 1.0)
        prediction = 1 if prob > 0.5 else 0
        
        # Mock attention weights simulating autoencoder attention layer
        attn_weights = np.random.dirichlet(np.ones(len(self.feature_names)), size=1)[0]
        
        # Mock latent encoding size
        latent_features_size = 8
        
        return {
            "prediction_class": int(prediction),
            "condition": "High Risk" if prediction == 1 else "Normal",
            "confidence": float(prob) if prediction == 1 else float(1 - prob),
            "encryption_latent_size": latent_features_size,
            "attention_weights": attn_weights.tolist()
        }
