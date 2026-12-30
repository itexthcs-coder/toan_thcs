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
def bt_dang10_p2_b3_c8_hh6(self):
    pts = random.sample(['M', 'N', 'P', 'Q', 'A', 'B'], 4)
    pM, pN, pP, pQ = pts
    r_val = random.choice([4, 5, 6, 7])
    op = r_val - random.choice([1, 2])
    oq = r_val + random.choice([2, 3])
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (2.2,1.6);\n'
        '\\coordinate (M) at (0.85,2.05);\n'
        '\\coordinate (N) at (3.45,2.25);\n'
        '\\coordinate (P) at (2.2,0.85);\n'
        '\\coordinate (Q) at (4.15,0.75);\n'
        '\\draw[line width=1pt] (O) circle (1.42);\n'
        '\\draw[line width=1pt] (O)--(M);\n'
        '\\draw[line width=1pt] (O)--(N);\n'
        '\\draw[line width=1pt, dashed] (O)--(P);\n'
        '\\draw[line width=1pt, dashed] (O)--(Q);\n'
        '\\fill (O) circle (1pt) node[above left=1pt] {$O$};\n'
        '\\fill (M) circle (1pt) node[above left] {$%s$};\n'
        '\\fill (N) circle (1pt) node[above right] {$%s$};\n'
        '\\fill (P) circle (1pt) node[below] {$%s$};\n'
        '\\fill (Q) circle (1pt) node[right] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pM, pN, pP, pQ)
    noidungcauhoi = ('Dùng compa vẽ đường tròn tâm $O$ bán kính $%d\\text{ cm}$. Lấy hai điểm $%s, %s$ nằm trên đường tròn; điểm $%s$ nằm trong đường tròn với $O%s = %d\\text{ cm}$ và điểm $%s$ nằm ngoài đường tròn với $O%s = %d\\text{ cm}$ (như hình vẽ):\\\\\n%s' % (r_val, pM, pN, pP, pP, op, pQ, pQ, oq, tikz))
    pair1 = (
        ('\\True Hai đoạn thẳng $O%s$ và $O%s$ bằng nhau và đều có độ dài bằng $%d\\text{ cm}$' % (pM, pN, r_val),
         'Đúng. Vì $%s$ và $%s$ đều nằm trên đường tròn tâm $O$ bán kính $%d\\text{ cm}$ nên $O%s = O%s = %d\\text{ cm}$.' % (pM, pN, r_val, pM, pN, r_val)),
        ('$O%s > O%s$' % (pM, pN),
         'Sai. $O%s$ và $O%s$ đều là bán kính của cùng đường tròn tâm $O$ nên $O%s = O%s = %d\\text{ cm}$.' % (pM, pN, pM, pN, r_val)),
    )
    pair2 = (
        ('\\True $O%s < O%s < O%s$' % (pP, pM, pQ),
         'Đúng. Ta có $O%s = %d\\text{ cm} < O%s = %d\\text{ cm} < O%s = %d\\text{ cm}$.' % (pP, op, pM, r_val, pQ, oq)),
        ('$O%s > O%s$' % (pP, pN),
         'Sai. Vì $%s$ nằm trong đường tròn ($%d\\text{ cm}$) còn $%s$ nằm trên đường tròn ($%d\\text{ cm}$) nên $O%s < O%s$.' % (pP, op, pN, r_val, pP, pN)),
    )
    pair3 = (
        ('\\True Nếu điểm $%s$ nằm trên đường thẳng $%sO$ sao cho $O$ nằm giữa $%s$ và $%s$ thì $%s%s = %d\\text{ cm}$' % (pQ, pM, pM, pQ, pM, pQ, r_val + oq),
         'Đúng. Khi $O$ nằm giữa $%s$ và $%s$ thì $%s%s = O%s + O%s = %d + %d = %d\\text{ (cm)}$.' % (pM, pQ, pM, pQ, pM, pQ, r_val, oq, r_val + oq)),
        ('Trong bốn đoạn thẳng $O%s, O%s, O%s, O%s$, đoạn thẳng $O%s$ là ngắn nhất và độ dài bằng $%d\\text{ cm}$' % (pM, pN, pP, pQ, pN, r_val),
         'Sai. Đoạn thẳng ngắn nhất là $O%s = %d\\text{ cm} < %d\\text{ cm} = O%s$.' % (pP, op, r_val, pN)),
    )
    pair4 = (
        ('\\True Tổng độ dài $O%s + O%s$ bằng $%d\\text{ cm}$' % (pM, pN, 2 * r_val),
         'Đúng. Ta có $O%s + O%s = %d + %d = %d\\text{ (cm)}$.' % (pM, pN, r_val, r_val, 2 * r_val)),
        ('Nếu hai điểm $%s$ và $%s$ trùng nhau thì khoảng cách giữa chúng bằng $%d\\text{ cm}$' % (pM, pN, r_val),
         'Sai. Theo quy ước, khoảng cách giữa hai điểm trùng nhau luôn bằng $0$ (đơn vị).' % ()),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
