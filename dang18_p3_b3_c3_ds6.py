# -*- coding: utf-8 -*-
"""
Created on Thu Dec 26 11:45:00 2024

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

def fmt_dec(val):
    s = format(val.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')

def bt_dang18_p3_b3_c3_ds6(self):
    h0 = random.randint(250, 550)
    d1 = random.randint(120, 260)
    u1 = random.randint(80, 170)
    d2 = random.randint(30, 75)
    # ans = -h0 - (d1 - (u1 - d2))
    ans = -h0 - (d1 - (u1 - d2))
    while ans < -999:
        h0 = random.randint(200, 420)
        ans = -h0 - (d1 - (u1 - d2))

    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\draw[line width=1pt, ->] (0,-2.6)--(0,0.8) node[above] {Độ cao (m)};\n"
        "\\draw[line width=1pt, dashed] (-1.8,0)--(1.8,0);\n"
        "\\fill (0,0) circle (1pt) node[right] {Mực nước biển ($0$)};\n"
        "\\fill (0,-1.4) circle (1pt) node[left] {Vị trí đầu};\n"
        "\\fill (0,-2.1) circle (1pt) node[left] {Vị trí cuối};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    )
    noidungcauhoi = (
        "Một thiết bị lặn thăm dò đáy biển đang ở độ cao $-%s\\text{ m}$ so với mực nước biển.\n"
        % h0 + tikz +
        "Sau một chuỗi lệnh điều chỉnh, độ cao mới của thiết bị (tính bằng mét) được cho bởi biểu thức $(-%s) - [%s - (%s - %s)]$. Hỏi độ cao mới của thiết bị là bao nhiêu mét?"
        % (h0, d1, u1, d2)
    )
    dapan = '\\shortans[0]{$%s$}\n' % ans
    inner = u1 - d2
    brack = d1 - inner
    loigiai = (
        "Áp dụng quy tắc dấu ngoặc để tính biểu thức độ cao mới:\\\\"
        "$(-%s) - [%s - (%s - %s)] = -%s - [%s - %s] = -%s - %s = %s\\text{ (m)}$."
        % (h0, d1, u1, d2, h0, d1, inner, h0, brack, ans)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
