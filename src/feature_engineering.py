import pandas as pd


def main():
    df = pd.read_csv('data/cleaned_data.csv')
    # Behavioral composite: weighted sum (emotional stability, focus, body language)
    df['behavioral_composite'] = (
        0.5 * df['emotional_stability_score'] +
        0.3 * df['focus_rating'] +
        0.2 * df['body_language_score']
    )
    df.to_csv('data/with_features.csv', index=False)


if __name__ == '__main__':
    main()
