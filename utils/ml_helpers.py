import pickle

def load_pkl_model(filepath: str):
    with open(filepath, 'rb') as f:
        return pickle.load(f)

def load_h5_model(filepath: str):
    # Requires tensorflow
    pass
