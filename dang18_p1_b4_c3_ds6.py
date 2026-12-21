# -*- coding: utf-8 -*-
"""
Created on Thu Dec 26 12:15:00 2024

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

def bt_dang18_p1_b4_c3_ds6(self):
    a = random.randint(2, 5)
    b = random.randint(3, 6)
    c = random.randint(4, 7)
    case = random.choice([3, 4])
    if case == 3:
        p = a * (-b) * c
        expr = "%s \\cdot (-%s) \\cdot %s" % (a, b, c)
        ans = -p
        loigiai = "Tích ban đầu là $P = %s = %s$. Khi đổi dấu cả $3$ thừa số, tích mới là $(-%s) \\cdot %s \\cdot (-%s) = %s$ (bằng số đối của $P$)." % (expr, p, a, b, c, ans)
    else:
        d = random.randint(2, 4)
        p = a * (-b) * c * (-d)
        expr = "%s \\cdot (-%s) \\cdot %s \\cdot (-%s)" % (a, b, c, d)
        ans = p
        loigiai = "Tích ban đầu là $P = %s = %s$. Khi đổi dấu cả $4$ thừa số (số chẵn thừa số), dấu của tích không đổi nên kết quả mới vẫn là $%s$." % (expr, p, ans)

    wr_vals = unique_wrongs(ans, [-ans, ans + 10, -ans - 10])
    da = "$%s$" % ans
    wrongs = ["$%s$" % w for w in wr_vals]
    noidungcauhoi = "Cho tích $P = %s$. Nếu đổi dấu tất cả các thừa số của tích $P$ thì giá trị của tích mới thu được bằng" % expr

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
