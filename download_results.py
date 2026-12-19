from utils import (
    download_recommender_json,
    get_recommender_url,
    get_session_id,
    get_steam_id,
)


def get_recommender_results_url(steam_id=None):
    if steam_id is None:
        steam_id = get_steam_id()

    recommender_results_url = get_recommender_url(steam_id) + "results"

    return recommender_results_url


def get_recommender_results_request_params(ignored_app_ids=None):
    if ignored_app_ids is None:
        ignored_app_ids = []

    params = {
        "sessionid": get_session_id(),
        "steamid": get_steam_id(),
        "include_played": 0,
        "algorithm": 0,
        "reinference": 0,
        "model_version": 0,
    }

    if len(ignored_app_ids) > 0:
        params["ignored"] = ",".join(str(app_id) for app_id in sorted(ignored_app_ids))

    return params


def download_recommender_results(ignored_app_ids=None):
    if ignored_app_ids is None:
        ignored_app_ids = []

    url = get_recommender_results_url()
    params = get_recommender_results_request_params(ignored_app_ids=ignored_app_ids)

    result = download_recommender_json(url, params)

    return result


def main():
    return download_recommender_results()


if __name__ == '__main__':
    main()
