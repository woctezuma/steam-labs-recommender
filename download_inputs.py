from utils import (
    download_recommender_json,
    get_recommender_url,
    get_session_id,
    get_steam_id,
)


def get_recommender_inputs_url(steam_id=None):
    if steam_id is None:
        steam_id = get_steam_id()

    recommender_results_url = get_recommender_url(steam_id) + "inputs"

    return recommender_results_url


def get_recommender_inputs_request_params():
    params = {
        "sessionid": get_session_id(),
        "steamid": get_steam_id(),
    }

    return params


def download_recommender_inputs():
    url = get_recommender_inputs_url()
    params = get_recommender_inputs_request_params()

    result = download_recommender_json(url, params)

    return result


def main():
    return download_recommender_inputs()


if __name__ == '__main__':
    main()
