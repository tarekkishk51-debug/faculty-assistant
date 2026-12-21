from fastapi import Request


def get_settings(r: Request):
    return r.app.state.settings


def get_assistant(r: Request):
    return r.app.state.assistant


def get_requests(r: Request):
    return r.app.state.requests
