# -*- coding: utf-8 -*-
"""
Created on Thu Dec 26 13:10:00 2024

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

def bt_dang9_p3_b4_c3_ds6(self):
    k = random.choice([1, 2])
    # Bottom: -1, k, -k, -1 -> Row2: -k, -k^2, k -> Row1: k^3, -k^3 -> Top: -k^6
    # If we ask sum of Row 1 and Top: k^3 + (-k^3) + (-k^6) = -k^6, or top p: -1 or -64
    top = -(k**6)
    r1_1 = k**3
    r2_2 = -(k**2)
    ans = top
    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\draw[line width=1pt] (0,0) rectangle (1.2,0.8) node[midway] {$-1$};\n"
        "\\draw[line width=1pt] (1.2,0) rectangle (2.4,0.8) node[midway] {$?$};\n"
        "\\draw[line width=1pt] (2.4,0) rectangle (3.6,0.8) node[midway] {$?$};\n"
        "\\draw[line width=1pt] (3.6,0) rectangle (4.8,0.8) node[midway] {$-1$};\n"
        "\\draw[line width=1pt] (0.6,0.8) rectangle (1.8,1.6) node[midway] {$%s$};\n"
        "\\draw[line width=1pt] (1.8,0.8) rectangle (3.0,1.6) node[midway] {$?$};\n"
        "\\draw[line width=1pt] (3.0,0.8) rectangle (4.2,1.6) node[midway] {$%s$};\n"
        "\\draw[line width=1pt] (1.2,1.6) rectangle (2.4,2.4) node[midway] {$?$};\n"
        "\\draw[line width=1pt] (2.4,1.6) rectangle (3.6,2.4) node[midway] {$?$};\n"
        "\\draw[line width=1pt] (1.8,2.4) rectangle (3.0,3.2) node[midway] {$p$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
        % (-k, k)
    )
    noidungcauhoi = "Điền số vào các ô dấu ``?'' sao cho số trong mỗi ô ở hàng trên bằng tích các số trong hai ô kề với nó ở hàng ngay dưới (như hình vẽ). Hãy tìm giá trị của số $p$ ở ô trên cùng.\n" + tikz
    dapan = '\\shortans[0]{$%s$}\n' % ans
    loigiai = (
        "Tính từ hàng dưới lên:\\\\"
        "- Hàng $1$ (dưới cùng): $(-1) \\cdot %s = %s$ và $(-%s) \\cdot (-1) = %s$, nên hai ô giữa lần lượt là $%s$ và $-%s$.\\\\"
        "- Hàng $2$: ô giữa là $%s \\cdot (-%s) = %s$.\\\\"
        "- Hàng $3$: hai ô lần lượt là $(-%s) \\cdot (%s) = %s$ và $(%s) \\cdot %s = %s$.\\\\"
        "- Đỉnh tháp $p = %s \\cdot (%s) = %s$."
        % (k, -k, k, k, k, k,
           k, k, r2_2,
           k, r2_2, r1_1, r2_2, k, -r1_1,
           r1_1, -r1_1, top)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
