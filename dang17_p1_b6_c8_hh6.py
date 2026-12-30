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


def bt_dang17_p1_b6_c8_hh6(self):
    v = random.choice(['O', 'A'])
    pt = random.choice(['B', 'M', 'K'])
    side = random.choice(['right', 'left'])
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (0,0);\n'
        '\\draw[line width=1pt, ->] (O)--(-2.6,0) node[left] {$x$};\n'
        '\\draw[line width=1pt, ->] (O)--(2.6,0) node[right] {$y$};\n'
        '\\draw[line width=1pt, ->] (O)--(0,2.2) node[above] {$z$};\n'
        '\\draw[line width=1pt] (0.3,0)--(0.3,0.3)--(0,0.3);\n'
        '\\fill (O) circle (1pt) node[below] {$%s$};\n'
        '\\coordinate (P) at (%s);\n'
        '\\fill (P) circle (1pt) node[above] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (v, '1.5,1.3' if side == 'right' else '-1.5,1.3', pt)
    if side == 'right':
        ask_ray = random.choice(['x', 'y'])
        if ask_ray == 'x':
            noidungcauhoi = ('Cho hình vẽ với hai tia đối nhau $%sx, %sy$ và $\\widehat{y%sz} = 90^\\circ$. Điểm $%s$ nằm trong góc $\\widehat{y%sz}$. Khi đó góc $\\widehat{x%s%s}$ là loại góc nào?\\\\\n%s' % (v, v, v, pt, v, v, pt, tikz))
            da = 'Góc tù'
            ds = ['Góc nhọn', 'Góc vuông', 'Góc bẹt']
            loigiai = ('Vì $%s$ nằm trong góc $\\widehat{y%sz}$ nên tia $%s%s$ nằm về phía bên kia của tia $%sz$ so với tia $%sx$, làm góc $\\widehat{x%s%s}$ lớn hơn góc vuông $\\widehat{x%sz} = 90^\\circ$ và nhỏ hơn góc bẹt $\\widehat{x%sy} = 180^\\circ$. Vậy $\\widehat{x%s%s}$ là góc tù.' % (pt, v, v, pt, v, v, v, pt, v, v, v, pt))
        else:
            noidungcauhoi = ('Cho hình vẽ với hai tia đối nhau $%sx, %sy$ và $\\widehat{y%sz} = 90^\\circ$. Điểm $%s$ nằm trong góc $\\widehat{y%sz}$. Khi đó góc $\\widehat{y%s%s}$ là loại góc nào?\\\\\n%s' % (v, v, v, pt, v, v, pt, tikz))
            da = 'Góc nhọn'
            ds = ['Góc tù', 'Góc vuông', 'Góc bẹt']
            loigiai = ('Vì $%s$ nằm trong góc vuông $\\widehat{y%sz}$ nên tia $%s%s$ nằm hoàn toàn bên trong góc vuông đó, suy ra $0^\\circ < \\widehat{y%s%s} < 90^\\circ$. Vậy $\\widehat{y%s%s}$ là góc nhọn.' % (pt, v, v, pt, v, pt, v, pt))
    else:
        ask_ray = random.choice(['y', 'x'])
        if ask_ray == 'y':
            noidungcauhoi = ('Cho hình vẽ với hai tia đối nhau $%sx, %sy$ và $\\widehat{y%sz} = 90^\\circ$. Điểm $%s$ nằm trong góc $\\widehat{x%sz}$. Khi đó góc $\\widehat{y%s%s}$ là loại góc nào?\\\\\n%s' % (v, v, v, pt, v, v, pt, tikz))
            da = 'Góc tù'
            ds = ['Góc nhọn', 'Góc vuông', 'Góc bẹt']
            loigiai = ('Vì $%s$ nằm trong góc $\\widehat{x%sz}$ nên góc $\\widehat{y%s%s}$ lớn hơn góc vuông $\\widehat{y%sz} = 90^\\circ$ và nhỏ hơn góc bẹt $\\widehat{y%sx} = 180^\\circ$. Vậy $\\widehat{y%s%s}$ là góc tù.' % (pt, v, v, pt, v, v, v, pt))
        else:
            noidungcauhoi = ('Cho hình vẽ với hai tia đối nhau $%sx, %sy$ và $\\widehat{x%sz} = 90^\\circ$. Điểm $%s$ nằm trong góc $\\widehat{x%sz}$. Khi đó góc $\\widehat{x%s%s}$ là loại góc nào?\\\\\n%s' % (v, v, v, pt, v, v, pt, tikz))
            da = 'Góc nhọn'
            ds = ['Góc tù', 'Góc vuông', 'Góc bẹt']
            loigiai = ('Vì $%s$ nằm trong góc vuông $\\widehat{x%sz}$ nên $0^\\circ < \\widehat{x%s%s} < 90^\\circ$. Vậy $\\widehat{x%s%s}$ là góc nhọn.' % (pt, v, v, pt, v, pt))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
