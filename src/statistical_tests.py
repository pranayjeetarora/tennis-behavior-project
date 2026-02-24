import pandas as pd
from scipy import stats


def main():
    df = pd.read_csv('data/with_features.csv')
    tour = df[df['tournament_player'] == 1]
    non = df[df['tournament_player'] == 0]

    # Emotional stability comparison
    t_es, p_es = stats.ttest_ind(tour['emotional_stability_score'], non['emotional_stability_score'], equal_var=False)
    # Confidence comparison
    t_conf, p_conf = stats.ttest_ind(tour['confidence_level'], non['confidence_level'], equal_var=False)

    with open('outputs/statistical_results/results.txt', 'w') as f:
        f.write('Emotional stability: t={:.3f}, p={:.3f}\n'.format(t_es, p_es))
        f.write('Confidence level: t={:.3f}, p={:.3f}\n'.format(t_conf, p_conf))

    print('Results written to outputs/statistical_results/results.txt')


if __name__ == '__main__':
    main()
