from data_loader import load_data
from customer_analysis import analyze_data
from prediction import predict_purchase

def main():

    df = load_data()

    analyze_data(df)

    predict_purchase(df)

if __name__ == "__main__":
    main()