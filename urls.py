#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# PYTHON_ARGCOMPLETE_OK
from django.urls import path, include

urlpatterns = [
    path("", include("timestamp.urls")),
]
