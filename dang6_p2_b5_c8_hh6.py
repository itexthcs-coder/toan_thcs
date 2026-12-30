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


def bt_dang6_p2_b5_c8_hh6(self):
    pts = random.sample(['A', 'B', 'I', 'K', 'P', 'M'], 5)
    pA, pB, pI, pK, pP = pts
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (0,0);\n'
        '\\draw[line width=1pt, ->] (O)--(4.6,0) node[right] {$x$};\n'
        '\\draw[line width=1pt, ->] (O)--(-1.1,2.9) node[above left] {$y$};\n'
        '\\coordinate (A) at (3.2,0);\n'
        '\\coordinate (B) at (-0.65,1.72);\n'
        '\\coordinate (I) at (1.275,0.86);\n'
        '\\coordinate (K) at (-1.5,2.095);\n'
        '\\draw[line width=1pt] (4.3,-0.49)--(-2.1,2.36);\n'
        '\\fill (O) circle (1pt) node[below left] {$O$};\n'
        '\\fill (A) circle (1.2pt) node[below left] {$%s$};\n'
        '\\fill (B) circle (1.2pt) node[above right] {$%s$};\n'
        '\\fill (I) circle (1.2pt) node[above right] {$%s$};\n'
        '\\fill (K) circle (1.2pt) node[below left] {$%s$};\n'
        '\\fill (2.6,2.2) circle (1.2pt) node[above] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pB, pI, pK, pP)
    noidungcauhoi = ('Cho góc $xOy$ không phải góc bẹt, lấy điểm $%s$ thuộc tia $Ox$ (khác $O$), điểm $%s$ thuộc tia $Oy$ (khác $O$). Lấy điểm $%s$ nằm giữa $%s$ và $%s$, điểm $%s$ thuộc đường thẳng $%s%s$ nhưng không thuộc đoạn thẳng $%s%s$, và điểm $%s$ nằm ở vị trí như hình vẽ dưới đây:\\\\\n%s' % (pA, pB, pI, pA, pB, pK, pA, pB, pA, pB, pP, tikz))
    pair1 = (
        ('\\True Điểm $%s$ nằm trong góc $xOy$ vì nằm trên đoạn thẳng $%s%s$ (khác hai đầu mút)' % (pI, pA, pB),
         'Đúng. Mọi điểm nằm giữa hai điểm thuộc hai cạnh góc (khác đỉnh $O$) đều là điểm trong của góc $xOy$.' % ()),
        ('Điểm $%s$ không phải là điểm trong của góc $xOy$ vì nằm trên đoạn thẳng $%s%s$' % (pI, pA, pB),
         'Sai. Chỉ các điểm nằm trên hai cạnh $Ox, Oy$ mới không là điểm trong; $%s$ nằm giữa $%s, %s$ nên nằm hoàn toàn trong góc $xOy$.' % (pI, pA, pB)),
    )
    pair2 = (
        ('\\True Điểm $%s$ không nằm trong góc $xOy$' % pK,
         'Đúng. Vì $%s$ thuộc đường thẳng $%s%s$ nhưng nằm ngoài đoạn thẳng $%s%s$ nên $%s$ nằm bên ngoài góc $xOy$.' % (pK, pA, pB, pA, pB, pK)),
        ('Mọi điểm nằm trên đường thẳng $%s%s$ (khác $%s, %s$) đều nằm trong góc $xOy$' % (pA, pB, pA, pB),
         'Sai. Điểm $%s$ nằm trên đường thẳng $%s%s$ nhưng ngoài đoạn thẳng $%s%s$ thì không nằm trong góc $xOy$.' % (pK, pA, pB, pA, pB)),
    )
    pair3 = (
        ('\\True Điểm $%s$ cũng là một điểm trong của góc $xOy$' % pP,
         'Đúng. Điểm $%s$ nằm trong phần giới hạn giữa hai tia $Ox$ và $Oy$ nên là điểm trong của góc $xOy$.' % pP),
        ('Điểm $%s$ nằm ngoài góc $xOy$ vì nằm phía trên đoạn thẳng $%s%s$' % (pP, pA, pB),
         'Sai. Hai cạnh của góc $xOy$ là hai tia $Ox, Oy$ kéo dài vô tận chứ không bị chặn bởi đoạn $%s%s$, nên $%s$ vẫn nằm trong góc $xOy$.' % (pA, pB, pP)),
    )
    pair4 = (
        ('\\True Cả hai điểm $%s$ và $%s$ đều thuộc hai cạnh của góc $xOy$ nên không là điểm trong' % (pA, pB),
         'Đúng. $%s \\in Ox$ và $%s \\in Oy$ nên chúng nằm trên cạnh của góc $xOy$, không là điểm trong.' % (pA, pB)),
        ('Điểm $%s$ nằm giữa hai điểm $%s$ và $%s$' % (pB, pI, pA),
         'Sai. Theo hình vẽ, điểm $%s$ nằm giữa hai điểm $%s$ và $%s$.' % (pI, pA, pB)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
