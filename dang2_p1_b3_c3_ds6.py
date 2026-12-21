# -*- coding: utf-8 -*-
"""
Created on Thu Dec 26 11:02:13 2024

@author: Pham Ngoc Chien
"""

import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac, Fraction
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from collections import Counter
from random import sample

def fmt_p(n):
    if n < 0:
        return "(%s)" % n
    return str(n)

def unique_wrongs(correct, candidates):
    seen = {correct}
    res = []
    for c in candidates:
        if c not in seen:
            seen.add(c)
            res.append(c)
        if len(res) == 3:
            break
    offset = 1
    while len(res) < 3:
        cand = correct + offset
        if cand not in seen:
            seen.add(cand)
            res.append(cand)
        offset = -offset if offset > 0 else (-offset + 1)
    return res

def bt_dang2_p1_b3_c3_ds6(self):
    sets = [
        ("a", "b", "c", "d"),
        ("m", "n", "p", "q"),
        ("x", "y", "z", "t"),
    ]
    v1, v2, v3, v4 = random.choice(sets)
    case = random.choice([1, 2])
    if case == 1:
        expr = "%s - (%s - %s + %s)" % (v1, v2, v3, v4)
        da = "$%s - %s + %s - %s$" % (v1, v2, v3, v4)
        wrongs = [
            "$%s - %s - %s + %s$" % (v1, v2, v3, v4),
            "$%s - %s + %s + %s$" % (v1, v2, v3, v4),
            "$%s + %s - %s + %s$" % (v1, v2, v3, v4)
        ]
        loigiai = "Khi bỏ dấu ngoặc có dấu $-$ đằng trước, ta phải đổi dấu tất cả các số hạng trong ngoặc:\\\\$%s = %s - %s + %s - %s$." % (expr, v1, v2, v3, v4)
    else:
        expr = "%s - (-%s + %s - %s)" % (v1, v2, v3, v4)
        da = "$%s + %s - %s + %s$" % (v1, v2, v3, v4)
        wrongs = [
            "$%s - %s + %s - %s$" % (v1, v2, v3, v4),
            "$%s + %s + %s - %s$" % (v1, v2, v3, v4),
            "$%s - %s - %s + %s$" % (v1, v2, v3, v4)
        ]
        loigiai = "Khi bỏ dấu ngoặc có dấu $-$ đằng trước, ta phải đổi dấu tất cả các số hạng trong ngoặc:\\\\$%s = %s + %s - %s + %s$." % (expr, v1, v2, v3, v4)

    noidungcauhoi = "Khi bỏ dấu ngoặc trong biểu thức $%s$, ta thu được biểu thức nào sau đây?" % expr

    list_1 = wrongs + ["\\True " + da]
    random.shuffle(list_1)
    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\choice \n'
        '{' + str(list_1[0]) + '}\n'
        '{' + str(list_1[1]) + '}\n'
        '{' + str(list_1[2]) + '}\n'
        '{' + str(list_1[3]) + '}\n'
        '\\loigiai{' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
