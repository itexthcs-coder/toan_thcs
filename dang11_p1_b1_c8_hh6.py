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

def bt_dang11_p1_b1_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'H', 'K', 'M', 'N', 'P', 'Q'], 4)
    p1, p2, p3, q1 = pts[0], pts[1], pts[2], pts[3]
    d = random.choice(['a', 'b', 'd', 'm', 'n'])
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (P1) at (1.0,1.0);\n'
        '\\coordinate (P2) at (3.0,1.4);\n'
        '\\coordinate (P3) at (5.0,1.8);\n'
        '\\coordinate (Q1) at (2.4,2.3);\n'
        '\\draw[line width=1pt] (0,0.8)--(6.0,2.0) node[right] {$%s$};\n'
        '\\fill (P1) circle (1pt) node[below] {$%s$};\n'
        '\\fill (P2) circle (1pt) node[below] {$%s$};\n'
        '\\fill (P3) circle (1pt) node[below] {$%s$};\n'
        '\\fill (Q1) circle (1pt) node[above] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (d, p1, p2, p3, q1)
    mode = random.choice(['not_name', 'all_names'])
    p_bad = random.choice([p1, p2, p3])
    if mode == 'not_name':
        noidungcauhoi = ('Quan sát hình vẽ dưới đây. Cách gọi tên nào sau đây \\textbf{không} chỉ đường thẳng $%s$?\\\\\n%s' % (d, tikz))
        da = 'Đường thẳng $%s%s$' % (p_bad, q1)
        ds = [
            'Đường thẳng $%s%s$' % (p1, p2),
            'Đường thẳng $%s%s$' % (p2, p3),
            'Đường thẳng $%s%s$' % (p1, p3),
        ]
        loigiai = ('Ba điểm $%s, %s, %s$ cùng nằm trên đường thẳng $%s$ nên các đường thẳng $%s%s$, $%s%s$, $%s%s$ đều là tên gọi khác của đường thẳng $%s$. Điểm $%s$ không thuộc $%s$ nên đường thẳng $%s%s$ không phải là đường thẳng $%s$.' % (p1, p2, p3, d, p1, p2, p2, p3, p1, p3, d, q1, d, p_bad, q1, d))
    else:
        noidungcauhoi = ('Quan sát hình vẽ dưới đây. Nhóm các tên gọi nào sau đây cùng chỉ đường thẳng $%s$?\\\\\n%s' % (d, tikz))
        da = '$%s%s$, $%s%s$ và $%s%s$' % (p1, p2, p2, p3, p1, p3)
        ds = [
            '$%s%s$, $%s%s$ và $%s%s$' % (p1, p2, p2, q1, p1, p3),
            '$%s%s$, $%s%s$ và $%s%s$' % (p1, q1, p2, p3, p1, p3),
            '$%s%s$, $%s%s$ và $%s%s$' % (p1, p2, p2, p3, p3, q1),
        ]
        loigiai = ('Vì ba điểm $%s, %s, %s$ đều thuộc đường thẳng $%s$ nên $%s%s$, $%s%s$ và $%s%s$ cùng chỉ một đường thẳng là đường thẳng $%s$. Điểm $%s$ không thuộc đường thẳng $%s$.' % (p1, p2, p3, d, p1, p2, p2, p3, p1, p3, d, q1, d))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
