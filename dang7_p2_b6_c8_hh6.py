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


def _build_tfn_content(noidungcauhoi, pairs):
    while True:
        chosen = [random.choice(p) for p in pairs]
        cnt = sum(1 for o, _ in chosen if o.startswith('\\True '))
        if 1 <= cnt <= 3:
            break
    random.shuffle(chosen)
    sa = [o for o, _ in chosen]
    ss = [lg for _, lg in chosen]
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n' +
            '\\choiceTFn \n' +
            '{' + str(sa[0]) + '}\n' +
            '{' + str(sa[1]) + '}\n' +
            '{' + str(sa[2]) + '}\n' +
            '{' + str(sa[3]) + '}\n' +
            '\\loigiai{ \n' +
            '\\begin{enumEX}[a)]{1} \n' +
            '\\item ' + str(ss[0]) + '\n' +
            '\\item ' + str(ss[1]) + '\n' +
            '\\item ' + str(ss[2]) + '\n' +
            '\\item ' + str(ss[3]) + '\n' +
            '\\end{enumEX}} \n' +
            '\\end{ex}\n \\end{minipage}\n\n')


def bt_dang7_p2_b6_c8_hh6(self):
    ang_xay = random.choice([28, 30, 35])
    ang_xaz = random.choice([135, 140, 145])
    ang_yaz = ang_xaz - ang_xay
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.95, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (X) at (-3.2,0);\n'
        '\\coordinate (Y) at (-2.4,1.6);\n'
        '\\coordinate (M) at (-1.2,0.8);\n'
        '\\coordinate (H) at (1.1,1.1);\n'
        '\\coordinate (Z) at (2.1,2.1);\n'
        '\\coordinate (T) at (0.0,2.2);\n'
        '\\draw[line width=1pt, ->] (A)--(X) node[left] {$x$};\n'
        '\\draw[line width=1pt, ->] (A)--(Y) node[above left] {$y$};\n'
        '\\draw[line width=1pt, ->] (A)--(Z) node[above right] {$z$};\n'
        '\\draw[line width=1pt, ->] (H)--(T) node[above left] {$t$};\n'
        '\\draw[line width=1pt] (0.9,0.9)--(0.7,1.1)--(0.9,1.3);\n'
        '\\fill (A) circle (1pt) node[below] {$A$};\n'
        '\\fill (M) circle (1pt) node[above right] {$M$};\n'
        '\\fill (H) circle (1pt) node[below right] {$H$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    noidungcauhoi = ('Quan sát hình vẽ dưới đây, biết $M$ thuộc tia $Ay$, $H$ thuộc tia $Az$, tia $Ht$ tạo với đường thẳng $Az$ góc vuông tại $H$, $\\widehat{xAy} = %d^\\circ$, $\\widehat{xAz} = %d^\\circ$ và $\\widehat{yAz} = %d^\\circ$.\\\\\n%s' % (ang_xay, ang_xaz, ang_yaz, tikz))
    p1 = (
        ('\\True Góc $\\widehat{xAy}$ là góc nhọn và góc $\\widehat{yAz}$ là góc tù',
         'Đúng. Vì $\\widehat{xAy} = %d^\\circ < 90^\\circ$ là góc nhọn và $90^\\circ < \\widehat{yAz} = %d^\\circ < 180^\\circ$ là góc tù.' % (ang_xay, ang_yaz)),
        ('Cả hai góc $\\widehat{xAy}$ và $\\widehat{yAz}$ đều là góc nhọn',
         'Sai. $\\widehat{yAz} = %d^\\circ > 90^\\circ$ là góc tù.' % ang_yaz),
    )
    p2 = (
        ('\\True Góc $\\widehat{AHt}$ và góc $\\widehat{tHz}$ đều là góc vuông',
         'Đúng. Do tia $Ht$ vuông góc với tia $Az$ tại $H$ và $HA, Hz$ là hai tia đối nhau nên $\\widehat{AHt} = \\widehat{tHz} = 90^\\circ$.'),
        ('Góc $\\widehat{AHz}$ là góc vuông',
         'Sai. Hai tia $HA, Hz$ đối nhau nên $\\widehat{AHz}$ là góc bẹt ($180^\\circ$).'),
    )
    p3 = (
        ('\\True Điểm $M$ nằm trong góc $\\widehat{xAz}$ và $\\widehat{xAM} < \\widehat{xAz}$',
         'Đúng. Vì $M \\in Ay$ (với tia $Ay$ nằm trong $\\widehat{xAz}$) nên $M$ nằm trong $\\widehat{xAz}$ và $\\widehat{xAM} = \\widehat{xAy} = %d^\\circ < %d^\\circ = \\widehat{xAz}$.' % (ang_xay, ang_xaz)),
        ('Góc $\\widehat{xAM}$ lớn hơn góc $\\widehat{xAz}$',
         'Sai. $\\widehat{xAM} = \\widehat{xAy} = %d^\\circ < %d^\\circ = \\widehat{xAz}$.' % (ang_xay, ang_xaz)),
    )
    p4 = (
        ('\\True Các góc $\\widehat{AMy}$ và $\\widehat{AHz}$ đều là góc bẹt',
         'Đúng. Vì $M$ nằm giữa $A, y$ và $H$ nằm giữa $A, z$ nên $MA, My$ đối nhau và $HA, Hz$ đối nhau, tạo thành các góc bẹt.'),
        ('Góc $\\widehat{xAz}$ nhỏ hơn góc $\\widehat{yAz}$',
         'Sai. $\\widehat{xAz} = %d^\\circ > %d^\\circ = \\widehat{yAz}$.' % (ang_xaz, ang_yaz)),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
