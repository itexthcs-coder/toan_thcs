import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac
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
from fractions import Fraction
from collections import Counter
from random import sample
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)


def _p1_wrap(noidungcauhoi, da, ds, loigiai):
    seen = {da}
    unique_ds = []
    for d in ds:
        if d not in seen:
            seen.add(d)
            unique_ds.append(d)
    assert len(unique_ds) == 3, 'Expected 3 distinct distractors'
    list_1 = ['\\True ' + da] + unique_ds
    random.shuffle(list_1)
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n\\choice \n' +
            '{' + str(list_1[0]) + '}\n' +
            '{' + str(list_1[1]) + '}\n' +
            '{' + str(list_1[2]) + '}\n' +
            '{' + str(list_1[3]) + '}\n' +
            '\\loigiai{' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')

def bt_dang12_p1_b1_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'H', 'K', 'M', 'N', 'P', 'Q'], 5)
    a, b, c, d, e = pts[0], pts[1], pts[2], pts[3], pts[4]
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (1.0,1.0);\n'
        '\\coordinate (B) at (3.0,1.4);\n'
        '\\coordinate (C) at (5.0,1.8);\n'
        '\\coordinate (D) at (2.0,2.15);\n'
        '\\coordinate (E) at (4.0,0.65);\n'
        '\\draw[line width=1pt] (0,0.8)--(6.0,2.0);\n'
        '\\draw[line width=1pt] (1.4,2.6)--(4.6,0.2);\n'
        '\\fill (A) circle (1pt) node[above left] {$%s$};\n'
        '\\fill (B) circle (1pt) node[above right] {$%s$};\n'
        '\\fill (C) circle (1pt) node[below right] {$%s$};\n'
        '\\fill (D) circle (1pt) node[above right] {$%s$};\n'
        '\\fill (E) circle (1pt) node[below left] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (a, b, c, d, e)
    mode = random.choice(['which_collinear', 'count_collinear'])
    if mode == 'which_collinear':
        choice_true = random.choice([
            '$%s, %s, %s$' % (a, b, c),
            '$%s, %s, %s$' % (d, b, e),
        ])
        noidungcauhoi = ('Quan sát hình vẽ dưới đây. Bộ ba điểm nào sau đây thẳng hàng?\\\\\n%s' % tikz)
        da = choice_true
        ds = [
            '$%s, %s, %s$' % (a, b, d),
            '$%s, %s, %s$' % (a, d, c),
            '$%s, %s, %s$' % (c, b, e),
        ]
        if choice_true == ('$%s, %s, %s$' % (a, b, c)):
            loigiai = ('Quan sát hình vẽ, ba điểm $%s, %s, %s$ cùng nằm trên một đường thẳng nên chúng thẳng hàng (ngoài ra còn có bộ ba điểm $%s, %s, %s$ thẳng hàng). Các bộ ba điểm còn lại không cùng nằm trên một đường thẳng.' % (a, b, c, d, b, e))
        else:
            loigiai = ('Quan sát hình vẽ, ba điểm $%s, %s, %s$ cùng nằm trên một đường thẳng nên chúng thẳng hàng (ngoài ra còn có bộ ba điểm $%s, %s, %s$ thẳng hàng). Các bộ ba điểm còn lại không cùng nằm trên một đường thẳng.' % (d, b, e, a, b, c))
    else:
        noidungcauhoi = ('Quan sát hình vẽ dưới đây. Trên hình có tất cả bao nhiêu bộ ba điểm thẳng hàng?\\\\\n%s' % tikz)
        da = '$2$ bộ ba điểm thẳng hàng'
        ds = [
            '$1$ bộ ba điểm thẳng hàng',
            '$3$ bộ ba điểm thẳng hàng',
            '$4$ bộ ba điểm thẳng hàng',
        ]
        loigiai = ('Quan sát hai đường thẳng cắt nhau tại $%s$ trên hình vẽ, có đúng $2$ bộ ba điểm thẳng hàng là: $(%s, %s, %s)$ và $(%s, %s, %s)$.' % (b, a, b, c, d, b, e))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
