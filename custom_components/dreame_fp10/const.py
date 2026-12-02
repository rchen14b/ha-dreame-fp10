"""Constants for Dreame FP10 Air Purifier integration."""

DOMAIN = "dreame_fp10"
VERSION = "0.1.6"
SCAN_INTERVAL = 30

CONF_COUNTRY = "country"
COUNTRY_OPTIONS = ["us", "cn", "eu", "sg", "kr"]

# What "turn off" does. "sleep" keeps the fan running in Sleep mode at speed 1
# (original behaviour); "standby" sends the real power toggle, for units that
# stay cloud-connected in standby and can be woken remotely.
CONF_OFF_BEHAVIOR = "off_behavior"
OFF_SLEEP = "sleep"
OFF_STANDBY = "standby"
OFF_BEHAVIORS = [OFF_SLEEP, OFF_STANDBY]

PRESET_MODES = ["Smart", "Sleep", "Customize", "Pet"]
