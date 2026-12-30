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


def _fmt_dec(val):
    s = format(val.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')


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
def bt_dang3_p1_b4_c8_hh6(self):
    pts = random.sample(['A', 'B', 'M', 'P', 'Q', 'N'], 3)
    pA, pM, pB = pts
    half_len = random.choice([2, 3])
    full_len = 2 * half_len
    if half_len == 2:
        seg_cmd = '\\draw[line width=1.4pt] (0.5,1.2)--(4.5,1.2);\n\\fill (0.5,1.2) circle (1.2pt) node[above] {$%s$};\n\\fill (4.5,1.2) circle (1.2pt) node[above] {$%s$};\n\\draw[line width=0.7pt, dashed] (0.5,1.2)--(0.5,0.8);\n\\draw[line width=0.7pt, dashed] (4.5,1.2)--(4.5,0.8);\n' % (pA, pB)
    else:
        seg_cmd = '\\draw[line width=1.4pt] (0.5,1.2)--(6.5,1.2);\n\\fill (0.5,1.2) circle (1.2pt) node[above] {$%s$};\n\\fill (6.5,1.2) circle (1.2pt) node[above] {$%s$};\n\\draw[line width=0.7pt, dashed] (0.5,1.2)--(0.5,0.8);\n\\draw[line width=0.7pt, dashed] (6.5,1.2)--(6.5,0.8);\n' % (pA, pB)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.95, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0)--(7.5,0)--(7.5,0.8)--(0,0.8)--cycle;\n'
        '\\foreach \\x in {0,1,2,3,4,5,6} {\n'
        '  \\draw[line width=0.8pt] (0.5+\\x,0.8)--(0.5+\\x,0.52);\n'
        '  \\node[below] at (0.5+\\x,0.52) {\\x};\n'
        '}\n'
        '\\node[below] at (7.05,0.52) {cm};\n'
        + seg_cmd +
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    noidungcauhoi = ('Quan sát hình vẽ đoạn thẳng $%s%s$ đặt dọc theo thước thẳng chia vạch xăng-ti-mét dưới đây. Gọi $%s$ là trung điểm của đoạn thẳng $%s%s$. Điểm $%s$ trùng với vạch nào trên thước?\\\\\n%s' % (pA, pB, pM, pA, pB, pM, tikz))
    da = 'Vạch $%d\\text{ cm}$' % half_len
    other_ticks = [v for v in [1, 2, 3, 4, 5] if v != half_len][:3]
    ds = ['Vạch $%d\\text{ cm}$' % v for v in other_ticks]
    loigiai = ('Đoạn thẳng $%s%s$ có đầu $%s$ ở vạch $0\\text{ cm}$ và đầu $%s$ ở vạch $%d\\text{ cm}$ nên $%s%s = %d\\text{ cm}$.\\\\\nVì $%s$ là trung điểm của $%s%s$ nên $%s%s = \\dfrac{%d}{2} = %d\\text{ cm}$, tức điểm $%s$ trùng với vạch $%d\\text{ cm}$ trên thước.' % (pA, pB, pA, pB, full_len, pA, pB, full_len, pM, pA, pB, pA, pM, full_len, half_len, pM, half_len))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
