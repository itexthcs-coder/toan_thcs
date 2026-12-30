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
def bt_dang1_p2_b3_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'M', 'N', 'P', 'Q'], 4)
    pA, pB, pC, pD = pts
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0.8,0);\n'
        '\\coordinate (B) at (2.1,0);\n'
        '\\coordinate (C) at (3.4,0);\n'
        '\\coordinate (D) at (4.7,0);\n'
        '\\draw[line width=1pt] (0,0)--(5.5,0);\n'
        '\\fill (A) circle (1pt) node[below] {$%s$};\n'
        '\\fill (B) circle (1pt) node[below] {$%s$};\n'
        '\\fill (C) circle (1pt) node[below] {$%s$};\n'
        '\\fill (D) circle (1pt) node[below] {$%s$};\n'
        '\\node[left] at (0,0) {$x$};\n'
        '\\node[right] at (5.5,0) {$y$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pB, pC, pD)
    noidungcauhoi = ('Quan sát bốn điểm phân biệt $%s, %s, %s, %s$ cùng nằm trên đường thẳng $xy$ như hình vẽ dưới đây:\\\\\n%s' % (pA, pB, pC, pD, tikz))
    pair1 = (
        ('\\True Đoạn thẳng $%s%s$ và đoạn thẳng $%s%s$ là cùng một đoạn thẳng' % (pA, pC, pC, pA),
         'Đúng. Đoạn thẳng $%s%s$ và đoạn thẳng $%s%s$ có chung hai đầu mút $%s, %s$ và tất cả các điểm nằm giữa chúng nên là cùng một đoạn thẳng.' % (pA, pC, pC, pA, pA, pC)),
        ('Đoạn thẳng $%s%s$ và đoạn thẳng $%s%s$ là cùng một đoạn thẳng' % (pA, pB, pA, pC),
         'Sai. Hai đoạn thẳng $%s%s$ và $%s%s$ có hai đầu mút khác nhau (điểm $%s$ thuộc đoạn $%s%s$ nhưng không thuộc đoạn $%s%s$) nên là hai đoạn thẳng khác nhau.' % (pA, pB, pA, pC, pC, pA, pC, pA, pB)),
    )
    pair2 = (
        ('\\True Điểm $%s$ vừa thuộc đoạn thẳng $%s%s$, vừa thuộc đoạn thẳng $%s%s$' % (pB, pA, pC, pB, pD),
         'Đúng. Điểm $%s$ nằm giữa $%s$ và $%s$ nên $%s$ thuộc đoạn thẳng $%s%s$; đồng thời $%s$ là đầu mút của đoạn thẳng $%s%s$.' % (pB, pA, pC, pB, pA, pC, pB, pB, pD)),
        ('Điểm $%s$ thuộc đoạn thẳng $%s%s$' % (pD, pA, pC),
         'Sai. Điểm $%s$ không trùng $%s, %s$ và không nằm giữa $%s, %s$ nên $%s$ không thuộc đoạn thẳng $%s%s$.' % (pD, pA, pC, pA, pC, pD, pA, pC)),
    )
    pair3 = (
        ('\\True Điểm $%s$ thuộc tia $%s%s$ nhưng không thuộc đoạn thẳng $%s%s$' % (pD, pA, pB, pA, pC),
         'Đúng. Tia $%s%s$ kéo dài qua $%s, %s$ nên chứa $%s$; còn đoạn thẳng $%s%s$ bị giới hạn bởi hai mút $%s, %s$ nên không chứa $%s$.' % (pA, pB, pB, pC, pD, pA, pC, pA, pC, pD)),
        ('Mọi điểm nằm trên tia $%s%s$ đều thuộc đoạn thẳng $%s%s$' % (pA, pB, pA, pB),
         'Sai. Tia $%s%s$ kéo dài mãi về phía $%s$ nên chứa cả $%s, %s$, trong khi các điểm này không thuộc đoạn thẳng $%s%s$.' % (pA, pB, pB, pC, pD, pA, pB)),
    )
    pair4 = (
        ('\\True Trong bốn điểm đã cho, có tất cả $6$ đoạn thẳng có hai đầu mút là hai trong bốn điểm đó' % (),
         'Đúng. Số đoạn thẳng nối hai trong bốn điểm phân biệt là $\\dfrac{4 \\cdot 3}{2} = 6$ (đoạn thẳng gồm $%s%s, %s%s, %s%s, %s%s, %s%s, %s%s$).' % (pA, pB, pA, pC, pA, pD, pB, pC, pB, pD, pC, pD)),
        ('Trong bốn điểm đã cho, chỉ có $3$ đoạn thẳng có hai đầu mút là hai trong bốn điểm đó' % (),
         'Sai. Hai đoạn thẳng có đầu mút khác nhau thì khác nhau, do đó bốn điểm thẳng hàng tạo thành $\\dfrac{4 \\cdot 3}{2} = 6$ đoạn thẳng.' % ()),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
