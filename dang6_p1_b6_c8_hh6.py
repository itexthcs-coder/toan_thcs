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


def bt_dang6_p1_b6_c8_hh6(self):
    v = random.choice(['O', 'M', 'I'])
    base_ray = random.choice(['x', 'd'])
    choice_ray = random.choice([('a', 40), ('b', 70), ('c', 130)])
    r_name, deg = choice_ray
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1.1, font=\\tiny, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (0,0);\n'
        '\\draw[line width=1pt] (3.0,0) arc (0:180:3.0) -- (-3.0,0) -- cycle;\n'
        '\\draw[line width=1pt] (2.0,0) arc (0:180:2.0);\n'
        '\\foreach \\k in {0,10,...,180} {\\draw[line width=1pt] (\\k:2.84)--(\\k:3.0);}\n'
        '\\draw[line width=1pt, ->] (O)--(-3.7,0) node[left] {$%s$};\n'
        '\\draw[line width=1pt, ->] (O)--(140:3.7) node[above left] {$a$};\n'
        '\\draw[line width=1pt, ->] (O)--(110:3.7) node[above] {$b$};\n'
        '\\draw[line width=1pt, ->] (O)--(50:3.7) node[above right] {$c$};\n'
        '\\foreach \\k in {0,20,...,180} {\\node[fill=white, inner sep=0.8pt] at (180-\\k:3.28) {$\\k$};}\n'
        '\\foreach \\k in {0,20,...,180} {\\node[fill=white, inner sep=0.8pt] at (\\k:2.32) {$\\k$};}\n'
        '\\foreach \\k in {10,30,...,170} {\\node[fill=white, inner sep=0.8pt] at (180-\\k:2.64) {$\\k$};}\n'
        '\\fill (O) circle (1pt) node[below] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (base_ray, v)
    noidungcauhoi = ('Quan sát hình vẽ thước đo góc đặt tại đỉnh $%s$ (tia $%s%s$ đi qua vạch $0$ ở vòng ngoài bên trái). Số đo của góc $\\widehat{%s%s%s}$ bằng bao nhiêu?\\\\\n%s' % (v, v, base_ray, base_ray, v, r_name, tikz))
    da = '$%d^\\circ$' % deg
    wrong1 = 180 - deg
    wrong2 = deg + 10
    wrong3 = deg - 10
    ds = ['$%d^\\circ$' % wrong1, '$%d^\\circ$' % wrong2, '$%d^\\circ$' % wrong3]
    loigiai = ('Vì tia $%s%s$ đi qua vạch $0$ ở vòng cung ngoài (bên trái), ta đọc số đo trên vòng cung ngoài tại vị trí tia $%s%s$ đi qua. Tia $%s%s$ đi qua vạch $%d$, nên $\\widehat{%s%s%s} = %d^\\circ$.' % (v, base_ray, v, r_name, v, r_name, deg, base_ray, v, r_name, deg))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
