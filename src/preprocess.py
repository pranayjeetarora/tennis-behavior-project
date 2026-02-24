import pandas as pd


def main():
    df = pd.read_csv("data/raw_data.csv")
    df['session_date'] = pd.to_datetime(df['session_date'])
    df = df.drop_duplicates()
    # Basic cleaning
    numeric_cols = ['first_serve_percentage','unforced_errors','winners','double_faults',
                    'break_point_success_rate','body_language_score','emotional_stability_score',
                    'confidence_level','response_after_losing_streak','focus_rating','coach_performance_score']
    for c in numeric_cols:
        df[c] = pd.to_numeric(df[c], errors='coerce')
    # use ffill/bfill for pandas v3 compatibility
    df = df.ffill().bfill()
    df.to_csv('data/cleaned_data.csv', index=False)


if __name__ == '__main__':
    main()
