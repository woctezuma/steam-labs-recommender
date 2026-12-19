import json

from download_inputs import download_recommender_inputs
from download_results import download_recommender_results
from download_tags import download_recommender_tags
from utils import get_input_file_name, get_result_file_name, get_tag_file_name


def load_json_from_disk(file_name):
    with open(file_name) as f:
        data = json.load(f)

    return data


def load_inputs():
    data = load_json_from_disk(get_input_file_name())

    return data


def load_results():
    data = load_json_from_disk(get_result_file_name())

    return data


def load_tags():
    data = load_json_from_disk(get_tag_file_name())

    return data


def update_inputs():
    data = download_recommender_inputs()

    print('Saving inputs to disk.')
    with open(get_input_file_name(), 'w') as f:
        json.dump(data, f)

    return data


def update_results(ignored_app_ids=None):
    data = download_recommender_results(ignored_app_ids=ignored_app_ids)

    print('Saving results to disk.')
    with open(get_result_file_name(), 'w') as f:
        json.dump(data, f)

    return data


def update_tags():
    data = download_recommender_tags()

    print('Saving tags to disk.')
    with open(get_tag_file_name(), 'w') as f:
        json.dump(data, f)

    return data


def load_input_app_ids():
    data = load_inputs()

    input_app_ids = [d["a"] for d in data]

    return input_app_ids


def load_app_info():
    data = load_results()

    app_info = data['app_info']

    return app_info


def load_recommendations():
    data = load_results()

    recommendations = data['recommendations']

    return recommendations


def main(update_json_data=True):
    if update_json_data:
        update_tags()
        update_inputs()
        update_results()

    tags = load_tags()

    print(f'#tags = {len(tags)}')

    return tags


if __name__ == '__main__':
    main()
