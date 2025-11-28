#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# PYTHON_ARGCOMPLETE_OK
from django.urls import path
from .views import time_view

urlpatterns = [
    path("", time_view),
]
