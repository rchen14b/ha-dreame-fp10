"""Config flow for Dreame FP10 Air Purifier."""
import logging
import voluptuous as vol
from homeassistant import config_entries
from homeassistant.const import CONF_USERNAME, CONF_PASSWORD
from homeassistant.core import callback
from .api import DreameCloudAPI
from .const import DOMAIN, CONF_COUNTRY, COUNTRY_OPTIONS, CONF_OFF_BEHAVIOR, OFF_STANDBY, OFF_BEHAVIORS

_LOGGER = logging.getLogger(__name__)

class DreameFP10ConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    VERSION = 1

    @staticmethod
    @callback
    def async_get_options_flow(config_entry):
        return DreameFP10OptionsFlow()

    async def async_step_user(self, user_input=None):
        errors = {}
        if user_input is not None:
            api = DreameCloudAPI(user_input[CONF_USERNAME], user_input[CONF_PASSWORD], user_input[CONF_COUNTRY])
            success = await self.hass.async_add_executor_job(api.login)
            if success:
                purifiers = await self.hass.async_add_executor_job(api.get_purifiers)
                if purifiers:
                    return self.async_create_entry(title=f"Dreame FP10 ({user_input[CONF_USERNAME]})", data=user_input)
                errors["base"] = "no_devices"
            else:
                errors["base"] = "invalid_auth"

        return self.async_show_form(
            step_id="user",
            data_schema=vol.Schema({
                vol.Required(CONF_USERNAME): str,
                vol.Required(CONF_PASSWORD): str,
                vol.Required(CONF_COUNTRY, default="us"): vol.In(COUNTRY_OPTIONS),
            }),
            errors=errors,
        )


class DreameFP10OptionsFlow(config_entries.OptionsFlow):
    async def async_step_init(self, user_input=None):
        if user_input is not None:
            return self.async_create_entry(title="", data=user_input)
        current = self.config_entry.options.get(CONF_OFF_BEHAVIOR, OFF_STANDBY)
        return self.async_show_form(
            step_id="init",
            data_schema=vol.Schema({
                vol.Required(CONF_OFF_BEHAVIOR, default=current): vol.In(OFF_BEHAVIORS),
            }),
        )
