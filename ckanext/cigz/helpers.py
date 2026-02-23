import logging
import ckan.plugins.toolkit as toolkit

log = logging.getLogger(__name__)


def get_portal_stats():
    """Return portal statistics for the homepage."""
    try:
        result = toolkit.get_action('package_search')(
            {}, {'rows': 0, 'include_private': False}
        )
        dataset_count = result.get('count', 0)

        orgs = toolkit.get_action('organization_list')({}, {})
        org_count = len(orgs)

        groups = toolkit.get_action('group_list')({}, {})
        group_count = len(groups)

        return {
            'dataset_count': dataset_count,
            'organization_count': org_count,
            'group_count': group_count,
        }
    except Exception as e:
        log.error(f'Error getting portal stats: {e}')
        return {
            'dataset_count': 0,
            'organization_count': 0,
            'group_count': 0,
        }


def get_featured_datasets(limit=3):
    """Return featured/recent datasets for the homepage."""
    try:
        result = toolkit.get_action('package_search')(
            {}, {
                'rows': limit,
                'sort': 'metadata_modified desc',
                'include_private': False,
            }
        )
        return result.get('results', [])
    except Exception as e:
        log.error(f'Error getting featured datasets: {e}')
        return []


def get_popular_tags(limit=10):
    """Return the most popular tags."""
    try:
        tags = toolkit.get_action('tag_list')(
            {}, {'all_fields': True}
        )
        sorted_tags = sorted(tags, key=lambda x: x.get('count', 0), reverse=True)
        return sorted_tags[:limit]
    except Exception as e:
        log.error(f'Error getting popular tags: {e}')
        return []


def get_recent_datasets(limit=5):
    """Return the most recently updated datasets."""
    try:
        result = toolkit.get_action('package_search')(
            {}, {
                'rows': limit,
                'sort': 'metadata_modified desc',
            }
        )
        return result.get('results', [])
    except Exception as e:
        log.error(f'Error getting recent datasets: {e}')
        return []
