def installs_nps(nps_scores):
    index_for_nps_scores = []

    for i, usage in enumerate(nps_scores):
        if usage > 95:
            index_for_nps_scores.append(i)

    return index_for_nps_scores

nps_scores = [50.0, 95.1, 65.5, 80, 95, 95.2, 95.5]
print(installs_nps(nps_scores))