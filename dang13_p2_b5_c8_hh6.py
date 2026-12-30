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


def bt_dang13_p2_b5_c8_hh6(self):
    pts = random.sample(['A', 'B', 'M', 'K', 'P'], 4)
    pA, pB, pM, pK = pts
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (0,0);\n'
        '\\draw[line width=1pt, ->] (O)--(4.5,0) node[right] {$x$};\n'
        '\\draw[line width=1pt, ->] (O)--(2.2,3.1) node[above right] {$y$};\n'
        '\\draw[line width=1pt, ->] (O)--(3.9,1.8) node[above right] {$z$};\n'
        '\\coordinate (A) at (3.2,0);\n'
        '\\coordinate (B) at (1.56,2.2);\n'
        '\\coordinate (M) at (2.43,1.12);\n'
        '\\draw[line width=1pt] (A)--(B);\n'
        '\\fill (O) circle (1pt) node[below left] {$O$};\n'
        '\\fill (A) circle (1.2pt) node[below] {$%s$};\n'
        '\\fill (B) circle (1.2pt) node[above left] {$%s$};\n'
        '\\fill (M) circle (1.2pt) node[above right] {$%s$};\n'
        '\\fill (3.25,1.5) circle (1.2pt) node[below right] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pB, pM, pK)
    noidungcauhoi = ('Cho góc $xOy$ không phải góc bẹt. Lấy $%s \\in Ox$ ($%s \\neq O$), $%s \\in Oy$ ($%s \\neq O$). Tia $Oz$ đi qua một điểm $%s$ nằm giữa $%s$ và $%s$, và $%s$ là một điểm thuộc tia $Oz$ nằm bên ngoài đoạn $O%s$ như hình vẽ:\\\\\n%s' % (pA, pA, pB, pB, pM, pA, pB, pK, pM, tikz))
    pair1 = (
        ('\\True Điểm $%s$ nằm trong góc $xOy$ vì nằm giữa $%s$ và $%s$' % (pM, pA, pB),
         'Đúng. $%s$ nằm giữa hai điểm $%s, %s$ thuộc hai cạnh $Ox, Oy$ nên $%s$ là điểm trong của góc $xOy$.' % (pM, pA, pB, pM)),
        ('Điểm $%s$ không phải điểm trong của góc $xOy$ vì nằm trên tia $Oz$' % pM,
         'Sai. Tia $Oz$ nằm hoàn toàn bên trong góc $xOy$ nên mọi điểm thuộc $Oz$ khác $O$, kể cả $%s$, đều là điểm trong của góc $xOy$.' % pM),
    )
    pair2 = (
        ('\\True Điểm $%s$ cũng là điểm trong của góc $xOy$' % pK,
         'Đúng. Điểm $%s$ nằm trên tia $Oz$ (khác $O$) nằm bên trong góc $xOy$, nên $%s$ cũng là điểm trong của góc $xOy$.' % (pK, pK)),
        ('Điểm $%s$ không nằm trong góc $xOy$ vì nằm phía ngoài đoạn thẳng $%s%s$' % (pK, pA, pB),
         'Sai. Góc $xOy$ giới hạn bởi hai tia vô hạn $Ox, Oy$, không bị giới hạn bởi đoạn $%s%s$, nên $%s$ vẫn nằm trong góc $xOy$.' % (pA, pB, pK)),
    )
    pair3 = (
        ('\\True Điểm $%s$ không phải là điểm trong của góc $xOz$ và cũng không là điểm trong của góc $zOy$' % pM,
         'Đúng. Vì $%s$ nằm trên cạnh chung $Oz$ của hai góc $\\widehat{xOz}$ và $\\widehat{zOy}$ nên không phải điểm trong của hai góc đó.' % pM),
        ('Điểm $%s$ là điểm trong của góc $\\widehat{xOz}$' % pK,
         'Sai. Vì $%s$ thuộc cạnh $Oz$ của góc $\\widehat{xOz}$ nên $%s$ không phải điểm trong của $\\widehat{xOz}$.' % (pK, pK)),
    )
    pair4 = (
        ('\\True Hai tia $O%s$ và $O%s$ trùng với tia $Oz$' % (pM, pK),
         'Đúng. Vì cả $%s$ và $%s$ đều thuộc tia $Oz$ và khác gốc $O$ nên hai tia $O%s, O%s$ đều trùng với tia $Oz$.' % (pM, pK, pM, pK)),
        ('Tia $O%s$ và tia $O%s$ là hai tia đối nhau' % (pM, pK),
         'Sai. $%s$ và $%s$ cùng nằm trên tia $Oz$ (cùng phía so với $O$) nên $O%s$ và $O%s$ là hai tia trùng nhau.' % (pM, pK, pM, pK)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
