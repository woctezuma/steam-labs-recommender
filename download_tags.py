from utils import (
    download_recommender_json,
    get_recommender_url,
    get_session_id,
    get_steam_id,
)


def get_recommender_tags_url(steam_id=None):
    if steam_id is None:
        steam_id = get_steam_id()

    recommender_results_url = get_recommender_url(steam_id) + "tags"

    return recommender_results_url


def get_recommender_tags_request_params():
    params = {
        "sessionid": get_session_id(),
    }

    return params


def download_recommender_tags():
    url = get_recommender_tags_url()
    params = get_recommender_tags_request_params()

    result = download_recommender_json(url, params)

    return result


def main():
    return download_recommender_tags()


if __name__ == '__main__':
    main()
