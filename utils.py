import os

import requests

from personal_info import (
    get_cookie_dict,
    update_and_save_cookie_to_disk_if_values_changed,
)


def get_data_path():
    data_path = os.environ.get('STEAM_LABS_DATA_PATH', 'data_v3/')

    return data_path


def get_tag_file_name():
    tag_file_name = get_data_path() + "tags.json"

    return tag_file_name


def get_input_file_name():
    input_file_name = get_data_path() + "inputs.json"

    return input_file_name


def get_result_file_name():
    result_file_name = get_data_path() + "results.json"

    return result_file_name


def get_steam_id():
    steam_id = os.environ.get('STEAM_ID')

    if steam_id is None:
        raise EnvironmentError(
            'Please set the STEAM_ID environment variable to your SteamID.',
        )

    return steam_id


def get_session_id():
    cookies = get_cookie_dict()

    session_id = cookies['sessionid']

    return session_id


def get_recommender_url(steam_id=None):
    if steam_id is None:
        steam_id = get_steam_id()

    recommender_url = "https://store.steampowered.com/recommender/" + steam_id + "/"

    return recommender_url


def download_recommender_json(url, params, timeout=30):
    cookies = get_cookie_dict()

    response = requests.get(
        url,
        params=params,
        cookies=cookies,
        timeout=timeout,
    )
    response.raise_for_status()

    jar = dict(response.cookies)
    update_and_save_cookie_to_disk_if_values_changed(cookies, jar)

    result = response.json()

    return result


def main():
    return get_recommender_url()


if __name__ == '__main__':
    main()
