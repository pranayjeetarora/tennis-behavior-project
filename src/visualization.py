import os
import pandas as pd
import matplotlib.pyplot as plt


def main():
    df = pd.read_csv('data/with_features.csv')
    tour = df[df['tournament_player'] == 1]
    non = df[df['tournament_player'] == 0]

    os.makedirs('outputs/charts', exist_ok=True)

    # Emotional stability
    plt.figure(figsize=(6, 4))
    plt.boxplot([tour['emotional_stability_score'], non['emotional_stability_score']], labels=['Tournament', 'Non-Tournament'])
    plt.title('Emotional stability by group')
    plt.savefig('outputs/charts/emotional_stability_boxplot.png', bbox_inches='tight')
    plt.close()

    # Confidence
    plt.figure(figsize=(6, 4))
    plt.boxplot([tour['confidence_level'], non['confidence_level']], labels=['Tournament', 'Non-Tournament'])
    plt.title('Confidence level by group')
    plt.savefig('outputs/charts/confidence_boxplot.png', bbox_inches='tight')
    plt.close()

    # H2: Response after losing streak
    if 'response_after_losing_streak' in df.columns:
        plt.figure(figsize=(6, 4))
        plt.boxplot([tour['response_after_losing_streak'], non['response_after_losing_streak']], labels=['Tournament', 'Non-Tournament'])
        plt.title('Response after losing streak by group')
        plt.ylabel('Response after losing streak')
        plt.savefig('outputs/charts/response_after_losing_streak_boxplot.png', bbox_inches='tight')
        plt.close()

    # H3: Per-athlete performance variance (std of behavioral composite)
    if 'behavioral_composite' in df.columns and 'athlete_id' in df.columns:
        per_athlete = (
            df.groupby('athlete_id')
            .agg({'behavioral_composite': 'std', 'tournament_player': 'max'})
            .reset_index()
        )
        per_athlete = per_athlete.rename(columns={'behavioral_composite': 'bc_std'})
        per_athlete = per_athlete.dropna(subset=['bc_std'])

        tour_std = per_athlete[per_athlete['tournament_player'] == 1]['bc_std']
        non_std = per_athlete[per_athlete['tournament_player'] == 0]['bc_std']

        plt.figure(figsize=(6, 4))
        plt.boxplot([tour_std, non_std], labels=['Tournament', 'Non-Tournament'])
        plt.title('Per-athlete performance std (behavioral composite)')
        plt.ylabel('Std of behavioral composite')
        plt.savefig('outputs/charts/performance_variance_boxplot.png', bbox_inches='tight')
        plt.close()

    print('Charts saved to outputs/charts/')


if __name__ == '__main__':
    main()
