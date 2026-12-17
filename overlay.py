
from jnius import autoclass
from android.permissions import request_permissions, Permission

PythonActivity = autoclass(
    'org.kivy.android.PythonActivity'
)

Context = autoclass('android.content.Context')
Settings = autoclass('android.provider.Settings')

def check_overlay_permission():
    activity = PythonActivity.mActivity

    return Settings.canDrawOverlays(activity)

def request_overlay_permission():
    activity = PythonActivity.mActivity

    intent = autoclass(
        'android.content.Intent'
    )(
        Settings.ACTION_MANAGE_OVERLAY_PERMISSION
    )

    activity.startActivity(intent)
