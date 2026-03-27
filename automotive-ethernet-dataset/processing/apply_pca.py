import pandas as pd
from sklearn.decomposition import PCA

def apply_pca(csv_file, output_file, n_components=3):
    df = pd.read_csv(csv_file)
    features = df.drop(columns=["time", "src", "dst"])
    
    pca = PCA(n_components=n_components)
    reduced = pca.fit_transform(features.fillna(0))
    
    reduced_df = pd.DataFrame(reduced, columns=[f"PC{i+1}" for i in range(n_components)])
    reduced_df.to_csv(output_file, index=False)
    print(f"PCA applied. Saved {output_file}")

if __name__ == "__main__":
    apply_pca("capture.csv", "pca_output.csv")
