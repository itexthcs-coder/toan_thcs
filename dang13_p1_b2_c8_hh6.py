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

def bt_dang13_p1_b2_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'H', 'K', 'M', 'N', 'P'], 5)
    pA, pB, pC, pD, pE = pts
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0.8,0.6);\n'
        '\\coordinate (C) at (5.0,0.6);\n'
        '\\coordinate (D) at (2.8,0.6);\n'
        '\\coordinate (A) at (2.2,3.2);\n'
        '\\coordinate (E) at (2.5,1.9);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
        '\\draw[line width=1pt] (A)--(D);\n'
        '\\fill (A) circle (1pt) node[above] {$%s$};\n'
        '\\fill (B) circle (1pt) node[below left] {$%s$};\n'
        '\\fill (C) circle (1pt) node[below right] {$%s$};\n'
        '\\fill (D) circle (1pt) node[below] {$%s$};\n'
        '\\fill (E) circle (1pt) node[above right] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pB, pC, pD, pE)
    variant = random.choice(['ask_true', 'ask_false'])
    if variant == 'ask_true':
        noidungcauhoi = ('Quan sát hình vẽ dưới đây. Phát biểu nào sau đây \\textbf{đúng}?\\\\\n%s' % tikz)
        da = 'Hai điểm $%s$ và $%s$ nằm khác phía đối với điểm $%s$' % (pA, pD, pE)
        ds = [
            'Hai điểm $%s$ và $%s$ nằm khác phía đối với điểm $%s$' % (pD, pC, pB),
            'Điểm $%s$ nằm giữa hai điểm $%s$ và $%s$' % (pE, pB, pC),
            'Hai điểm $%s$ và $%s$ nằm cùng phía đối với điểm $%s$' % (pB, pC, pD),
        ]
        loigiai = ('Quan sát hình vẽ, ba điểm $%s, %s, %s$ thẳng hàng và điểm $%s$ nằm giữa $%s$ và $%s$, nên hai điểm $%s$ và $%s$ nằm khác phía đối với điểm $%s$.' % (pA, pE, pD, pE, pA, pD, pA, pD, pE))
    else:
        noidungcauhoi = ('Quan sát hình vẽ dưới đây. Phát biểu nào sau đây \\textbf{sai}?\\\\\n%s' % tikz)
        da = 'Hai điểm $%s$ và $%s$ nằm cùng phía đối với điểm $%s$' % (pA, pD, pE)
        ds = [
            'Điểm $%s$ nằm giữa hai điểm $%s$ và $%s$' % (pD, pB, pC),
            'Hai điểm $%s$ và $%s$ nằm cùng phía đối với điểm $%s$' % (pD, pC, pB),
            'Điểm $%s$ nằm giữa hai điểm $%s$ và $%s$' % (pE, pA, pD),
        ]
        loigiai = ('Trên đoạn thẳng $%s%s$, điểm $%s$ nằm giữa $%s$ và $%s$ nên hai điểm $%s$ và $%s$ nằm khác phía (không thể cùng phía) đối với điểm $%s$.' % (pA, pD, pE, pA, pD, pA, pD, pE))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
