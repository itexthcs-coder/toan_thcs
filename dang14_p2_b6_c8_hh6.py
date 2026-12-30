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


def bt_dang14_p2_b6_c8_hh6(self):
    v = random.choice(['O', 'I', 'M'])
    ang = random.choice([45, 50, 55, 60])
    obt = 180 - ang
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (0,0);\n'
        '\\draw[line width=1pt, ->] (O)--(-2.5,0) node[left] {$x$};\n'
        '\\draw[line width=1pt, ->] (O)--(2.5,0) node[right] {$x\'$};\n'
        '\\draw[line width=1pt, ->] (O)--(-1.5,-1.8) node[below left] {$y\'$};\n'
        '\\draw[line width=1pt, ->] (O)--(1.5,1.8) node[above right] {$y$};\n'
        '\\fill (O) circle (1pt) node[above left] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % v
    noidungcauhoi = ('Cho hai đường thẳng $xx\'$ và $yy\'$ cắt nhau tại $%s$ (như hình vẽ), biết $\\widehat{x\'%sy} = %d^\\circ$, $\\widehat{x%sy\'} = %d^\\circ$ và $\\widehat{x%sy} = \\widehat{x\'%sy\'} = %d^\\circ$.\\\\\n%s' % (v, v, ang, v, ang, v, v, obt, tikz))
    p1 = (
        ('\\True Trên hình vẽ có $2$ góc nhọn là $\\widehat{x\'%sy}$ và $\\widehat{x%sy\'}$' % (v, v),
         'Đúng. Vì $\\widehat{x\'%sy} = \\widehat{x%sy\'} = %d^\\circ < 90^\\circ$ nên cả hai là góc nhọn.' % (v, v, ang)),
        ('Trên hình vẽ có $4$ góc nhọn',
         'Sai. Chỉ có $2$ góc bằng $%d^\\circ$ là góc nhọn, còn $2$ góc kia bằng $%d^\\circ$ là góc tù.' % (ang, obt)),
    )
    p2 = (
        ('\\True Trên hình vẽ có $2$ góc tù là $\\widehat{x%sy}$ và $\\widehat{x\'%sy\'}$' % (v, v),
         'Đúng. Vì $90^\\circ < %d^\\circ < 180^\\circ$ nên $\\widehat{x%sy}$ và $\\widehat{x\'%sy\'}$ là hai góc tù.' % (obt, v, v)),
        ('Góc $\\widehat{x%sy}$ là góc vuông' % v,
         'Sai. $\\widehat{x%sy} = %d^\\circ > 90^\\circ$ nên là góc tù.' % (v, obt)),
    )
    p3 = (
        ('\\True Trên hình vẽ có $2$ góc bẹt là $\\widehat{x%sx\'}$ và $\\widehat{y%sy\'}$' % (v, v),
         'Đúng. Hai cặp tia đối nhau $(%sx, %sx\')$ và $(%sy, %sy\')$ tạo thành $2$ góc bẹt đều bằng $180^\\circ$.' % (v, v, v, v)),
        ('Trên hình vẽ không có góc bẹt nào',
         'Sai. Hai đường thẳng $xx\', yy\'$ qua $%s$ tạo thành $2$ góc bẹt $\\widehat{x%sx\'}$ và $\\widehat{y%sy\'}$.' % (v, v, v)),
    )
    p4 = (
        ('\\True Trong các góc không phải góc bẹt tại đỉnh $%s$, góc lớn hơn góc nhỏ đúng $%d^\\circ$' % (v, obt - ang),
         'Đúng. Hiệu giữa góc tù và góc nhọn là $%d^\\circ - %d^\\circ = %d^\\circ$.' % (obt, ang, obt - ang)),
        ('Trên hình vẽ có tổng cộng $4$ góc đỉnh $%s$ (tính cả góc bẹt)' % v,
         'Sai. Với $4$ tia chung gốc $%s$ có tất cả $\\dfrac{4 \\cdot 3}{2} = 6$ góc (gồm $2$ góc nhọn, $2$ góc tù và $2$ góc bẹt).' % v),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
