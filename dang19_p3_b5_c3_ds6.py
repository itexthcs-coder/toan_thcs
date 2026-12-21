# -*- coding: utf-8 -*-
"""
Created on Thu Dec 26 14:45:00 2024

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

def bt_dang19_p3_b5_c3_ds6(self):
    h1 = random.randint(40, 90)
    t = random.choice([5, 6, 8])
    v = random.randint(12, 26)
    h2 = h1 + t * v
    ans = -v
    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\draw[line width=1pt, ->] (0,-2.4)--(0,0.6) node[above] {Độ cao (m)};\n"
        "\\draw[line width=1pt, dashed] (-1.8,0)--(1.8,0);\n"
        "\\fill (0,0) circle (1pt) node[right] {Mực nước biển ($0$)};\n"
        "\\fill (0,-0.8) circle (1pt) node[left] {$A$ ($-%s\\text{ m}$)};\n"
        "\\fill (0,-1.9) circle (1pt) node[left] {$B$ ($-%s\\text{ m}$)};\n"
        "\\draw[line width=1pt, ->] (0.5,-0.8)--(0.5,-1.9);\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
        % (h1, h2)
    )
    noidungcauhoi = "Một tàu ngầm lặn theo phương thẳng đứng từ độ cao $-%s\\text{ m}$ (vị trí $A$) xuống độ cao $-%s\\text{ m}$ (vị trí $B$) hết $%s$ phút (như hình vẽ).\n" % (h1, h2, t) + tikz + "Hỏi trung bình mỗi phút, độ cao của tàu ngầm thay đổi bao nhiêu mét (đáp án ghi bằng số nguyên âm nếu lặn xuống)?"
    dapan = '\\shortans[0]{$%s$}\n' % ans
    delta = -h2 - (-h1)
    loigiai = (
        "Độ cao thay đổi từ $A$ đến $B$ là: $(-%s) - (-%s) = %s\\text{ (m)}$.\\\\"
        "Trung bình mỗi phút độ cao của tàu ngầm thay đổi là: $(%s) : %s = %s\\text{ (m)}$."
        % (h2, h1, delta, delta, t, ans)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
