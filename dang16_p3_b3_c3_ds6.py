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

def bt_dang16_p3_b3_c3_ds6(self):
    t = random.choice([2, 3, 4, 5])
    k = random.choice([5, 6, 7, 8, 9])
    # Box 1 sum = t + k, contains card k
    a1 = -random.choice([1, 2, 3])
    b1_cards = [k, a1, t - a1]
    # Box 2 sum = t
    a2 = random.choice([4, 5])
    b2 = -random.choice([2, 3])
    b2_cards = [a2, b2, t - a2 - b2]
    # Box 3 sum = t - k
    c3_1 = -random.choice([5, 6, 7])
    c3_2 = random.choice([8, 9, 10])
    c3_3 = (t - k) - (c3_1 + c3_2)
    b3_cards = [c3_1, c3_2, c3_3]

    ans = k
    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\draw[line width=1pt] (0,0) rectangle (2.6,1.2);\n"
        "\\node at (1.3,0.6) {$%s;\\, %s;\\, %s$};\n"
        "\\node[below] at (1.3,-0.1) {Hộp $1$};\n"
        "\\draw[line width=1pt] (3.4,0) rectangle (6.0,1.2);\n"
        "\\node at (4.7,0.6) {$%s;\\, %s;\\, %s$};\n"
        "\\node[below] at (4.7,-0.1) {Hộp $2$};\n"
        "\\draw[line width=1pt] (6.8,0) rectangle (9.4,1.2);\n"
        "\\node at (8.1,0.6) {$%s;\\, %s;\\, %s$};\n"
        "\\node[below] at (8.1,-0.1) {Hộp $3$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
        % (b1_cards[0], b1_cards[1], b1_cards[2],
           b2_cards[0], b2_cards[1], b2_cards[2],
           b3_cards[0], b3_cards[1], b3_cards[2])
    )
    noidungcauhoi = (
        "Có ba chiếc hộp đựng các tấm bìa ghi số nguyên như hình vẽ dưới đây.\n"
        + tikz +
        "Hỏi phải chuyển tấm bìa ghi số nào từ Hộp $1$ sang Hộp $3$ để tổng các số ghi trên các tấm bìa trong mỗi hộp đều bằng nhau?"
    )
    dapan = '\\shortans[0]{$%s$}\n' % ans
    s1, s2, s3 = sum(b1_cards), sum(b2_cards), sum(b3_cards)
    loigiai = (
        "Tổng các số trong mỗi hộp ban đầu lần lượt là:\\\\"
        "Hộp $1$: $%s + %s + %s = %s$;\\\\"
        "Hộp $2$: $%s + %s + %s = %s$;\\\\"
        "Hộp $3$: $%s + %s + %s = %s$.\\\\"
        "Tổng của cả ba hộp là $%s + %s + (%s) = %s$, nên khi bằng nhau mỗi hộp phải có tổng là $%s : 3 = %s$.\\\\"
        "Do đó Hộp $1$ cần chuyển đi $%s - %s = %s$ sang Hộp $3$. Vậy cần chuyển tấm bìa ghi số $%s$."
        % (b1_cards[0], fmt_p(b1_cards[1]), fmt_p(b1_cards[2]), s1,
           b2_cards[0], fmt_p(b2_cards[1]), fmt_p(b2_cards[2]), s2,
           fmt_p(c3_1), c3_2, fmt_p(c3_3), s3,
           s1, s2, s3, s1 + s2 + s3, s1 + s2 + s3, t,
           s1, t, k, ans)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
