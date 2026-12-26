from UM.i18n import i18nCatalog
from . import CubeProWifiSender as CubeProWifiSender

catalog = i18nCatalog("cura")


def getMetaData():
    return {}


def register(app):
    ext = CubeProWifiSender.CubeProWifiSender()
    net_plugin = CubeProWifiSender.CubeProNetworkOutputDevicePlugin(ext)
    return {
        "extension": ext,
        "output_device": net_plugin,
    }
