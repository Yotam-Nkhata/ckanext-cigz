import ckan.plugins as plugins
import ckan.plugins.toolkit as toolkit
from ckanext.cigz import helpers


class CigzPlugin(plugins.SingletonPlugin):
    plugins.implements(plugins.IConfigurer)
    plugins.implements(plugins.ITemplateHelpers)

    # IConfigurer
    def update_config(self, config_):
        toolkit.add_template_directory(config_, "templates")
        toolkit.add_public_directory(config_, "public")
        toolkit.add_resource("assets", "cigz_theme")

        config_.setdefault('ckan.site_title', 'CIGZambia Open Data Portal')
        config_.setdefault('ckan.site_description',
                           "Zambia's Open Data Portal - Empowering transparency through data")

    # ITemplateHelpers
    def get_helpers(self):
        return {
            'cigz_get_portal_stats': helpers.get_portal_stats,
            'cigz_get_featured_datasets': helpers.get_featured_datasets,
            'cigz_get_popular_tags': helpers.get_popular_tags,
            'cigz_get_recent_datasets': helpers.get_recent_datasets,
        }
